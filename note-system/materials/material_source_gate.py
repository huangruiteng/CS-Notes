"""Bind source-owned material operations to an explicit local workspace profile.

The profile is explicit owner setup, not permission inferred from a catalog.
Operations are gated by local OS ownership, canonical workspace containment,
active/unrevoked source profile scope, allowed operation intents, immutable gate
integrity, and short-lived TTL—without coupling material management to any
specific chat conversation, bot channel, or host session/Turn.
"""
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

from material_queue_sync import canonical_json, digest, write_immutable


class NativeSourceGate:
    def __init__(self, profile, *, clock=lambda: datetime.now(timezone.utc)):
        self.profile = Path(profile).resolve()
        self.clock = clock

    def context(self):
        payload = self.profile.read_bytes()
        cfg = json.loads(payload)
        if (cfg.get('schema_version') != 'native_material_source_profile_v1'
                or cfg.get('enabled') is not True or cfg.get('revoked') is True
                or cfg.get('owner_uid') != os.getuid()
                or self.profile.stat().st_uid != os.getuid()
                or cfg.get('audience') != 'local_owner'):
            raise ValueError('material source profile is inactive or not owned by this caller')
        workspace = Path(cfg['workspace'])
        if not workspace.is_dir() or workspace.resolve() != workspace:
            raise ValueError('material workspace moved or was retargeted')
        root = Path(cfg['source_root'])
        if root.resolve() != self.profile.parent or not root.is_relative_to(workspace):
            raise ValueError('material source root is outside its registered workspace')
        scope = cfg.get('project_scope')
        if (not isinstance(cfg.get('store_id'), str) or not cfg['store_id']
                or not isinstance(scope, dict) or not scope.get('project_ref')):
            raise ValueError('material source profile scope is incomplete')
        return cfg, digest(payload)

    def issue(self, intent):
        cfg, profile_digest = self.context()
        if not isinstance(intent, dict) or intent.get('action') not in cfg.get('allowed_operations', ()):
            raise ValueError('operation is outside the material source profile')
        now = self.clock()
        gate = {'schema_version': 'native_material_owner_gate_v1',
                'store_id': cfg['store_id'], 'project_scope': cfg['project_scope'],
                'audience': cfg['audience'], 'intent': intent,
                'profile_digest': profile_digest, 'issued_at': now.isoformat(),
                'expires_at': (now + timedelta(minutes=15)).isoformat()}
        payload = canonical_json(gate)
        ref = 'native-' + digest(payload)
        write_immutable(self.profile.parent / 'owner-gates' / f'{ref}.json', payload)
        return ref

    def authorize(self, ref, *, intent=None):
        cfg, profile_digest = self.context()
        if not isinstance(ref, str) or len(ref) != 71 or not ref.startswith('native-'):
            raise ValueError('invalid native owner gate reference')
        if any(c not in '0123456789abcdef' for c in ref[7:]):
            raise ValueError('invalid native owner gate digest')
        path = self.profile.parent / 'owner-gates' / f'{ref}.json'
        payload = path.read_bytes()
        if digest(payload) != ref[7:] or path.stat().st_uid != os.getuid():
            raise ValueError('owner gate integrity or ownership mismatch')
        gate = json.loads(payload)
        now = self.clock()
        if not datetime.fromisoformat(gate['issued_at']) <= now < datetime.fromisoformat(gate['expires_at']):
            raise ValueError('native owner gate expired or not yet valid')
        if (gate.get('profile_digest') != profile_digest
                or gate.get('store_id') != cfg['store_id']
                or gate.get('project_scope') != cfg['project_scope']
                or gate.get('audience') != cfg['audience']):
            raise ValueError('owner gate source profile changed')
        if intent is not None and gate.get('intent') != intent:
            raise ValueError('owner gate does not cover this operation')
        return gate
