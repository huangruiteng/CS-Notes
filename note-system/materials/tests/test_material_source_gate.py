"""Source activation and session-independent operation gates; no private data."""
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from material_source_gate import NativeSourceGate
from material_source import load_source


class SourceGateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name).resolve()
        self.root = self.repo / '.local/material-lifecycle'
        self.root.mkdir(parents=True)
        self.profile = self.root / 'source-profile.json'
        self.cfg = {
            'schema_version': 'native_material_source_profile_v1',
            'enabled': True,
            'owner_uid': os.getuid(),
            'audience': 'local_owner',
            'workspace': str(self.repo),
            'source_root': str(self.root),
            'store_id': 'store-one',
            'project_scope': {
                'project_ref': 'project-one',
                'source_profile_ref': 'profile-one',
                'workspace_grant_ref': 'grant-one',
            },
            'allowed_operations': ['completion_apply'],
        }
        self.time = datetime(2026, 1, 1, tzinfo=timezone.utc)
        self.write_profile()
        self.guard = NativeSourceGate(self.profile, clock=lambda: self.time)
        self.intent = {'action': 'completion_apply', 'before': 'v1', 'after': 'v2'}

    def write_profile(self):
        self.profile.write_text(json.dumps(self.cfg))

    def test_gate_is_session_independent_across_hosts_and_clean_shells(self):
        with patch.dict(os.environ, {}, clear=True):
            ref = self.guard.issue(self.intent)
        with patch.dict(os.environ, {'CODEX_THREAD_ID': 'thread-a', 'ANTIGRAVITY_AGENT': '1'}, clear=True):
            gate = self.guard.authorize(ref, intent=self.intent)
        self.assertEqual(gate['store_id'], 'store-one')
        self.assertEqual(gate['intent'], self.intent)
        self.assertNotIn('host', gate)
        self.assertNotIn('goal_id', gate)
        self.assertNotIn('turn_id', gate)

    def test_profile_revocation_and_owner_uid_mismatch_are_enforced_live(self):
        ref = self.guard.issue(self.intent)
        self.cfg['revoked'] = True
        self.write_profile()
        with self.assertRaisesRegex(ValueError, 'inactive'):
            self.guard.authorize(ref)
        self.cfg.pop('revoked')
        self.cfg['owner_uid'] = os.getuid() + 1
        self.write_profile()
        with self.assertRaisesRegex(ValueError, 'inactive|not owned'):
            self.guard.authorize(ref)

    def test_expiry_operation_and_profile_rebinding_rejected(self):
        ref = self.guard.issue(self.intent)
        with self.assertRaisesRegex(ValueError, 'this operation'):
            self.guard.authorize(ref, intent={**self.intent, 'after': 'v3'})
        with self.assertRaisesRegex(ValueError, 'outside the material source profile'):
            self.guard.issue({'action': 'unapproved_action'})
        self.time += timedelta(minutes=16)
        with self.assertRaisesRegex(ValueError, 'expired'):
            self.guard.authorize(ref)
        self.time -= timedelta(minutes=16)
        self.cfg['store_id'] = 'another'
        self.write_profile()
        with self.assertRaisesRegex(ValueError, 'source profile changed'):
            self.guard.authorize(ref)

    def test_missing_or_disabled_source_does_not_fall_back_to_goal(self):
        with self.assertRaisesRegex(ValueError, 'material_source_not_configured'):
            load_source(self.repo)
        self.cfg['enabled'] = False
        self.write_profile()
        with self.assertRaisesRegex(ValueError, 'inactive'):
            self.guard.issue(self.intent)
        self.assertFalse((self.root / 'owner-gates').exists())

    def test_workspace_escape_gate_tampering_and_path_traversal_rejected(self):
        ref = self.guard.issue(self.intent)
        path = self.root / 'owner-gates' / f'{ref}.json'
        path.chmod(0o600)
        path.write_text(path.read_text().replace('v2', 'v3'))
        with self.assertRaisesRegex(ValueError, 'integrity'):
            self.guard.authorize(ref)
        with self.assertRaisesRegex(ValueError, 'reference'):
            self.guard.authorize('../outside')
        self.cfg['source_root'] = str(self.repo.parent)
        self.write_profile()
        with self.assertRaisesRegex(ValueError, 'outside its registered workspace'):
            self.guard.context()


if __name__ == '__main__':
    unittest.main()
