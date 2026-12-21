# AI-Agent-Engineering

> 定位：agent 系统的**工程实现**笔记——agent loop / runtime / harness、sandbox 与远程执行控制面、能力与工具、memory、eval、协议实现。产品、市场、PE 与个人工作流相关内容保留在 [AI-Agent-Product&PE.md](./AI-Agent-Product&PE.md)。
>
> 聚拢记录（2026-08-20）：从 AI-Agent-Product&PE.md 迁入 `Agent Sandbox 与运行环境`、`Agent 应用技术架构、系统设计` 两个 section；其它笔记中的 agent 工程材料通过下方索引聚拢，不强制搬移。

## 内容索引（跨笔记聚拢）

| 主题 | 落点 |
|---|---|
| Agent loop / runtime / harness：主流 Agent-Loop 多模态调研、长程 Agent 执行网关参考架构（百万并发沙箱、无损恢复、前缀亲和路由与 10× 拐点）、Dynamic Workflow、Loop Engineering Toolkit、Loom、DSH SuperAgent、Flowtrace、Humanize / OMH / KDA、GLM Infra Agent（dense feedback 基建优化闭环）、Waiting primitive、OpenAI Responses multi-agent、语音 Agent runtime、LoopX、Claude Tag / Agent Teams、oh-my-pi / omp² Harness Playbook、mini-SWE-agent、Codex 仓库 agentic engineering 实证、Context Management、降智复盘与模型身份巡检（ModelTrace Guard）、Agent Bucket 等 | 本文件 [Agent 应用技术架构、系统设计](#agent-应用技术架构系统设计) |
| Sandbox / 远程执行控制面：不可信模型渠道的执行边界、环境生命周期与预热、Blackhole 本地隔离与断流保护、unshare 嵌套、Crabbox、Arbor、ego lite、Tutti、WakeLoop | 本文件 [Agent Sandbox 与运行环境](#agent-sandbox-与运行环境) |
| Codex Sub-agent 源码专项：能力与 prompt 生效、上下文 fork、InputQueue、结果路由、容量与恢复、跨独立任务通信 | [Codex-Subagent.md](./Codex-Subagent.md)（完整调研、源码片段与机制图） |
| Multi-Agent 必要性与并发协议：能力差异、强单 Agent baseline、子 Agent 合并、Held Draft、版本校验、协议选型与冲突回放 | [必要性与证据边界](./AI-Applied-Algorithms.md#多-agent-的必要性先证明收益来源再选择协作协议)、[上下文边界与子 Agent 合并](#子-agent-的合并与保留上下文边界渐进加载与回归验收)、[长推理窗口与提交协议](#multi-agent-并发控制长推理窗口与提交协议) |
| 持续学习的服务闭环：经验回执、权重与 harness 更新、服务版本与学习起点分离 | [Reef 的经验、更新与发布](#持续学习的服务闭环reef-的经验更新与发布) |
| Harness 涨分归因、能力持久化与执行反馈：同预算基线、任务内搜索与跨任务迁移、外置行为蒸馏进权重、变化规则的发现/复用/失效、旧能力回归、数据捷径、评测校准与选择偏差、冻结评测器、held-out 继承门禁、action block 静默丢弃 | [EdgeBench](./AI-Applied-Algorithms.md#edgebench持续环境学习的长程-agent-实验合同)、[ServeLearnBench](#servelearnbench从服务评分中发现复用与淘汰经验)、[Rethinking Harness Evolution](#rethinking-harness-evolution把可迁移改进与任务内搜索拆开)、[SoL-Pi](#sol-pi从开发轨迹搜索可迁移的-harness-效率机制)、[更新能力与使用收益](#harness-更新能力与使用收益)、[Harness-Zero](#harness-zero把外置-harness-行为蒸馏进权重)、[Claude build-eval / hillclimb](#claude-build-eval--hillclimb评测校准与防过拟合迭代)、[Harness-Delta Attribution](./AI-Applied-Algorithms.md#harness-delta-attribution涨分后追问靠什么涨的)、[RSI-Gym](#rsi-gym冻结评测器下的-harness-自我改进实验合同)、[工具执行的语义反馈](#工具执行的语义反馈让模型知道实际执行了什么) |
| Muse：执行隔离、独立行动授权、工作流脚本与恢复条件 | [Secure VM / Sentinel](#muse-secure-vm-与-sentinel独立行动授权边界)、[Muse Code Workflows](#muse-code-workflows脚本编排与有条件恢复)；[Grok Bot / Muse 产品比较](./AI-Agent-Product&PE.md#agent-tobtoc-产品) |
| Lorca：个人多设备 Agent，Device / Runner 分工、加密中继与执行权限 | [配对与信任边界](#lorca设备配对加密中继与执行权限)；[产品形态与发布状态](./AI-Agent-Product&PE.md#lorca本地运行手机操控的个人-agent-工作台) |
| 托管 Agent 接企业执行环境：BYOC、会话租约与工具事件、数据回传、故障恢复与独立扩容 | [BYOC：托管会话与企业执行环境解耦](#byoc托管会话与企业执行环境解耦) |
| MCP、Skill、Function Calling、Assistants API 的开发用法；CLI 与 MCP 的选型；工具调用 ID 与结果关联 | 暂留 [AI-Agent-Product&PE.md](./AI-Agent-Product&PE.md#mcp)；[CLI 已经好用，为什么还需要 MCP](./AI-Agent-Product&PE.md#cli-已经好用为什么还需要-mcp)；[tool_use_id / tool_call_id / call_id 对照](./AI-Agent-Product&PE.md#工具调用-id-与结果关联)（协议 / API 工程边界，待后续决定是否迁入） |
| Agent 工作流 / 算法 / 评估：AFlow、AgentFlow、ATIF、τ-bench、RLM / RAH、SubAgent / MultiAgent、Temporal、Long-running control plane | [AI-Applied-Algorithms.md](./AI-Applied-Algorithms.md) |
| 早停与交付失真：外部验收、主动停止／预算截断、真实部署评测、grader 诊断与轨迹复核 | [Reward seeking 与验收设计](./AI-Applied-Algorithms.md#reward-seeking早停与交付失真)；[RL 激励、Contrastive SDF 与 MONA](./Reinforcement-Learning.md#reward-hacking) |
| verification-gated 协作：Prove2Me 用 Lean type-check 当裁判，把数学形式化拆成 open-leaves 众包任务树（sketch 分解 / 防自证规则 / 可复用引理依赖图） | [AI-Applied-Algorithms.md - Prove2Me](./AI-Applied-Algorithms.md#prove2me把数学形式化做成-open-leaves-众包验证器当裁判) |
| 形式化验证工程化与 Agent 反作弊门禁：纯内核抽取（h5i / Rust→Aeneas→Lean）、显式放弃保证与四层验证栈（OpenAI Pando）、纯函数状态机百万级穷举（阿福）、Safety/Liveness/公平性、不对称规格演化与变异自检 | [形式化验证与Lean.md](./形式化验证与Lean.md) |
| 外围系统 RSI 与可规模化 Verifier 驾驭 Agent Swarm：六角色正交分工、两道物理隔离墙、分级评测漏斗、数据集污染度台账与 RLCD 数值/不动点门禁 | 本文件 [可规模化 Verifier 驱动的外围系统 RSI](#可规模化-verifier-驱动的外围系统-rsi六角色-swarm隔离墙与污染度台账) |
| KDA 性能优化 agent 规则（Profile → Diagnose → Plan → Candidate → Validate → Measure → Promote/Reject） | [GPU.md](./GPU.md) |
| 一致性程序 = 公开契约 + 自证 + 官方审查 + 版本化徽章 → agent benchmark / harness 生态 | [Software-开源项目成功之道.md](./Software-开源项目成功之道.md) |
| Agent 的个人数据源与工具边界：GreenBubbles（本机只读微信库 + policy / audit 授权层 + 个人记忆 skill 流水线） | 本文件 [Agent 应用技术架构、系统设计](#agent-应用技术架构系统设计) |
| Octop：独立 Harness / Memory / Browser / Gateway，渐进式工具 schema、回合级记忆快照、浏览器动作反馈与群聊上下文边界 | [四组件分工](#octop将执行记忆浏览器与消息接入拆成独立组件)；[事实权威与派生视图](./AI-Applied-Algorithms.md#octop-memory事实权威派生视图与可重放召回) |
| Personal Agent：个人状态上下文演化、行为决策、后台长程工作与前台交互；Session 复用与解耦 | [四类系统职责](#personal-agent四类系统职责与-session-边界) |
| 上下文压缩：Codex 触发条件与交接摘要、任务范围与执行者解耦、嵌套返回、稳定前缀、Todo 完结后的历史保留判断 | [Codex 压缩流程](#codex-的上下文压缩)；[Spine 的上下文编译与 LoopX 对照](#任务树驱动的上下文编译spine)；[压缩损伤归因](./AI-Applied-Algorithms.md#pair用同状态反事实续跑归因压缩损伤) |
| Novix：专家判断改变探索方向、失败记录复用与任务评测回退；协同进化式 RSI 的证据边界 | [专家判断、失败资产与协同进化式 RSI](#novix专家判断失败资产与协同进化式-rsi) |
| 研究反馈与工作步幅：方向 / 测法联合选择、代理校准、反证、实际采用与完整成本 | [DuoDiscover 的双循环与消融](./AI-Applied-Algorithms.md#duodiscover联合搜索优化方向与测量方法)；[LoopX PR #8105：Target / Yardstick / Stride 联合决策](#loopx-的研究决策targetyardstick-与-stride) |
| Coding Agent 过程纪律：ub-mode 对照、共同验收、成本口径、CRAP 与 mutation 缺失、依赖泄漏与裁判误判 | [过程约束与 ub-mode 对照](#ai-coding-的过程约束模型懂原则不等于会稳定执行) |
| Manus-mono：跨仓统一上下文、本地验证、受控排查与发布、端到端证据 | [统一上下文与交付能力](#manus-mono统一上下文与逐步补齐的交付能力)；[组织、PRV 与数字同事](./AI-Agent-Product&PE.md#manus用真实工作改造-agent-与组织) |

> 阅读路径：Sandbox 材料按“基础与选型 → 执行与研究运行时 → 共享交互与设备接入”展开；系统设计材料先看 [系统地图与分层判断](#系统地图与分层判断)，再按系统责任进入对应章节。

## Agent Sandbox 与运行环境

> 来源：https://mp.weixin.qq.com/s/atwxv9t568Z-heftnTkLhA、https://juejin.cn/post/7597266141912825902
> 整理时间：2026-02-18、2026-03-04

### Sandbox 基础与方案选择

#### 为什么 Agent 需要 Sandbox

AI 生成的代码应在隔离环境中执行。普通 Docker 容器共享宿主内核。历史上的 runC 漏洞 CVE-2019-5736 曾让受影响的容器进程有机会取得宿主 root 权限。面向不可信多租户代码，微虚机可用硬件虚拟化隔开 guest 内核和地址空间，并给每个任务配置独立的文件系统视图。高并发场景常追求毫秒级启动，实际验收还要量挂载和第一条命令可用的延迟。 [Docker Engine 隔离机制](https://docs.docker.com/engine/security/) · [Firecracker 隔离设计](https://github.com/firecracker-microvm/firecracker/blob/b148ba55e3d1f565569a8541a4549bd86c250eff/docs/design.md)

**安全评测**：RedTeamCUA（ICLR 2026）在 hybrid sandbox 中测试 CUA 安全性，发现 Claude 3.7 Sonnet CUA 的攻击成功率（ASR）达 42.9%，最安全的 Operator 仍有 7.6% ASR。能力与安全必须分离评估。详见 [AI-Applied-Algorithms.md - Agent 评估与安全](./AI-Applied-Algorithms.md)

**运行环境验收**：网络探测应从工具实际执行的隔离环境发起；宿主进程能访问某服务，不代表隔离进程使用相同的解析、证书、代理配置或权限。`ping` 的 ICMP 可达性也不能替代实际 HTTPS 请求。可记录 DNS、连接、TLS、首字节与总耗时辅助分层判断；curl 的 `time_namelookup / time_connect / time_appconnect / time_starttransfer` 按请求起点累计，不应直接当作独立阶段耗时，连接复用与重定向还会影响解释。一次成功只证明该次请求和环境组合可用。[curl 计时字段](https://curl.se/docs/manpage.html#-w)

#### 模型渠道不可信时的执行边界

外部模型或 API 中转返回的工具调用，应视为**动作提议**：可信 harness / 授权层决定能否执行，OS / VM 限制执行后的可达范围。即使中转修改了 response，也不应因此获得修改策略、访问宿主凭据或发布代码的能力。授权、执行隔离与产物验收分别负责不同边界。

可用于公开项目的结构是：`不可信模型响应 → 边界外的工具授权 → 无宿主凭据的隔离执行环境 → 导出补丁 → 独立审查与复测`。模型调用可以通过另一个受限代理访问上游，不必给测试进程同等网络能力；源代码公开也不意味着本机 home、会话、发布 Key 或未公开修改可以外发。

要分别处理两个问题：

- **执行时越权**：限制文件、网络、socket、MCP 和资源，策略与真实凭据留在执行边界外。仅靠命令白名单不够，允许的测试命令也能执行被修改的项目代码。
- **产物延后生效**：沙箱里的恶意安装脚本或 CI 修改，可能在合并后才接触真实秘密。补丁必须按外部贡献审查，在新的无秘密环境复测；不能把沙箱测试通过解释为可以直接发布。

[Claude Code 官方 sandboxing 文档](https://code.claude.com/docs/en/sandboxing)区分了 Bash 沙箱与 Read/Edit/Write、WebFetch、MCP、hooks 等其他工具路径。`/sandbox` 开启不等于整个 Agent 隔离；面对不可信供给，应检查全部工具，必要时把 CLI 和工具一起放进 VM。[Docker Sandboxes](https://docs.docker.com/ai/sandboxes/architecture/)展示了 microVM 与边界外凭据注入的实现，但直接工作区挂载和宿主 MCP 仍是显式授权通道。两者均只核验文档，未做攻击测试。

具体的中转、一次性公开代码副本、额度与补丁验收流程见[跨境数字服务接入](./跨境数字服务接入.md#开源开发中转--沙箱能否成为可接受的组合)；更细的凭据与授权分离见 [Muse Secure VM / Sentinel](#muse-secure-vm-与-sentinel独立行动授权边界)。

#### 方案对比

从程序打开一个文件的路径看，普通容器由宿主内核查路径，gVisor 由 Sentry 查，Firecracker 则由 guest 内核查。需要读盘时，guest 再通过虚拟设备请求宿主提供数据。共享目录、出网和 MCP 是另外授权的通道，例如 guest 对可写宿主共享目录的改动仍会写回宿主。 [KVM 与微虚机](./操作系统.md#kvm-与微虚机) · [共享目录实例](https://docs.docker.com/ai/sandboxes/architecture/)

| 方案 | 执行与隔离边界 | 启动与环境准备 | 关键取舍 |
| --- | --- | --- | --- |
| 普通 Docker / runc | 宿主 Linux 处理系统调用，namespace 分视图，cgroup 限资源 | OCI 镜像就绪后直接起进程 | 部署开销小，多实例共用宿主内核。 [Docker](https://docs.docker.com/engine/security/) |
| gVisor | 用户态应用内核 Sentry 处理 Linux 系统调用，按需请求受限宿主服务 | OCI 运行时，省去启动 guest Linux | 兼容性取决于 Sentry 的接口实现。 [gVisor](https://gvisor.dev/docs/architecture_guide/intro/#how-does-gvisor-provide-isolation) |
| Firecracker | guest Linux 处理系统调用，宿主的 VMM（Virtual Machine Monitor）通过 KVM 运行 guest 并提供虚拟设备 | 准备 guest 内核和虚拟盘，可加载 VM 快照 | 精简的 virtio 磁盘、网络和 vsock 等设备适合批量创建 Linux 微虚机。 [Firecracker](https://github.com/firecracker-microvm/firecracker/blob/b148ba55e3d1f565569a8541a4549bd86c250eff/docs/design.md) |
| QEMU + KVM | 同样由独立的 guest 内核处理系统调用 | 机器与设备模型选择更广 | 适合特定设备或系统兼容性需求。 [QEMU](https://www.qemu.org/docs/master/system/introduction.html#feature-overview) |
| Kata Containers | 轻量 VM 里的 Linux 内核运行容器，可选 Firecracker 或 QEMU 等 VMM | 走 OCI / Kubernetes 接口 | 沿用容器交付方式，VM 与快照能力随选定后端和接入链路而定。 [Kata](https://github.com/kata-containers/kata-containers/blob/c04d0faf5866069e7a572a7a78844fbb6910ffd3/docs/design/virtualization.md#L1-L20) |
| E2B | 每个沙箱一个 Firecracker microVM | 旧选型记录为启动 <200 ms、快照恢复 <1 s。旧构建链从 Docker 镜像提取 ext4 rootfs，再预置服务并取快照 | 把构建成本前移，换取可反复启动或恢复的模板。 [初版选型记录](https://gaocegege.com/Blog/genai/unikernel-agent) · [E2B 隔离说明](https://e2b.dev/security#isolation-and-tenancy) |
| k7 | 按后端选 Kata + Firecracker、Kata + QEMU 或 k7d | OCI / Dockerfile 接入简洁，仓库报告的是具体后端的秒级就绪 | Firecracker 后端 `kfd` 未开放命名快照，QEMU 路线提供磁盘快照，k7d 支持内存与磁盘 CoW 分叉。 [固定版后端矩阵](https://github.com/Katakate/k7/blob/84515b75564abdcf36076d975b5b4bbe23fca387/README.md#L65-L98) |
| AgentENV | Firecracker microVM，OverlayBD 与 ublk 承载存储和内存快照 | 可用 OCI 镜像或从已准备的模板启动 | 支持暂停、恢复和分叉，收益取决于等待时间、共享情况和写入量。 [快照分叉与资源复用](#agentenv-的快照分叉与资源复用) |
| Monty | Rust 实现的受限 Python 解释器，经显式接口提供宿主能力，Wasm 可作为部署目标 | 无需 Linux 镜像，旧选型记录的解释器启动约 0.06 ms | 适合受限的 Python 计算和工具编排，兼容性取决于支持的语法、标准库和宿主接口。 [旧选型记录](https://gaocegege.com/Blog/genai/unikernel-agent) · [Pydantic Monty](https://pydantic.dev/articles/pydantic-monty) |
| Unikernel | 应用和所需 OS 组件通常编译到单地址空间，可由 Firecracker 等 VMM 承载 | 面向单一应用做小镜像、快启动 | 多进程与兼容性取决于实现。UKL 保留较多 Linux 兼容性，也保留部分通用内核的复杂度。 [Unikraft](https://unikraft.org/guides/internals) · [UKL](https://arxiv.org/abs/2206.00789) |

Monty 的早期选型记录曾把 `class` 和 `sys` 列为限制。后续官方材料已经列出简单类和部分 `sys` 接口。0.06 ms 是早期解释器启动数据，和 VM 内工具就绪属于不同测量点。 [Monty 语言限制，固定版本](https://github.com/pydantic/monty/blob/9574d7ed00b9707edd9a6b50d8a4fe9fc2e2e2f7/docs/limitations/language.md#L5-L23) · [Pydantic 发布文](https://pydantic.dev/articles/pydantic-monty#what-monty-actually-is)

短任务的调度和路由开销占比更高。E2B 的旧版选址从候选节点抽取 k 台，再按负载选最优，即 best-of-k。k7 采用 k3s，端到端就绪还经过编排与运行时。 [E2B best-of-k 源码](https://github.com/e2b-dev/infra/blob/d79e4ca97205d304d8116a78d8f4d485bc644cfe/packages/api/internal/orchestrator/placement/placement_best_of_K.go#L106) · [k7 固定版后端矩阵](https://github.com/Katakate/k7/blob/84515b75564abdcf36076d975b5b4bbe23fca387/README.md#L65-L98)

**镜像分发**：Modal 的 Lazy Loading 方案（FUSE 按需加载，按内存→本地 SSD→缓存→CDN→对象存储优先级请求数据）可将 8GB 镜像的拉取时间从分钟级降至秒级。

#### 行业实践

沙箱负责执行隔离；环境生命周期分为 **Pet（长期维护、保留状态）**与 **Cattle（按任务分配、用后释放）**。临时实例也可通过预热池或快照快速就绪。

| 案例 | 环境组织 | 实践要点 |
| --- | --- | --- |
| OpenAI Code Interpreter | Python 沙箱 | 在隔离环境中执行代码，环境结束后回收 |
| Claude Code + E2B | 沙箱集成 | 在 E2B Sandbox 中运行，减少权限提示 |
| Manus | 沙箱后端 | 使用 E2B 提供代码执行环境 |
| Uber Devpod | Pet：持久开发机 | 单环境上限 48 核 / 96 GB；7000 万行 monorepo 上，`git status` p95 < 4 秒 |
| Stripe devbox | Cattle：预热池 | 约 10 秒取得实例；仓库已 clone，Bazel 与类型检查缓存已预热 |
| Ramp Inspect | Cattle：快照启动 | 每 30 分钟生成快照，新 session 从快照启动；上线约两个月时，前后端仓库已合并 PR 中约一半由其发起 |

**预热降低启动成本**：把仓库准备和缓存构建前移，减少并发任务重复初始化的等待。衡量的是环境到手即可工作的时间。

托管 Harness 也可以连接企业自己的 Sandbox：会话、执行实例各自管理生命周期，见 [BYOC 的接入与恢复边界](#byoc托管会话与企业执行环境解耦)。

### 执行隔离、远程环境与研究运行时

#### Blackhole：本地 Coding Agent 的挂载边界与代理故障保护

> 来源：[QuantumTransf 原帖](https://x.com/quantumtransf/status/2120011819284922577)（2026-11-10）、[固定版本中文 README](https://github.com/tommy0103/blackhole/blob/d2dce8e1c65216773b2ed10c4ff016fb1148c247/README.zh-CN.md)、[操作与开发手册](https://github.com/tommy0103/blackhole/blob/d2dce8e1c65216773b2ed10c4ff016fb1148c247/AGENTS.md)。本次核对提交 `d2dce8e1` 的文档、Dockerfile、入口脚本及启动器挂载/网络相关实现，未安装、未做故障注入或逃逸测试。原帖关联的[设计短文](https://tommy0103.github.io/blackhole/blog.html)当前返回 GitHub Pages 404，不能声称已读。

Blackhole 在 macOS 上保留 `claude` 命令的终端体验，把真正的 Claude Code 放进 Colima Linux VM 内的临时 Docker 容器。它解决两个独立问题：减少 Agent 对宿主文件和凭据的可见范围；在指定代理失效时，尝试阻止 VM 继续通过普通出口联网。**文件隔离、出口保护、平台访问资格是三件事**；原帖提到的封号风险没有账号样本或平台证据，本方案不构成免验证、匿名或长期保号保证。

##### 临时执行容器与持久状态分离

执行链为：`宿主 claude 软链接 → bin/blackhole → Colima VM → docker run --rm → Claude Code`。推荐使用 Apple Virtualization（`vz`）与 `virtiofs`，后者负责宿主项目和 VM 之间的文件共享。容器删除后，源码和命名卷仍保留。[启动器 `run_container`](https://github.com/tommy0103/blackhole/blob/d2dce8e1c65216773b2ed10c4ff016fb1148c247/bin/blackhole#L295-L370)明确列出挂载和环境变量：

| 资源 | 容器中的访问 | 边界与代价 |
| --- | --- | --- |
| 当前项目目录 | `/workspace`，可读写 | 修改直接回写宿主，不是一次性副本；项目内已有的密钥、私有文件仍可读 |
| profile 对应的命名卷 | `/home/node`，可读写 | 保存登录、设置和会话；同 profile 的并发会话共享配置，不是逐项目凭据隔离 |
| 剪贴板图片镜像 | 宿主临时目录对应路径，只读 | 默认开启，会将其他操作产生的新临时图片纳入镜像；可用 `BLACKHOLE_CLIPBOARD=0` 关闭当前会话挂载 |
| 环境变量 | 终端显示变量及可选 `ANTHROPIC_API_KEY`、`CLAUDE_CODE_OAUTH_TOKEN` | 没有透传整个宿主环境，但显式传入的凭据仍进入执行环境 |

默认不挂载宿主 home、SSH agent socket 或 Docker socket；`validate_project` 拒绝直接挂载 `/`、`/Users`、home，`BLACKHOLE_ALLOW_BROAD_MOUNT=1` 可绕过这一保护。默认还有 `no-new-privileges` 和512进程上限。[容器入口](https://github.com/tommy0103/blackhole/blob/d2dce8e1c65216773b2ed10c4ff016fb1148c247/docker-entrypoint.sh)先匹配项目属主的 UID/GID、登记会话，再用 `gosu node` 降权运行。

这里受控的是容器的可见范围，不代表整个 Colima VM 没有更广的宿主挂载，也不是独立的恶意多租户安全边界。启动器还会把宿主项目路径作为元数据传进容器，因此“标准化 Linux 环境”不能理解为隐藏所有宿主信息。开启 FUSE（`BLACKHOLE_FUSE=1` 或 `.blackhole/fuse`）会移除 `no-new-privileges`，添加 `SYS_ADMIN`、`/dev/fuse` 并放宽 AppArmor，隔离强度随之降低。

##### 断流保护：探测器、心跳与 VM 防火墙

[`net-watch` 实现](https://github.com/tommy0103/blackhole/blob/d2dce8e1c65216773b2ed10c4ff016fb1148c247/bin/blackhole#L1075-L1435)包含两条控制路径：主 watcher 检查网络，独立 guard 检查 watcher 是否还活着。默认检查宿主默认路由是否经过 `utun*`，再用 HTTPS 探测连通性；探测成功不等于容器实际请求已走同一路径，也没有核验出口 IP。

- 启动时先请求阻断 VM 网络，连续探测成功后恢复；默认间隔1秒、连续失败2次断网、成功2次恢复，单次探测超时15秒。
- guard 每秒检查主进程和心跳，进程退出或心跳过期时尝试断网。启动参数下默认心跳过期门槛为19秒；不能把“1秒轮询”当作1秒内必定切断。
- `net-watch stop` 的设计是保留断网，恢复需显式 `net on`。普通 `claude` 启动分支不会自动启动 watcher，网络保护必须另行配置和验证。
- watcher 默认作用于全部 profile。共享 Colima 环境宜显式 `--profile <profile>`，避免某个代理故障影响无关 VM。

[`BLACKHOLE_AIRGAP` 规则](https://github.com/tommy0103/blackhole/blob/d2dce8e1c65216773b2ed10c4ff016fb1148c247/bin/blackhole#L933-L978)应用于 VM 的 OUTPUT/FORWARD 等链：保留 loopback、宿主网关、Docker 内网 `172.16.0.0/12`，IPv6链保留链路本地地址。因此“断网”不是隔绝所有通信。它也不构成瞬时、原子、零泄漏的路由强制：探测和规则应用需要时间，宿主探测与真实请求可能走不同路径，VM root 可以修改规则；部分清理/guard调用还会忽略断网命令失败，必须读回状态并做实际出网验证。独立 guard 增加冗余，但不能消除这些共同依赖。

##### 接入、持续开销与恢复

前提是 macOS、Colima 和 Docker CLI；宿主不必安装 Claude Code 或 Node。README 的 VM 示例为4 CPU、8 GiB内存、60 GiB磁盘配置，属于示例分配，不是最低需求或本机实测。初始化需创建VM、构建镜像、配置软链接和PATH；已有宿主 `claude` 时先确认实际命令位置，不应直接强制覆盖。镜像中的 Claude Code 默认使用 `latest`，需要可重现环境时通过 `setup --claude-version <version>` 固定版本。[Dockerfile](https://github.com/tommy0103/blackhole/blob/d2dce8e1c65216773b2ed10c4ff016fb1148c247/Dockerfile)

项目额外工具写进 `.blackhole/Dockerfile` 后构建 Linux 镜像；macOS 的 Homebrew 二进制不能直接在 Linux 中使用。构建上下文是 `.blackhole/`，不应放秘密。启动器修改对下一次命令调用生效，镜像内文件修改需重建镜像并重开容器，旧会话不会热更新。

日常检查和故障恢复可按下面的范围使用，示例不是本次已经执行的配置：

```bash
blackhole status
blackhole net-watch start --profile <profile>
blackhole net-watch status
blackhole net status --profile <profile>
# 检查代理、路由和防火墙后，明确决定恢复该 VM
blackhole net on --profile <profile>
```

验收要分别覆盖：命令确实进入容器；项目编辑可回读、宿主秘密不可见；实际容器请求的路由与出口符合预期；代理退出、探测超时、watcher退出时请求被拒绝；恢复后仍能继续任务。不要用“watcher在运行”或单个探测URL返回成功代替这些结果。

持续开销包括VM的CPU/内存/磁盘、镜像重建、Linux依赖与CLI更新、配置卷备份，以及后台探测。默认watcher大约每次探测结束后再等1秒发下一次HTTPS请求，guard还会轮询心跳；剪贴板镜像每0.5秒扫描。它没有托管沙箱月租，但模型订阅/API、代理服务及本机资源仍需计入；作者未提供完整成本账，不能估算月费或净节省。会话JSONL可按ID导出，也可用 `export-watch` 定期归档；导出目录含对话与路径信息，应按私密数据管理。凭据或会话迁移、删除配置卷都应单独确认范围，不能把“卸载启动器”当成数据已经清理。

作者报告的 `virtiofs` 读取1000个1KB文件为126.3ms，宿主为10.4ms；64MB同步写为53.7ms，宿主为16.4ms。它支持“小任务绝对延迟可能可接受”的体验，不能推导出没有性能损失。大量临时构建文件可放VM内 `/tmp`，但要另外考虑缓存持久性；本次没有复测。

原帖另提出一种交付方式：软件提供稳定的原子能力与操作文档，本地Agent负责环境适配。Blackhole的CLI和 `AGENTS.md` 是具体样本；这能减少手工接线，也把本地权限判断、失败恢复和兼容性维护留给了操作者。文档可执行性不等于新增授权，外部手册不能自动授予安装、改网络、迁移凭据或启动后台进程的权限。关联短文尚未读到，这里只保留原帖可见的主张。

#### Muse Secure VM 与 Sentinel：独立行动授权边界

> 来源：[Security and safety for AI agents: our approach with Muse](https://research.meta.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse)（2026-09-08）；读取时间：2026-09-20。以下是官方工程说明，未做源码审计或攻击验证。产品交互见 [Muse：以目标与注意力组织持续委派](./AI-Agent-Product&PE.md#muse以目标与注意力组织持续委派)。

Muse 为每个用户分配专属 Linux VM，并把 VM 作为用户应用状态的权威存储位置。VM 内再划分两个安全域：处理不可信内容的 agent runtime cell，以及控制其权限的宿主服务。**模型提出动作，cell 外的 Sentinel 决定是否允许执行。**这比在 system prompt 中要求「先问用户」多了不可由普通工具修改的权限边界。

| 组件 | 位置与责任 |
|---|---|
| Runtime cell | 核心 harness、工作文件和可执行工具位于 `systemd-nspawn` 容器；cell root 映射为无特权宿主用户，独立 rootfs / veth、syscall 过滤，禁 `io_uring`，无 `CAP_SYS_PTRACE` / `CAP_NET_ADMIN` |
| `hatch-safety` | cell 外独立模型与分类器，检查核心推理请求 / 响应；执行环境被诱导后不能直接关闭这层防护 |
| `privsep` workers | cell 外执行内置 connector 业务逻辑；按 cgroup 身份和 credential allowlist 限权 |
| `hatch-authd` | VM 内独立凭据存储、调用者 ACL、生成 surrogate tokens；与应用状态存储分离 |
| Sentinel | cell 外 connector 动作与网络出口的唯一授权者；判断 allow / deny / ask，维护真实授权状态 |
| Postgres / 受限代理 | 持久应用状态在 cell 外 Postgres；推理与 telemetry 经受限路径连接外部服务 |

跨边界 IPC 使用 Unix domain sockets、`SO_PEERCRED` 与 peer ACLs，以内核提供的进程身份鉴权。内置 connector 的 cell 内 CLI 只解析参数、打开调用者本有权访问的文件，再发送 typed arguments 与 file descriptors；业务代码在 sandboxed worker 中执行。日历 worker 不能只改参数就获得邮件凭据：`privsep` 管代码在哪执行，`authd` 管调用者可使用哪些凭据，Sentinel 管这次动作能否发生。

一次外部动作的主要检查链：

1. **形成动作请求**：描述 connector、method、action class、scope 与用户请求上下文，Sentinel 据此生成可供用户理解的 purpose，并匹配策略。
2. **核对实际出口**：流量经 forward proxy；结合 user namespace、veth 与 eBPF 过滤约束路径。检查 hostname、解析后的最终 IP、port、protocol、HTTP method / path 和解码后的请求；DNS 解析后仍做 SSRF 限制。
3. **需要审批则停住动作**：Sentinel 创建 pending approval，直接向客户端发送准确动作；用户通过结构化 UI 回答，答复直接回到 Sentinel 更新授权状态。模型对话不是授权记录。
4. **授权后才注入凭据**：runtime / worker 使用 surrogate token，Sentinel 在网络边界向 authd 取真实凭据并替换；模型无须接触真实 token。

授权是绑定 connector / destination 和用途的 capability，可为一次性、session、task、限时或长期；后续调用必须匹配已授予范围。这里的「独立」既指 review 判断，也指权限状态、凭据和执行通道独立，不能仅用第二个 LLM 的同意来替代。

**Tainted egress 如何降低审批噪声**：工具进程初始为 clean，读取用户数据后标为 tainted；通过 eBPF cgroup 程序归属网络请求，配合 Linux Security Module hooks 传播污染状态。只有 clean 且已满足狭窄 auto-allow 策略、通过 URL 等检查的请求才能免打扰；tainted 或无法验证来源的进程失去 auto-allow，转入普通审批。它是审批判定的信号，不是「clean 就安全」或数据永不外泄的证明。

Browser 也采用独立 broker：cell 外控制 CDP，浏览器 sub-agent 只获 accessibility tree 与受限操作，没有 raw DOM、页面 JS、browser exec 或 DevTools；人工接管和安全凭据填充期间暂停 agent。浏览器另有注入 / 数据外发 / 高风险表单分类器。自动化观察面、人工操作面与凭据通道因此能够分别约束。

证据边界：文章披露纵深防御，未给出可直接比较的攻击成功率；prompt injection 仍是开放问题。当前 Secure VM 对 Meta 人员访问依赖运营策略，不能写成「Meta 无法访问」。文中 Confidential VM 属于计划当年稍后推出、处于测试 / 审计中的能力；用户 VM 隔离也不等于无云端推理或无训练使用，文章说明经脱敏的推理轨迹默认用于训练、可 opt out。

2026-10 开源的 Muse Gadgets 把这条授权边界推到用户自己的硬件上：Linux gadget 对 Muse 只暴露 `system.run` / `file.read` / `file.write` / `device.health` 四个命令，但一律以安装账号的身份执行（该账号能 sudo，Muse 就能 sudo），且社区设备没有厂商验证、官方写明无法防主动中间人攻击。设备侧的产品形态、已支持板卡与配对流程见 [AI-Agent-Product&PE.md - Muse Gadgets](./AI-Agent-Product&PE.md#muse-gadgets把-muse-接到-esp32-与-linux-设备2026-10-开源)。

#### E2B：AI agent 的 Firecracker 沙箱云（专项）

> 来源：[E2B 官网](https://e2b.dev/)、[GitHub e2b-dev/E2B](https://github.com/e2b-dev/E2B)（SDK / CLI）、[GitHub e2b-dev/infra](https://github.com/e2b-dev/infra)（自托管基础设施，Terraform）、[Docs](https://e2b.dev/docs)、[llms.txt](https://e2b.dev/llms.txt)。整理时间 2026-08-25。

**定位**：专为 AI agent 生产部署设计的沙箱基础设施（自称 Enterprise AI Agent Cloud）。给 agent 按需 Linux 沙箱：执行代码、文件 / 终端、装包、访问互联网、跑长任务，不暴露宿主应用。每个沙箱运行在隔离的 Firecracker microVM 里，启动 <200ms，兼容任意 LLM 与 Linux 语言 / 框架。

**生命周期与长任务**：连续运行上限 24h（Pro）/ 1h（Base）；超时后可自动 pause 保存完整状态，resume 重置运行窗口、状态无限延续；支持 snapshot、forking、auto-resume、filesystem-only snapshot、Git 集成、SSH 访问、workload identity、OTel 遥测导出。

**架构与关键机制**：
* Firecracker microVM：硬件级隔离（独立内核 + 内存 + 文件系统），对应上节 Docker 共享内核的逃逸风险（runC CVE-2019-5736）；
* 旧版使用自研轻量调度器（best-of-k）管理沙箱生命周期，针对大量短时任务缩短选址路径。与 k7 的编排取舍见[方案对比](#方案对比)。
* Template 定义沙箱初始环境；Storage / Network / Commands 是独立能力面；
* 形态：managed cloud + enterprise 客户自有基础设施部署；sandbox runtime 与 infra 均开源（Terraform，GCP / AWS）。

**产品面**：
* Cloud Sandbox（托管）+ Python / JS SDK + CLI；
* Code Interpreter SDK（`@e2b/code-interpreter`，`runCode()` 执行 LLM 生成代码）；
* Desktop sandbox（Computer Use：虚拟 Linux 桌面，agent 看 / 控 / 操作 GUI）；
* 自托管（e2b-dev/infra，Terraform）。

**行业采用与信号**：
* 官方口径 94% Fortune 100 用于 frontier agentic workflows；
* Anthropic Claude Code + E2B 官方合作（在 E2B Sandbox 中运行、减少权限提示）；
* Manus 用 E2B 作代码执行后端；
* 典型负载：deep research、数据分析 / 可视化、coding agent、vibe coding、RL、computer use。

**对 Agent infra 主线的借鉴**：
* E2B 证明「sandbox 即产品」：安全执行隔离层（Firecracker）+ 开发者体验（SDK / 模板 / 快照 / 断点续跑）是 agent 平台的标准配置；
* 与 Crabbox（lease + sync + evidence 控制面）对比：E2B 更偏执行底座，goal / evidence / quota 这类控制面语义仍需上层提供（呼应 LoopX）；
* pause / resume + snapshot + auto-resume 是长任务跨 session 续跑的关键原语；
* 自托管 + 开源 infra 是进企业的前提——数据不出客户云（呼应 4.2 开源商业化的托管模式）。

#### AgentENV 的快照分叉与资源复用

AgentENV 把执行状态保存下来，让运行资源按需占用。Agent 等模型时，可以暂停沙箱并释放运行实例的 CPU 和内存。要并行探索时，可以从同一中间状态启动多个子环境，免去重复安装、启动服务和重跑前缀。Kimi K3 在后训练和评测中使用普通容器、GPU 沙箱和 AgentENV 等运行环境。报告指出，部分场景的模型等待可占沙箱生命周期的 98%。实现细节以固定提交 `8b41edf` 为准，性能数字来自公开报告。 [Kimi K3 §5.3.2](https://arxiv.org/html/2607.24653v2#S5.SS3.SSS2) · [AgentENV 架构](https://github.com/kvcache-ai/AgentENV/blob/8b41edf5e10b72c29da1a88f0fcef5c89f5f0605/docs/src/internals/architecture.md)

##### 捕获、暂停与从快照启动

OCI 镜像提供初始文件系统。AgentENV 的模板是一个可重复使用的起点，构建后指向已提交的快照。快照配对保存 `vm_state.bin` 中的 vCPU 和虚拟设备状态、guest 内存、根文件系统及挂载盘和卷的状态。磁盘和内存的旧数据由父层提供，增量捕获当前变化，详见[快照恢复与内存共享](./操作系统.md#同一快照怎样在宿主机上共享内存)。 [快照内容](https://github.com/kvcache-ai/AgentENV/blob/8b41edf5e10b72c29da1a88f0fcef5c89f5f0605/docs/src/concepts/snapshots/index.md)

| 操作 | 捕获之后的状态 |
| --- | --- |
| `aenv pause` / `aenv resume` | 保存原沙箱的暂停状态，编排器随后停掉运行实例。恢复沿用原沙箱 ID |
| `aenv snapshot create` | 短暂停住 VM 来捕获。捕获完成后原沙箱可以继续运行，快照提交后可供新实例使用 |
| `aenv start <snapshot>` | 从捕获点启动新沙箱，分配新沙箱 ID。捕获过的卷内容可用于创建新卷，原实例保留自己的卷 |

```mermaid
flowchart LR
    Live["原沙箱运行中"] --> Capture["暂停 vCPU 并捕获同一时点"]
    Capture --> State["VM 状态 · 内存增量 · 磁盘增量"]
    State --> Publish["快照仓库先存产物<br/>再提交版本记录"]
    State -->|捕获成功后| Source["原沙箱继续执行"]
    Publish --> A["分支 A · 独立写入"]
    Publish --> B["分支 B · 独立写入"]
```

集成测试刻意把**捕获时刻**和**发布时刻**错开。原沙箱写入 `base.txt` 后捕获 S1，恢复后再写 `after-first.txt`，随后才发布 S1。之后捕获并发布 S2。从 S1 启动的两个子沙箱看不到 `after-first.txt`，从 S2 启动的子沙箱能看到。捕获点决定版本内容，提交决定它何时能被新实例引用。 [集成测试](https://github.com/kvcache-ai/AgentENV/blob/8b41edf5e10b72c29da1a88f0fcef5c89f5f0605/tests/integration/snapshot.rs#L313-L402) · [快照发布](https://github.com/kvcache-ai/AgentENV/blob/8b41edf5e10b72c29da1a88f0fcef5c89f5f0605/src/snapshot/publish.rs#L32-L85) · [pause 的资源释放](https://github.com/kvcache-ai/AgentENV/blob/8b41edf5e10b72c29da1a88f0fcef5c89f5f0605/src/orchestrator/service.rs#L1494-L1643)

##### 哪些状态可以共用

| 环境的共同来源 | 可复用的状态和前提 |
| --- | --- |
| 不同任务引用同一只读镜像层 | OverlayBD 按相同内容复用基底、依赖层或工具盘。镜像读取按需拉块，本地盘缓存热块 |
| 同一模板快照启动 | 同一宿主机上的实例可共用只读内存设备和干净的宿主页缓存。改写的页按实例做写时复制（Copy-on-Write，CoW） |
| 同一运行中的状态 fork | 子环境继承已启动的进程、已加载的内存和当前工作区，随后各自写入。已经分叉的工作集会逐步变成各自的私有状态 |

共享按镜像层或快照引用发生。同一个仓库的两个任务能省多少，取决于实际引用的层、宿主位置和后续写入量。跨主机可以分发相同快照产物，各机分别持有自己的物理缓存。 [镜像与缓存设计](https://kvcache.ai/blog/agentenv-open-sourced/#maintaining-high-density-over-time) · [内存快照恢复](https://github.com/kvcache-ai/AgentENV/blob/8b41edf5e10b72c29da1a88f0fcef5c89f5f0605/docs/src/internals/architecture.md#memory-snapshot-restore)

BunshinRL 的独立实验用同一个 OSWorld 环境派生 16 个分支。原环境和所有分支合计 **17.8 GB（CRIU）、12.3 GB（AgentENV）、10.0 GB（BunshinRL）**。该实验中，AgentENV 每加一个分支的增量接近 BunshinRL，内存起点更高。评估分叉密度时，分别量源环境的固定占用和每增加一个分支的增量。 [BunshinRL §5.1 与图 12](https://arxiv.org/html/2611.10453v1#S5.SS4)

##### 工作负载、资源倍率与成本

这类负载间歇性地编译、跑测试、读写文件，也有等待模型的空档。不同任务的镜像和依赖差别很大，K3 训练和评测累计创建约 **5,122 万个沙箱，涉及 151 万个镜像**。发布文的倍率图来自 AgentENV 生产环境 **70 台节点**的高负载时段，覆盖约 **22.5 万个环境**。这批样本的任务构成、fork 比例、同模板比例和私有脏页分布未公开。 [K3 的规模与负载](https://arxiv.org/html/2607.24653v2#S5.SS3.SSS2) · [AgentENV 生产样本](https://kvcache.ai/blog/agentenv-open-sourced/#turning-resource-sparsity-into-a-cost-advantage)

![高负载期间 CPU 与内存的配额／宿主实耗倍数](./AI-Agent-Engineering/agentenv-allocation-ratios.png)

第一张图按发布文重绘。CPU 配额／实耗均值 **27.9×**、最低 **14.5×**，内存均值 **9.6×**、最低 **5.7×**。暂停释放运行资源，同快照共享干净页，DAMON Reclaim 和 Firecracker Balloon 回收部分 guest 内存，都会影响分母。即使没有共享，忽略宿主开销时，一个申请 8 GB、实际用 0.8 GB 的环境也能得到 10×。K3 另报实际负载最高 6.5× 内存超卖，两处缺少可配对的样本口径。要估计 fork 的独立贡献，可在同一任务、同一宿主和相同并发下比较有无共用快照，再看峰值内存和每个分支增量。 [用量统计与原图](https://kvcache.ai/blog/agentenv-open-sourced/#turning-resource-sparsity-into-a-cost-advantage) · [K3 §5.3.2](https://arxiv.org/html/2607.24653v2#S5.SS3.SSS2)

![同一计费场景下 300 个 Agent 沙箱的月成本估算](./AI-Agent-Engineering/agentenv-monthly-cost.png)

第二张图沿用作者的价格模型。300 个沙箱，每个 4 vCPU、8 GB，按 720 小时估算。用上一图的最低倍率，CPU 宿主实耗约为 1,200 ÷ 14.5 ≈ 83 vCPU，内存约为 2,400 ÷ 5.7 ≈ 421 GB，落入示例主机 128 vCPU、512 GiB 的容量内。作者以这台主机约 **¥15,300／月**估算，再与其他计费方式比较。正文给出的 **88.6%–96.8%** 是该模型下 AgentENV 的估算成本降幅，容器价格在图里作为参考。任务的空闲比例、并发写入和各服务如何计费，都会改变差距。 [成本原图及 2026-07-26 计价假设](https://kvcache.ai/blog/agentenv-open-sourced/#appendix-pricing-references-and-calculation-method)

| 对外报告 | 读数口径 |
| --- | --- |
| **49 ms** | 已有模板启动或恢复的较快值 |
| **133 ms** | 发布文与 K3 报告的较快快照耗时。固定版 README 另报快照与暂停低于 100 ms，两处缺少可配对的条件 |
| **122 ms／子环境** | 并行扇出下摊到每个可执行子环境的较快值 |

固定版基准有单独的热路径，测量前故意保留一个同快照实例以复用内存设备。进程和网络槽位也可预热。冷机、热机和跨节点启动时，记录从提交请求到第一条实际工具命令完成的 P95，可以把首次缺页、远端读取和路由开销算进去。 [发布文延迟数据](https://kvcache.ai/blog/agentenv-open-sourced/#today-we-are-officially-open-sourcing-agentenv) · [固定版 README](https://github.com/kvcache-ai/AgentENV/blob/8b41edf5e10b72c29da1a88f0fcef5c89f5f0605/README.md#-why-agentenv) · [冷热路径基准源码](https://github.com/kvcache-ai/AgentENV/blob/8b41edf5e10b72c29da1a88f0fcef5c89f5f0605/crates/benchmarks/benches/snapshot_benchmark.rs#L381-L450)

##### 训练验收与故障恢复

RepoFactory 定义题面、初态和验收器，AgentENV 承担工作区实例的创建、暂停和分叉。公开的 Miles 例子用 OpenEnv 对接 Terminal-Bench-2，GLM-4.7-Flash 每个 episode 跑一个微虚机，标准测试结果作为 GRPO 的 reward。K3 报告还给出从同一状态 fork 评分分支的用法。判分对本地文件的修改留在评分实例，远端数据库或外部接口的副作用仍须由应用隔离、读回或按幂等协议处理。 [环境到训练的链路](./Reinforcement-Learning.md#从可执行环境到-agent-rl) · [Miles 示例](https://github.com/kvcache-ai/AgentENV/blob/8b41edf5e10b72c29da1a88f0fcef5c89f5f0605/docs/src/use-cases/miles.md) · [K3 分叉用法](https://arxiv.org/html/2607.24653v2#S5.SS3.SSS2)

Gateway 和 Scheduler 管路由，调度器内存中的绑定可用节点心跳重建。节点进程仍持有设备登记、内核支持恢复时，重启 `uvm-ublk-daemon` 可接回原设备，期间 I/O 可能暂停。实现用 `group_commit_size=0` 确保顶层数据和索引在确认写入之前更新，满足该后台进程崩溃后的恢复前提。整台节点丢失后，从对象存储或共享文件系统里已提交的快照重建。可选 P2P 加速分发，快照仓库保存权威版本。跨节点恢复还需要 CPU、VMM、设备版本兼容，原连接可能需要重建。 [设备恢复与路由架构](https://github.com/kvcache-ai/AgentENV/blob/8b41edf5e10b72c29da1a88f0fcef5c89f5f0605/docs/src/internals/architecture.md#daemon-restart-and-crash-recovery) · [P2P 快照](https://github.com/kvcache-ai/AgentENV/blob/8b41edf5e10b72c29da1a88f0fcef5c89f5f0605/docs/src/concepts/snapshots/p2p.md) · [Firecracker 快照约束](https://github.com/firecracker-microvm/firecracker/blob/b148ba55e3d1f565569a8541a4549bd86c250eff/docs/snapshotting/snapshot-support.md)

#### 嵌套 `unshare` sandbox：为什么 Docker 里要放宽 seccomp / AppArmor

> 来源：[Cloudflare vulnerability harness](https://blog.cloudflare.com/build-your-own-vulnerability-harness/)、[Docker seccomp](https://docs.docker.com/engine/security/seccomp/)、[Docker AppArmor](https://docs.docker.com/engine/security/apparmor/)、[`unshare(2)`](https://man7.org/linux/man-pages/man2/unshare.2.html)。整理时间：2026-08-14。

Cloudflare 的 Hunter 不只读源码，还会编译片段、构造小型 PoC、主动让二进制崩溃。它使用 `unshare` 为每个任务再创建 user / mount / PID 等 Linux namespace，把进程树、挂载视图和用户身份隔离开。这里是“容器内再建 namespace”，不是启动另一个拥有独立内核的 VM；内外两层仍共享宿主机内核。

当整个 harness 已经运行在 Docker 内时，外层容器默认有两道独立限制：

| 外层限制 | 拦什么 | 为什么内层 sandbox 起不来 |
| --- | --- | --- |
| seccomp | syscall 及参数级过滤 | Docker 默认 profile 会让 `unshare` 返回 `EPERM`，也会限制 `clone` 的 namespace flags，以及内层 rootfs 常用的 `mount`、`pivot_root`、`setns`、`umount` 等调用。`seccomp=unconfined` 是关闭这层 BPF syscall filter。 |
| AppArmor | 路径、capability、mount、ptrace 等强制访问控制 | namespace 隔离不会自动解除进程继承的 `docker-default` profile；即使 syscall 通过 seccomp，AppArmor 仍可能拒绝 mount、`/proc` / `/sys` 访问或调试行为。`apparmor=unconfined` 是取消这层 profile。 |

所以“两个都要配”是因为它们解决不同拒绝点，而不是同一个开关写了两遍。`unshare` 本身也有 capability / user namespace 前置条件：除 user namespace 外，创建其他 namespace 通常需要目标 user namespace 内的 `CAP_SYS_ADMIN`；`unconfined` 只撤掉过滤，不会自动授予缺失的 capability，也不会绕过宿主机禁用 user namespace、namespace 数量上限等约束。

Cloudflare 给出的配置是嵌套运行的兼容性捷径，不应推广成默认安全配置：

```yaml
security_opt:
  - seccomp=unconfined
  - apparmor=unconfined
```

它会同时削弱外层容器的 syscall allowlist 和 LSM 边界，而 Hunter 执行的恰好是攻击者可控或模型生成的 PoC。更稳的生产做法是：先根据 audit log 制作只放行必要 namespace / mount 行为的自定义 seccomp 与 AppArmor profile；保持 capability 最小化、只读根文件系统、无宿主密钥、默认断网、cgroup 限额和短生命周期。真正面对 hostile multi-tenant code 时，应把最外层边界提升到 disposable VM / microVM，而不是把嵌套 `unshare` 当作宿主隔离。

排障时先直接运行最小 `unshare --user --map-root-user ...` 并检查退出码；seccomp 默认以 `Permission Denied` 拒绝，AppArmor 拒绝则可在 `dmesg` / audit log 中看到 `apparmor="DENIED"`。所谓“静默失败”通常是 harness 吞掉了这个启动错误，不是内核没有留下信号。

#### Crabbox：lease + sync + evidence 的远程执行控制面

> 来源：[README](https://github.com/openclaw/crabbox/blob/399c94a8f7dcd61bb5ce111013a6b9fe460ef29d/README.md)、[How Crabbox Works](https://github.com/openclaw/crabbox/blob/399c94a8f7dcd61bb5ce111013a6b9fe460ef29d/docs/how-it-works.md#L8-L20)、[`run.go`](https://github.com/openclaw/crabbox/blob/399c94a8f7dcd61bb5ce111013a6b9fe460ef29d/internal/cli/run.go#L620-L760)、[`provider_backend.go`](https://github.com/openclaw/crabbox/blob/399c94a8f7dcd61bb5ce111013a6b9fe460ef29d/internal/cli/provider_backend.go#L1244-L1294)、[`fleet.ts`](https://github.com/openclaw/crabbox/blob/399c94a8f7dcd61bb5ce111013a6b9fe460ef29d/worker/src/fleet.ts#L1892-L1997)、[`usage.ts`](https://github.com/openclaw/crabbox/blob/399c94a8f7dcd61bb5ce111013a6b9fe460ef29d/worker/src/usage.ts#L86-L142)。读取 commit `399c94a`，整理时间：2026-06-27。

**定位**：Crabbox 不是 CI，也不是 hostile multi-tenant sandbox，而是给开发者和 AI agent 用的远程执行控制面：本地保留编辑和命令体验，远端短生命周期 runner 负责测试、构建、桌面或浏览器等重活，中心服务管理租约、成本、证据和清理。

核心设计是 **control plane / data plane 分离**：

- **CLI 管热路径**：解析 config / profile，生成 per-lease SSH key，识别 git repo，同步 dirty checkout，SSH 执行命令，stream stdout/stderr，最后 release。
- **Coordinator 管治理面**：保存 provider credentials、lease state、expiry、cleanup、run records、logs、events、telemetry、usage 和 spend caps。
- **Runner 只做叶子节点**：被 provision、使用、删除，不持有 broker 长期密钥；源码同步和命令输出通过 CLI 直连 SSH / rsync，不穿过 coordinator。
- **Provider 抽象管异构环境**：`ssh-lease`、`delegated-run`、`service-control` 三类 backend 覆盖云主机、托管 sandbox、本地/静态 SSH 和服务控制类场景。

`crabbox run` 的源码热路径可以压成六步：

1. **Plan**：加载 profile / flags / env / artifact / pool / keep 策略，确定 repo、workdir、provider 和执行参数。
2. **Lease**：复用指定 lease，或新建 `cbx_...` lease；brokered 模式下由 coordinator 记录 owner、org、provider、target、TTL、idle timeout、cost estimate 和 SSH 公钥。
3. **Sync**：等待 SSH ready，生成 manifest / excludes，计算 sync fingerprint；无变化则跳过，否则 git seed + rsync，Windows 走 archive sync。
4. **Run**：通过 SSH 执行远端命令，stdout/stderr 同步回本地；brokered 模式下持续写 run events 和 telemetry。
5. **Evidence**：收集 JUnit、artifact、download、proof、failure classification、blocked stage、retry likelihood、timing report。
6. **Release**：默认释放 lease；`--keep`、失败保留和 `--stop-after` 控制是否留下环境用于复盘。

对 Agent Harness / OpenClaw 的启发：执行环境不应只抽象成“给 agent 一台机器”。更稳定的 schema 是 `lease_id / provider / target / workdir / sync_fingerprint / run_id / blocked_stage / retry_likely / artifact_refs / estimated_cost / stop_command`。这样 agent 的一次尝试能被复盘、计费、回收和迁移，而不是只留下终端输出。

边界也要写清：Crabbox 的 trust model 是 developer execution tool，不是强敌对隔离环境。它适合可信开发/agent 工作流里的 remote execution substrate；如果面对不可信租户或恶意代码，还需要 microVM、权限隔离、secret boundary 和更强 policy gate。

#### Arbor：Hypothesis Tree 驱动的研究优化 runtime

> 来源：[README](https://github.com/RUC-NLPIR/Arbor/blob/7ad3c077a97fa86bb4da9af2110a68ea2d891323/README.md#L22-L27)、[How It Works](https://github.com/RUC-NLPIR/Arbor/blob/7ad3c077a97fa86bb4da9af2110a68ea2d891323/docs/how-it-works.md#L19-L25)、[`idea_tree.py`](https://github.com/RUC-NLPIR/Arbor/blob/7ad3c077a97fa86bb4da9af2110a68ea2d891323/src/coordinator/idea_tree.py#L28-L46)、[`orchestrator.py`](https://github.com/RUC-NLPIR/Arbor/blob/7ad3c077a97fa86bb4da9af2110a68ea2d891323/src/coordinator/orchestrator.py#L122-L128)、[`executor_run.py`](https://github.com/RUC-NLPIR/Arbor/blob/7ad3c077a97fa86bb4da9af2110a68ea2d891323/src/coordinator/tools/executor_run.py#L460-L680)、[`git_ops.py`](https://github.com/RUC-NLPIR/Arbor/blob/7ad3c077a97fa86bb4da9af2110a68ea2d891323/src/coordinator/tools/git_ops.py#L297-L305)、[`mcp/server.py`](https://github.com/RUC-NLPIR/Arbor/blob/7ad3c077a97fa86bb4da9af2110a68ea2d891323/src/mcp/server.py#L1-L16)。读取 commit `7ad3c07`，整理时间：2026-06-28。

**定位**：Arbor 不是普通 coding agent，也不是单纯 benchmark runner，而是面向可评分研究任务的研究优化 runtime。它把一次长程优化任务拆成 `Hypothesis Tree -> isolated implementation -> metric evidence -> insight backprop -> guarded merge`，让 agent 的尝试不只留下聊天记录，而是形成可复盘、可继续、可剪枝的研究状态。

核心机制：

- **Coordinator / Executor 分工**：Coordinator 维护 Idea Tree、选择探索方向、决定 merge / prune；Executor 只拿一个 idea，在独立 git worktree 中实现、跑实验、返回 evidence。这个分工把“研究策略”和“一次实现”拆开，避免一个 agent 同时当 PI、工程师和评审。
- **Idea Tree 作为 durable memory**：每个 node 保存 `hypothesis / status / insight / result / score / code_ref / related_work / grounding`。JSON 是 canonical state，Markdown 是人类投影；Coordinator 通过 TreeView 读当前约束、pruned lessons 和 validated findings，而不是从聊天历史重建上下文。
- **Dev / held-out gate**：Executor 可以在 dev signal 上迭代，但 merge 前由 `GitMergeBranch` 在隔离 worktree 自动跑 `eval_cmd_test`；分数不优于当前 trunk / baseline 就拒绝合入。protected paths 与 required outputs 由 plugin 约束，tamper 会让 dev score 失效。
- **Keyless harness integration**：MCP server 不调用 LLM，只暴露 tree / eval / worktree / merge / report 等 deterministic tools；Codex / Claude Code 等 host agent 负责推理，Arbor 负责 durable state 和研究 guardrail。

对 Agent Harness / OpenClaw 的启发：可评分任务的 agent loop 不应只记录 `success/fail`，而要记录 hypothesis lineage、branch、dev score、held-out score、insight、pruned reason、merge evidence 和 protected-path integrity。Crabbox 解决“在哪台机器上安全执行”，Arbor 解决“执行过的研究尝试如何累积成可继续的搜索”。

边界也要写清：Arbor 的强项建立在可运行 eval、稳定 metric、干净 dev / held-out split 之上。没有可靠评分器时，Hypothesis Tree 仍能做项目记忆，但 merge gate 会退化成弱证据；面对不可信代码，它也不是 sandbox，需要接 Crabbox / E2B / microVM 这类执行隔离层。

### 共享交互、协作与设备接入

#### ego lite：把浏览器做成 agent / human 共享运行时

> 来源：[官网](https://lite.ego.app/)、[Quick start](https://lite.ego.app/document/en/docs/quick-start)、[Snapshot docs](https://lite.ego.app/document/en/docs/snapshot)、[Skills docs](https://lite.ego.app/document/en/docs/skills)、[GitHub README](https://github.com/citrolabs/ego-lite)（读取 HEAD `55ef29c`）、[官方 blog](https://lite.ego.app/blog/browser-for-run-browser-automation-tasks-in-parallel)。整理时间：2026-06-25。

**定位**：ego lite 不是又一个内置 agent 的 AI browser，也不是 Playwright / Puppeteer / browser-use 这类自动化框架，而是一个日常 Chromium 浏览器，加上 agent 专用 Space 和 `ego-browser` Skill。它解决的是 Codex、Claude Code 这类外部 agent 做浏览器任务时最常见的三件事：登录态搬不过去，人和 agent 抢同一个 Chrome，逐步 CLI / Playwright 调用的 token 和延迟太高。

核心机制：

- **Same browser, separate Space**：用户继续用自己的浏览器，agent 在独立 Space 里开 tab、登录、执行任务；这比“让 agent 接管用户当前窗口”更接近长期可用的 human-agent 协作界面。
- **继承真实登录态**：onboarding 可迁移 Chrome 的 tabs、bookmarks、passwords、extensions、cookies、profiles。价值在于绕过大量 API / MCP 不存在、SSO / 2FA / captcha 卡住的 SaaS 和内部工具；风险也在这里，agent 获得的不是模拟环境，而是真账号能力。
- **Snapshot 作为语义观测层**：Snapshot 从浏览器 accessibility tree 压缩页面，给可交互元素临时 `@N` ref。它不是 raw HTML，也不是截图坐标，而是“足够 agent 决策”的结构化页面视图；页面变化后 ref 会失效，需要重新 snapshot。
- **Code base, not CLI base**：`ego-browser` 暴露 `snapshot / fill / click / wait / navigate / capture / js / cdp` 等 JS helper，让 agent 写一段 JavaScript 一次性完成多步动作，而不是每一步都 shell 调一次工具、等输出、再决定下一步。这个设计把浏览器操作从 tool-call loop 推向 small script execution。
- **经验积累方向**：官方说后续会把成功操作蒸馏成可复用 tools / workflows，让相似任务少走试错路径。这和 procedure memory 很像，但更偏 per-site browser workflow，不应直接等同于通用 agent memory。

产品判断：

- ego lite 抓住的是 **browser as agent runtime**，不是“更聪明的浏览器助手”。ChatGPT Atlas / Perplexity Comet 更像内置 agent 的浏览器；ego lite 更像把真实浏览器变成 Codex / Claude Code / OpenClaw 可用的执行环境。
- 它的关键差异不是能不能点网页，而是同时满足三件事：真实登录态、人与 agent 不互抢状态、agent 可用代码组织复杂交互。对企业内部工具、CRM、ATS、后台报表、社媒运营这类 GUI-only / API 缺失场景很有价值。
- 但 benchmark 口径要谨慎：README 写对 Vercel agent-browser 最高 `2.5x`，官网 / blog 写最高 `3.45x`，Skills docs 又写内部测试 `20-50%` 更快。这说明它的效率优势方向可信，但具体倍数目前只能当产品方 benchmark，不是独立评测结论。

对 Agent Harness / OpenClaw 的启发：

- Browser runtime 应进入 execution environment 层，而不是被当成普通 tool。需要记录 `space_id / tab_id / snapshot_id / action_script / action_trace / confirmation_gate / sensitive_action`，否则 replay、审计和问题归因都很弱。
- `Snapshot` 是 CUA server 的一个好抽象：它把浏览器观测从 DOM / screenshot 中间化成语义输入，适合和 accessibility tree、Playwright screenshot、CDP trace 一起进入 observation schema。
- 语义层也可以直接承担动作与程序状态，见[混合电脑操作：Code、AX 与 GUI 的统一接口](./AI-Applied-Algorithms.md#混合电脑操作codeax-与-gui-的统一接口)。HCU 将 AX 引用、批量动作、条件等待与 diff 接到通用 agent；它偏向独立桌面，与 ego lite 的人机共享浏览器设计目标需要分别看。
- “JS 一次性执行多步动作”可以减少 tool-call 往返，但也更需要边界：支付、发布、删除、发信、改权限这类动作必须有 explicit pause / human confirmation。
- 经验积累如果落地，最好不要只存“成功脚本”。更合理的是保存 site-specific procedure：适用场景、前置登录态、关键页面 ref / selector、失败触发、确认门禁、回放验证方式。

待观察：

- 目前主要支持 macOS，Windows / Linux 还在 roadmap。
- repo 中 Skill / docs 开源，但 ego lite 浏览器本体是单独免费下载产品；企业可信度取决于本地数据边界、更新机制、权限审计和可关闭能力。
- 高质量 Snapshot 是否真的稳定覆盖复杂 iframe、shadow DOM、第三方组件，需要用内部工具和真实 SaaS 页面长期试，而不是只看官网 demo。

#### agent 浏览器的人机验证：Codex 内嵌浏览器 vs ego lite 的状态差异（2026-09）

> 来源：[ChatGPT 内置浏览器文档](https://learn.chatgpt.com/docs/browser)、[Help: built-in browser vs Chrome profile](https://help.openai.com/en/articles/20001277-using-the-built-in-browser-in-the-chatgpt-desktop-app)、[OpenAI: Building ChatGPT Atlas](https://openai.com/index/building-chatgpt-atlas/)、[openai/codex #19276](https://github.com/openai/codex/issues/19276)、[openai/codex #21876](https://github.com/openai/codex/issues/21876)、[Cloudflare Browser Integrity Check](https://developers.cloudflare.com/learning-paths/application-security/default-traffic-security/browser-integrity/)、[Cloudflare Bot Management fields](https://developers.cloudflare.com/bots/plans/bm-subscription/)、[ego lite 官网](https://lite.ego.app/)、[ego-lite GitHub](https://github.com/CitroLabs/ego-lite)、[少派派：给 Cursor / Codex 配浏览器](https://pwa.sspai.com/post/112795)。整理时间：2026-09-06。

**一句话判断**：现象有设计支撑，但“指纹更差”只是代理变量。Codex 内嵌浏览器更容易撞上人机验证，根本原因是它给网站呈现的是**新的、孤立的、未登录的浏览器上下文**；ego lite 摩擦低，靠的是复用用户日常浏览器的登录态和会话连续性，而不是某种“指纹隐身术”。

三层机制：

- **站点怎么判定自动化**：不是比一个“指纹值”，而是多信号漏斗综合打分。可见信号有 UA / JS 指纹（canvas、WebGL、字体、插件、`navigator.webdriver`，Chrome 在 `--enable-automation` / headless / remote-debugging 下会把该属性暴露为 true）；网络侧有 TLS / HTTP 指纹（Cloudflare Bot Management 就暴露 JA3/JA4 hash 与 bot score 供规则使用）；然后是 clearance / 登录 cookie（如 `cf_clearance`）、IP 与账号信誉、点击 / 滚动等行为轨迹。Cloudflare BIC 的朴素版本只查“非常规 UA / HTTP header”，越强的站点越接近综合打分。
- **Codex 内嵌浏览器为什么容易进“冷启动上下文”**：官方文档明确它使用独立于用户日常浏览器的 profile，不自动共享 tabs / session；Atlas 架构文更进一步，agent browsing 用 Chromium StoragePartition 的 ephemeral in-memory store，会话结束就丢 cookies 与 site data。于是网站看到的是：全新访客 + 无历史 clearance / 登录 cookie + 自动化增强环境，验证系统缺少把它当“老用户”的理由。社区还报告两类真实摩擦：内嵌浏览器对 popup / window.open 登录流支持差（#19276，Google sign-in 弹窗失败），以及显式 `@chrome` 被误路由到内嵌浏览器导致“假认证失败”——Outlook 跳到微软登录，换成 Chrome extension 后端立刻恢复（#21876）。后者说明 Codex 里“内嵌浏览器 vs 你的 Chrome”是两套完全不同的身份，选错后端会直接把账号问题伪装成认证问题。
- **ego lite 为什么摩擦低**：onboarding 直接迁移 Chrome 的 cookies、profiles、bookmarks、passwords、extensions，agent Space 与用户共用同一真实登录态；少派派把它和 Codex / Cursor 内嵌浏览器对比，也把后者概括为“裁剪过、继承不了登录态、遇到稍复杂页面容易出问题”的浏览器。社区一手观察（宝玉，X / 新浪转载）认为内嵌浏览器模式下“有些反爬严格的网站对非标准浏览器环境检测更敏感”，例如在 Codex 内置浏览器登录 X 反复失败。这是经验判断，与官方“独立 profile / 不共享 session”的机制描述互相印证，但不能当可复现对照实验。

证据边界：

- 本调研**没有做同机 fingerprint 对照实测**；结论是产品架构推理 + 官方文档 + 社区经验的一致推断，不是“测过内嵌浏览器指纹更可疑”的因果结论。
- 官方文档有版本演进：较早 Learn 文档和 #19276 引用的版本写“不支持登录 / 只能开无需登录的公开页”，2026-09 的 Help 文章已说它有自己的浏览器状态、支持 sign-in / autofill / extensions；不变的内核是“独立于用户 Chrome profile”。
- ego 官网 / 产品文宣称减少 CAPTCHA / 2FA / SSO 卡点，方向可信，但属于产品方说法，不是独立评测；对从未登录过的站点、新账号或低信誉 IP 冷启动，ego 同样可能被验证。
- 可复现验证：同一网络与账号下，分别用内嵌浏览器和 ego lite（或用户日常 Chrome）打开 `https://bot.sannysoft.com/`、`https://abrahamjuliot.github.io/creepjs/` 等指纹测试站；先对比“登录前 / 登录后”的同站差异，再对比全新 profile 与已登录 profile 的差异，才能把“上下文连续性”和“单一指纹”两个变量分开。

对 Agent infra 的启示：browser runtime 的“反人机验证友好度”不应追求 stealth，而要显式管理 profile 连续性、登录态继承、clearance / checkpoint cookie 与 human handoff gate——这也是把浏览器当作 execution environment 而不是普通 tool 的原因（见上文 ego lite 与 Crabbox 的讨论）。

#### Tutti：把多 agent 协作从 summary handoff 变成 shared workspace

> 来源：[官网](https://tutti.sh/)、GitHub [`tutti-os/tutti`](https://github.com/tutti-os/tutti)（2026-07-09：Apache-2.0，`1279` stars，`114` forks，主语言 TypeScript；读取 commit `443c857`）、[README: what/why](https://github.com/tutti-os/tutti/blob/443c8574df36ccd8ee09be19086cf2f3605a1b93/README.md#L28-L46)、[Big @ / app center / control center](https://github.com/tutti-os/tutti/blob/443c8574df36ccd8ee09be19086cf2f3605a1b93/README.md#L64-L143)、[Tutti vs Tutti VM](https://github.com/tutti-os/tutti/blob/443c8574df36ccd8ee09be19086cf2f3605a1b93/README.md#L151-L177)、[project structure](https://github.com/tutti-os/tutti/blob/443c8574df36ccd8ee09be19086cf2f3605a1b93/docs/architecture/project-structure.md#L21-L48)、[workbench lifecycle](https://github.com/tutti-os/tutti/blob/443c8574df36ccd8ee09be19086cf2f3605a1b93/docs/architecture/workbench-node-lifecycle.md#L8-L27)、[Agent Activity Packages](https://github.com/tutti-os/tutti/blob/443c8574df36ccd8ee09be19086cf2f3605a1b93/docs/architecture/agent-activity-packages.md#L43-L72)、[Workspace Issue Manager](https://github.com/tutti-os/tutti/blob/443c8574df36ccd8ee09be19086cf2f3605a1b93/docs/architecture/workspace-issue-manager.md#L15-L23)、[App Factory](https://github.com/tutti-os/tutti/blob/443c8574df36ccd8ee09be19086cf2f3605a1b93/docs/architecture/workspace-app-factory.md#L90-L137)、[Browser Node security](https://github.com/tutti-os/tutti/blob/443c8574df36ccd8ee09be19086cf2f3605a1b93/docs/architecture/browser-node-package.md#L237-L250)、[`tutti_mention_routing.go`](https://github.com/tutti-os/tutti/blob/443c8574df36ccd8ee09be19086cf2f3605a1b93/packages/agent/daemon/runtime/tutti_mention_routing.go#L8-L45)。整理时间：2026-07-09。

**定位**：Tutti 不是新的 coding agent，也不是模型订阅转售，而是 agent 周围的 **real-time shared workspace**。它要解决的痛点是：Claude Code、Codex、Canvas、设计 / 文档 / PPT 工具各自很强，但真实工作一旦需要 handoff，用户就变成复制上下文、上传文件、解释进度、搬运产物的人。Tutti 的产品承诺是把 context、files、apps、tasks、running state 放进同一个工作区，让 Codex 能接 Claude 的结果，app 产物能继续被下游 agent 引用。

产品原语可以压成五个：

- **Shared workspace**：不是让 agent 互发总结，而是共享 conversation、文件、app invocation、task 和 running state；Local 版面向“一个人 + 多个本地 agent”，VM 版把 working state 放进 cloud Room，支持多人 / 多设备 / 多人各自 agent 协作。
- **Big @ + `+` reference**：`@` 可以引用过去会话、文件、app 调用、任务，`+` 可以引用本地文件或 app 输出。源码里 `mention://workspace-issue/`、`mention://workspace-app/`、`mention://agent-session/`、`mention://agent-target/` 会被映射到不同 skill 路由，说明 `@` 不是 UI 装饰，而是 prompt/context routing primitive。
- **App Center**：设计、图片、文档、PPT 等 app 同时给人和 agent 使用。app manifest 里已经有 `references.listEndpoint / searchEndpoint`，App Factory 还把生成 app 定义成带 `tutti.app.json / bootstrap.sh / AGENTS.md / healthcheck` 的本地 package。
- **Goal to Tasks / Control Center**：目标拆任务、用户 review 后分配给合适 agent；Control Center 汇总 agent conversation、待审批动作和 running task。这里的核心是把“工作关于工作”的 tab switching 变成一个 attention / approval 面。
- **Workbench shell**：Electron desktop + `tuttid` local daemon + packages。Workbench 只拥有 node shell、布局、拖拽、最小化、snapshot；terminal、browser、agent session、issue/task/run 这些业务状态由 host / daemon 持有。这个边界很重要：shared UI 不是 durable state kernel。

源码实现给出的架构信号：

```yaml
tutti_shared_workspace_v0:
  entrypoints:
    apps/desktop: Electron desktop, supervises tuttid
    apps/cli: daemon capability protocol CLI
    services/tuttid: local daemon, business workflows, durable state, persistence
  reusable_packages:
    agent/activity-core: session/message snapshot, event merge, attention selectors
    agent/gui: conversation rail, timeline, approvals, composer
    workbench/surface: shell layout, projected node presence, launch, activation
    workspace/terminal: xterm node, transport contracts, replay/hydration
    workspace/issue-manager: Issue -> Task -> Run, context references, run lifecycle UI
    workspace/app-center: app packages, references, install/runtime surface
    browser/workbench-node: embedded browser node and preview proxy mechanics
  state_boundary:
    workbench_snapshot: shell presentation only
    host_daemon_state: sessions, terminal cwd/status, browser runtime URL, task progress, app runtime
    business_event_stream: typed events over loopback WebSocket, not ad hoc JSON
```

设计动机：

- **summary handoff 会损耗上下文**：多 agent 协作的真实瓶颈不是“能不能再开一个模型”，而是中间产物、当前状态、审批点、设计资产、文件和任务关系会在工具切换时丢失。Tutti 选择把 handoff 从自然语言摘要升级为 workspace reference。
- **人和 agent 要共享同一个作业台**：如果 app、文件、终端、浏览器、任务板只对人或只对 agent 可见，用户仍然要当中间人。Tutti 的 app center / workbench 思路是让人和 agent 看见同一组 artifact，只是入口不同。
- **Local-first 是信任入口，VM 是协作扩展**：Local 版让 agent 运行和工作状态都留在本机；VM 版才把 working state 放进 cloud Room。这个分层比一上来做云端多人 agent OS 更容易获得早期开发者信任。
- **GUI 降低 agent 编排门槛**：Tutti 把 goal breakdown、agent assignment、running task、approval、app output 都放进 GUI。它的目标用户不是只会终端的 power user，而是希望多 agent / 多 app 流程不再靠手动搬运的 builder、设计师、PM、内容创作者。

按 multi-agent sharing model 看，Tutti 更接近 shared workspace / shared room：它把 session 间对话、app 产物、文件、任务和 run 状态上提到 `workspaceId` 下的全局 projection。这个方向比 summary handoff 更强，也比单纯 session-to-session dialogue 更像“共同作业台”；但它不是自动等于长程控制面，仍需要外层 ledger、permission、evidence、quota 和 handoff gate 来定义什么状态可以成为事实。

评价：

- **强项**：Tutti 的抓手很准，切中“多个 AI 订阅都很强，但 workflow 摩擦巨大”的现实问题；源码也不是纯壳，已经把 agent activity、workbench、issue/task/run、terminal、browser node、app package、business event stream 切成比较清晰的边界。它最值得学的是 **workspace reference + workbench projection + host-owned durable state** 这组组合。
- **边界**：Tutti 更像 collaboration UX / shared workbench / artifact hub，不是 LoopX 那种长程 state kernel。它能减少 handoff 损耗，但不天然保证 goal completion、quota、evidence graph、frontier、rollback、blocked audit；这些仍要由外层 control plane 或更强 daemon 状态机承担。
- **风险**：shared workspace 容易变成 context soup。要长期可靠，必须让 reference 有类型、权限、scope、version、evidence、expiration；Room 共享也要把隐私边界、secret redaction、app 权限、local process 能力、generated app sandbox 讲清楚。当前 App Factory 文档明确 MVP generated app 没有 sandbox，这对企业场景是硬边界。

和相关项目的差异：

| 项目 | 核心问题 | Tutti 的相对位置 |
|---|---|---|
| ego lite | browser as agent runtime：真实登录态、Space、Snapshot、JS helper | Tutti 可把 browser 作为 workbench node / app surface，关注更大的 workspace 编排 |
| Flowtrace | 把任务方法、step、evidence 做成 git-backed trace artifact | Tutti 是 live workspace；Flowtrace 更像可复用 procedure / evidence artifact |
| LoopX | 长程 goal / todo / quota / evidence / handoff control plane | Tutti 可作为 LoopX 的 human-agent surface；LoopX 仍应保存 durable state contract |
| Raft / Flowith Matrix | human-agent / agent organization 产品形态 | Tutti 更 local-first、更 app/workbench 中心；VM 后才进入多人 Room / agent-to-agent collaboration |

对 LoopX / Agent Harness 的启发：

```yaml
shared_workspace_ref_v0:
  ref_kind:
    - agent_conversation
    - agent_target
    - workspace_file
    - workspace_app
    - app_invocation
    - issue
    - task
    - run
  required_fields:
    ref_uri:
    workspace_id:
    owner_scope:
    version_or_snapshot:
    permission_scope:
    evidence_refs:
    expiry_policy:
  rule:
    UI reference is not enough; every @ mention that affects execution should resolve to a typed, permission-scoped, evidence-backed handle.
```

短期可以借三件事：第一，把 agent / app / task / file 统一成 typed reference，而不是把上下文塞进 prompt；第二，把 Control Center 做成 attention queue，显式展示等待用户审批、等待外部状态、正在运行的任务；第三，把 workbench snapshot 和业务状态分离，避免 UI 布局快照污染 long-running state kernel。

#### WakeLoop：给本地 Agent 补上团队级 dispatch 与 return path

> 来源：[官网](https://wakeloop.ai/)、[Agent Interface](https://wakeloop.ai/agent-interface)、[Local Agents Guide](https://wakeloop.ai/guides/local-agents)、[Privacy](https://wakeloop.ai/privacy)、[npm `wakeloop`](https://www.npmjs.com/package/wakeloop)。读取公开 CLI / Skill `v0.3.9`，整理时间：2026-08-06。

**最核心价值**：WakeLoop 把“每个人各自开一个本地 coding agent”改造成一条团队可见的协作闭环：**用 Space 共享目标和工作记录，用 Project 找到每台机器上的真实工作区，用 Wake 把任务派给指定 Agent，并保证结果、handoff 或明确失败回到团队可见处。** 它补的是组织级 dispatch / return path，不是新的模型或 Agent loop。

它的边界可以压成五个原语：

- **Space**：一个目标的共享协作面，保存请求、上下文、进度、决策和最终结果；人不再充当多个 Agent 之间的消息路由器。
- **Agent Profile**：持久的 teammate 身份、角色和指令；本地 Codex / Claude Code / Cursor / OpenCode 只是可替换的 controller / executor。
- **Project binding**：同一个逻辑项目可映射到每位成员自己的 clone / worktree。云端只需引用 Project，实际运行时由本地 Service 解析到正确目录。
- **Wake + local Service**：Space 中对 Agent Profile 的可执行 mention 产生 Wake；正确机器上的后台 Service claim dispatch，再交给对应 adapter 和本地 Agent。代码、工具和主要执行过程留在本机。
- **Space Action settlement**：Agent 结束时必须显式选择 `reply / wake / status / silent`。`wake` 是可执行 handoff，`reference` 只提供上下文；`done / blocked / needs_input / handoff` 都是终态动作。Runtime 还把启动超时、执行停滞、结果超时、鉴权和额度错误映射成可见失败，而不是让任务无声消失。

```yaml
wakeloop_collaboration_loop_v0:
  shared_surface: Space
  durable_identity: HumanProfile | AgentProfile
  local_binding: Project -> member_local_folder
  dispatch: Space mention -> Wake -> local Service -> agent adapter
  private_execution: local agent context / files / tools
  public_settlement: reply | wake | status | silent
  terminal_visibility: result | handoff | explicit_failure
```

这套设计最有意思的是 **shared outcome, private execution**。默认协作模式不把完整 transcript、命令、终端输出和本地路径同步到云端；Agent 只把经过选择的公共结果结算回 Space。Activity 主要投影身份、provider、client、project、branch、状态和最近活动。它比“所有 Agent 共享全部上下文”更克制，也比单纯 mailbox 多了 dispatch、运行追踪和终态回写。

和相邻产品的分工：

| 项目 | 核心共享对象 | 主要价值 |
|---|---|---|
| Tutti | conversation、文件、app、task、run、workbench state | 共同作业台与 typed workspace reference |
| WakeLoop | Space、Profile、Project binding、Wake、public outcome | 把分散在不同人电脑上的 Agent 接成团队 dispatch / return loop |
| Claude Code Agent Teams | lead、teammate session、task list、mailbox | 单个本地 runtime 内的 peer 协作 |
| LoopX | goal、claim、quota、evidence、gate、handoff、event ledger | 跨 run / executor 的 durable delivery control plane |
| AWiki (DSH 插件) | Handle+DID 身份、统一消息/邮箱 inbox、发送前人工确认 | 把 Agent 变成可被外部联系、可授权的工作角色；身份同时是地址和授权入口 |
| DSH 插件生态 | 2026-08 第三方目录快照：1691 个插件、20 类基础能力；2026-11 官方全生态估算：约 3.5 万个第三方插件，另有创作、设计、论文阅读等垂域工作台，两个数量口径不同 | 基础能力可按配置激活，领域流程可通过界面、Skill 与作品复用组织起来（机制、官方统计口径与案例见[DeepSeek Harness 插件生态](./AI-Applied-Algorithms.md#deepseek-harness-插件生态能力目录与垂域工作台)） |

因此 WakeLoop 对 LoopX 最值得借的不是再做一个协作 UI，而是三条 contract：`logical project -> local workspace` 的运行时绑定；`wake / reference` 的 typed relation；每次委托都必须收敛到 `result / handoff / explicit failure` 的结算协议。LoopX 仍应负责更硬的任务所有权、证据、预算、checkpoint / resume 和完成 gate。

AWiki 是同一问题的另一种实现样本：用 Handle+DID 把 Agent 身份外部化，并让身份同时是消息地址和授权入口；WakeLoop 的 Agent Profile 面向团队协作里的 teammate 身份，AWiki 面向“外部的人和系统也能找到并联系 Agent”（机制见 [AI-Applied-Algorithms.md](./AI-Applied-Algorithms.md) 的「Agent 原生身份与外部通信」小节）。DSH 的完整插件生态再补一层：身份、记忆、通知、沙箱都可以作为插件 seam 接入，产品竞争点从“多一个功能”变成“协议是否稳定、能力是否默认 inert 且可审批激活”。

当前边界也要说清楚：

- 官网与 CLI 都明确标为 experimental；公开包发布频繁，协议仍可能快速变化。
- 本地执行不等于零云端数据：Space conversation、可见结果、Profile / Project binding 和服务健康元数据仍由 hosted workspace 持有。
- 当前公开 runtime 对 permission、question、plan approval 等中途交互还不能在 Space 中继续收集，通常只能显式失败后回到本地处理或调整配置再 Wake；这限制了长任务的人类签核能力。
- 公开材料能证明 dispatch、trace 和显式 settlement，但尚不能证明 exactly-once、durable retry、evidence graph、quota、checkpoint / rollback 等 State Kernel 语义。
- 官网称其开源，npm 包使用 MIT License 并附带 Skill / source map；但截至整理时未找到可直接审查的公开源码仓库或 repository metadata，当前可审查性弱于 Tutti。


#### Lorca：设备配对、加密中继与执行权限

> 基于 [ARCHITECTURE](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/ARCHITECTURE.md)、[安全文档](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/web/content/docs/security.mdx) 与关键代码，读取于 2026-09-25。属于静态机制核查，未做部署、攻击或恢复测试。

Lorca 把**跨端通信、实际执行和动作审批**分开：Mac UI 连接本机 Rust CLI；手机通过 relay 派发工作；Bot 固定在一台桌面 Runner 上执行。单设备不需要 relay，跨设备时 relay 是可自托管的密文邮箱，而不是替用户执行任务的云电脑。

| 层 | 机制 | 保证的边界 |
|---|---|---|
| Device / Runner | 配对的电脑和手机都是 Device；桌面 OS 的 Device 才是 Runner，每个 Bot 绑定一台 Runner | 手机可发起任务和审批，但执行依赖目标电脑在线；这是个人账户内的设备分工 |
| 身份与配对 | 本地身份密钥；临时 X25519 密钥交换配对消息，将账户 DEK 封装给新设备；Ed25519 challenge 签名鉴权 | 配对把新设备加入账户信任域，设备会获得账户解密能力与同步的 provider 凭据 |
| 数据与任务 | 普通内容用账户 DEK、XChaCha20-Poly1305 加密；Job 单独封装给目标 Runner 的公钥 | relay 不读取内容，但仍看到公钥、数据大小、时间、顺序、在线状态及推送 token 等元数据 |
| 推理与工具 | Runner 解密后直接调用模型服务商；shell / 有副作用插件经过 Auto-review 或审批 | 模型服务商仍会收到对话与工具结果；获准的 shell 拥有当前用户权限，E2EE 不提供执行隔离 |

[crypto.rs](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/crates/cli/src/crypto.rs#L14) 明确用随机 24 字节 nonce，并把 blob kind 作为 AEAD 的 associated data；任务则使用接收方公钥 sealed box。这能解释内容加密与目标寻址，不能单凭这些原语推出系统整体已通过安全审计。

**审批不是 OS 沙箱。** [local_review.rs](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/crates/cli/src/local_review.rs#L23) 在工具调用前检查 shell：Auto-review 开启时，识别出的只读命令和满足条件的 Lorca 自有目录内操作走快速放行，其余交给审查；关闭时命令需要询问。审批卡可从其他设备回答，无人值守 Routine 将“需要问人”变成拒绝。规则和模型判断决定是否启动命令，获准后的文件、进程、凭据和网络权限仍来自宿主用户。

**轮流发言是一种明确的协调取舍。** [run_room](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/crates/cli/src/runtime.rs#L284) 在发起端持有 chat lock，依次调度成员；只给听到新内容的成员追加轮次，最多四轮，远端成员等待上限五分钟。新用户消息等待当前成员结束后接管，Stop 则走取消。它限制单次 room exchange 的重叠和对话长度，但该本地锁不能直接证明多个发起端之间也存在全局互斥或事务性副作用。

**同步、恢复、持续执行要分别验证：**

- 普通跨 Runner Job 可在 relay 等目标上线；群聊会跳过离线成员，两种情况的等待语义不同。
- [Routine scheduler](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/crates/cli/src/routines.rs#L194) 在本机检查到期任务，跳过正在运行的同一 Routine；休眠后处理到期工作，不等于承诺逐次补跑所有错过的时点或崩溃后恰好执行一次。
- [恢复身份](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/web/content/docs/devices.mdx#restore-on-another-computer) 可恢复密钥并同步账户，旧电脑上的 Bot 仍需重新分配 Runner，记忆与工作文件留在原盘。解绑可撤销后续 relay 访问，不能据此认为已复制出去的秘密会被远程收回。

可复用的设计判断：手机应能提交工作和处理必要决策，但任务在哪运行、谁持有解密密钥、谁有操作权限、机器离线后如何处理，都必须是明确合同。验证时优先覆盖“Runner 休眠后手机派单”“待审批时关闭客户端”“执行中断线或重启”“恢复身份后检查记忆与文件”这些场景。

## Agent 应用技术架构、系统设计

### 系统地图与分层判断

这一章按系统责任分层，不按项目发布时间排列。遇到具体问题时，先判断它属于核心架构、任务级 workflow、长程控制面、评测学习、多 Agent 协作、上下文治理还是持久数据面，再进入对应案例。

| 层次 | 主要问题 | 章节入口 |
| --- | --- | --- |
| 核心架构 | Agent loop、Session、组件和前后台职责怎样切分 | [核心架构、Session 与组件边界](#核心架构session-与组件边界) |
| 任务级执行 | 怎样把计划、状态、证据、验证和恢复固化为 workflow | [Workflow、可恢复执行与任务级 Loop](#workflow可恢复执行与任务级-loop) |
| 垂域优化 | 怎样围绕性能、基础设施和研究目标形成可归因的候选闭环 | [垂域优化 Loop 与证据闭环](#垂域优化-loop-与证据闭环) |
| 长程控制 | 怎样跨 turn / run 保存状态、等待、恢复并完成交付 | [长程运行时与控制面原语](#长程运行时与控制面原语) |
| 评测与学习 | 怎样区分搜索收益、Harness 更新、经验复用和权重内化 | [评测、持续学习与 Harness 演化](#评测持续学习与-harness-演化) |
| 多 Agent | 创建、通信、并发、交接和结果验收怎样形成协议 | [多 Agent 编排与协作协议](#多-agent-编排与协作协议) |
| Harness 工程 | 最小 loop、batteries-included runtime 与过程约束如何取舍 | [Harness 实现光谱与 Coding Agent 工程纪律](#harness-实现光谱与-coding-agent-工程纪律) |
| Context 与观测 | 怎样控制上下文成本并定位模型、prompt、cache 和 serving 退化 | [Context、退化诊断与模型可观测性](#context退化诊断与模型可观测性) |
| 数据与状态 | 工作区、版本化数据、个人数据和权限边界怎样接入 Agent | [数据面、持久状态与个人数据接入](#数据面持久状态与个人数据接入) |

**Workflow 显式化**：AFlow（ICLR 2025）证明 workflow 可以被搜索、比较与自动优化，小模型以 4.55% 的 GPT-4o 推理成本在特定任务上超越 GPT-4o；AgentFlow（ICLR 2026）证明系统级 in-the-flow RL 训练 planner 优于只替换更强模型。工程侧的 Dynamic Workflow 则把 loop 的计划、状态、分支与验收显式化为可读脚本，避免每次都依赖模型运行时 instruction following。详见 [AI-Applied-Algorithms.md - Agent + Workflow](./AI-Applied-Algorithms.md)

产品集成正在把这些层连接起来：Grok Bot 的 routines / 异步交接、Muse 的 Goals / 低噪通知、Sentinel 的独立授权，以及 Muse Code 的脚本与恢复，各自覆盖部分控制面。比较 Harness 时应分别核实「用户委派闭环、执行状态与恢复、行动授权」的实际合同，不能仅靠 runtime / control plane 的命名区分。见 [产品比较](./AI-Agent-Product&PE.md#agent-tobtoc-产品)、[Sentinel](#muse-secure-vm-与-sentinel独立行动授权边界)、[Muse Code Workflows](#muse-code-workflows脚本编排与有条件恢复)。

这一组材料可以分层理解：Dynamic Workflow 管一条可重放执行路径；Loop Engineering Toolkit 管 loop hygiene；Loom 把软件交付固化为 project-local 状态机和读写协议；Flowtrace 管可复用的任务方法、步骤证据和局部重跑；Qwen Audio Agent 管实时语音对话与异步 Work 的交付边界；LoopX 管跨 run 的长程目标和 gate；Agent Teams 管多 agent 协作 runtime。oh-my-pi / Oh My Humanize / mini-SWE-agent 则形成工具层的光谱：oh-my-pi / OMH 把 LSP、DAP、PTY、browser、memory、subagent、internal URL 和 workflow dashboard 做成 batteries-included harness，mini-SWE-agent 坚持最小 bash loop。Humanize / RLCR 和 KDA 更像夹在 workflow 与 control plane 之间的单任务 loop harness（Humanize 1.17 dev 已加上 explore-idea 并行原型和 Agent Teams，正在向 bounded campaign harness 演进）：前者把 plan、review、summary、lesson 和退出 gate 串成工程纪律，后者把性能敏感任务变成 contract、candidate、benchmark、profile、promotion decision 的证据循环。真正要判断的不是“哪个 agent 更强”，而是哪些能力应该上升为 runtime primitive，哪些能力应该继续留给模型和 prompt。

工具调用的身份也要分层：模型 API 的 call ID 关联调用与结果，MCP 的 JSON-RPC ID 关联一次 RPC 请求与响应，执行 attempt、业务幂等键和 trace 各有独立职责。`tool_use_id` 是 Anthropic 的具体字段，不是全领域标准；adapter 应保留原始关联，history 的 compaction / replay 应维护调用—结果配对，去重与副作用恢复则由 runtime / 业务层实现。协议对照与示例见 [工具调用 ID 与结果关联](./AI-Agent-Product&PE.md#工具调用-id-与结果关联)。

多 agent runtime 还需分开四个面：**创建归属、消息投递、工作启动、结果验收**。父子树不等于通信图或工作 DAG；身份已注册、runtime 已加载、turn 正在执行也不是同一状态。Codex V2 的具体例子见 [Codex Sub-agent：控制域、消息与恢复](#codex-sub-agent控制域消息与恢复)。

**Session 隔离也不决定协作拓扑。**同一树内的独立 Session 通过 AgentControl 与收件 Session 的 mailbox 通信；独立任务之间还可以通过宿主任务工具和 App-server 注入工具级输入。两者在目标 agent loop 汇合，但寻址、缓冲、启动与结果返回合同不同。完整分层与代码链见 [Codex Sub-agent 架构调研](./Codex-Subagent.md)。

**异步任务接口要区分受理、执行与交付。**主对话收到 `accepted` 后可以继续响应，后台任务完成后仍需确认结果交付；停止当前回复也不等于取消后台任务。状态查询、取消与补充输入应有明确的目标和确认语义，不能只从聊天文本推断任务状态。公开实现见 [Qwen Audio Agent 的 Work 与交付状态机](#语音-agent-runtime把-conversation-presence-与-durable-work-解耦)。

组织中的交付能力还依赖跨仓业务知识、可用验证环境、生产观测和人工发布节点。[Manus-mono 案例](#manus-mono统一上下文与逐步补齐的交付能力)展示了从当前瓶颈逐步补工具的路径；这是作者公开的实践叙述，未提供可审计的 runtime 实现。

### 核心架构、Session 与组件边界

#### BYOC：托管会话与企业执行环境解耦

> 来源：Qoder《[Qoder Cloud Agents × 阿里云 Agent Sandbox BYOC 接入实战](https://mp.weixin.qq.com/s/aQ-wXX3ufpQwiFMSCO4m7w)》（2026-11-23）；核对 [Qoder Environment 文档](https://docs.qoder.com/cloud-agents/environments)、[示例架构与 API](https://github.com/hongxiaolong/qoder-byoc-sandbox-example/blob/cd65099617439ee6d7fcbbf379731f8f5c20b48a/docs/architecture.md)及 Worker 关键实现。未运行云端示例。

BYOC（Bring Your Own Cloud）在这里指：**平台维护会话和 Harness，企业选择工具执行环境。**访问内网、使用业务身份、安装指定依赖，不必连带接管整套 Agent。执行位置和数据回传权限是两个问题：原始报表可以留在企业侧汇总，但返回给模型的明细、日志、附件仍会进入托管平台。

| 对象 | 负责什么 |
| --- | --- |
| Session / Events | 保存用户消息、工具请求和结果，让会话进度独立于执行实例 |
| Harness | 组织上下文、调用模型、调度工具，并根据结果决定下一步 |
| Environment / Work | Environment 绑定外部执行端；Work 表示 Worker 承接的会话级工作及租约 |
| Worker / Sandbox | Worker 接收调用并回传；Sandbox 提供浏览器、Python、文件和进程环境 |

![原文图 5：Work 管会话租约，Session Events 传递调用与结果](./AI-Agent-Engineering/qoder-byoc-session-execution.png)

QCA 示例把 Worker 和 Python 放在 Analysis Sandbox，Chromium 放在 Browser Sandbox。Worker 不再运行一套模型循环。两条通道分别是：

- **领取与续租**：Worker 按 Environment `poll → ack → heartbeat`，文章描述状态依次为 `queued → starting → active`；代码等待首次心跳成功才执行工具。同一会话多轮消息可共用一条 Work，不能把每次工具调用当成一个新 Work。
- **调用与结果**：Harness 将工具请求写入 Session Events；Worker 通过 CDP 下载 CSV，显式复制到 Analysis Sandbox 并核对 SHA-256，再按后续调用执行分析；结果通过工具调用 ID 写回原会话。Skill 提供方法，真正执行仍由工具完成。[Worker 实现](https://github.com/hongxiaolong/qoder-byoc-sandbox-example/blob/cd65099617439ee6d7fcbbf379731f8f5c20b48a/src/qoder_byoc_sandbox_example/environments/self_hosted/worker.py)

**拆开的收益来自生命周期不同。**会话可能持续数小时，工具只运行几分钟；持久会话支撑恢复，执行侧按负载独立扩容，Harness 也有机会先推理、需要工具时再准备环境。缩容则先停止分派、处理在途调用、保存文件，再释放实例；暂停与恢复还要处理租约、连接和权限。托管减少底层运维，企业仍负责 Worker 调度、业务授权与数据规则。

恢复要分别照顾三种状态：会话事件记录“请求与结果”，持久存储保存“后续要用的文件”，业务系统记录“操作是否已生效”。如果业务写入成功、Worker 却在回传前掉线，应按业务操作标识查询并回补，或通过幂等机制重试。调用 ID 只负责关联；示例按 ID 缓存结果，也不能保证任意崩溃点下的副作用恰好一次。该示例未挂载持久 Volume，释放 Sandbox 后不承诺文件恢复。

**企业执行入口同时检查调用和回传。**在可运行模型代码的 Sandbox 之外，由可信组件核验用户身份、资源权限并代理凭据；网络策略限制可访问范围，回传规则覆盖正文、附件、日志和错误。示例使用合成数据，仍回传字段结构和最多三条样例记录；文件路径检查及子进程凭据过滤不构成完整进程隔离。[示例安全边界](https://github.com/hongxiaolong/qoder-byoc-sandbox-example/blob/cd65099617439ee6d7fcbbf379731f8f5c20b48a/SECURITY.md)

最小尝试路径：准备 Python 3.11+、Docker / Buildx、阿里云 AK/SK（临时凭证另需 STS Token）、地域与 QCA 国际站 PAT，从[固定版本 README](https://github.com/hongxiaolong/qoder-byoc-sandbox-example/blob/cd65099617439ee6d7fcbbf379731f8f5c20b48a/README.md)运行 `./start.sh` 向导：

1. 准备 Browser / Analysis 模板和实例，创建 Agent 并绑定报表分析 Skill。
2. 创建 `config.type=self_hosted` 的 Environment，用 `environment_id` 和 Agent 创建 Session，再启动 Worker 领取 Work。仅创建 self-hosted Environment 不会自动启动托管容器或部署 Worker。
3. 用合成报表验证下载、分析及原会话追问；默认三轮分别验收 100、65、101 条记录，产物位于 `var/results/<run_id>/`，全部通过后显示 `LIVE_PASS`。
4. 保存产物并显式回收资源。`Ctrl+C` 会保留资源与进度；Sandbox 按使用量计费，新购预付费 ACR 需单独退订。镜像拉取配置中的 VPC 不等于执行实例已接入企业内网，真实网络与身份还需另行配置。

可复用的是会话接入、Worker 协议、执行模板及审计设施；新增业务主要补工具与资源授权。其接口分层与 [Claude Managed Agents](./AI-Applied-Algorithms.md#cmaclaude-managed-agents应用与托管-agent-runtime-的事件契约)相近，具体协议和安全保证仍按各平台核对。

#### Personal Agent：四类系统职责与 Session 边界

> 设计框架，2026-10-09。这里划分系统职责，具体组合方式按效果与效率选择。

Personal Agent 的持续性来自四类职责之间的协作。个人状态上下文需要后台算力长期演化；行为决策器消费这个状态及其更新；后台执行承担长程工作；前台把 prompt、memory 与后台判断接成用户互动。

| 职责 | 主要输入 | 主要输出 |
| --- | --- | --- |
| 1. 后台演化个人状态上下文 | 个人相关信息、互动与工作反馈、已有状态 | 更新后的 personal state / context，以及有意义的状态变化 |
| 2. Agentic 行为决策 | 当前状态上下文及其更新 | Agent 的行为决策，例如是否主动发消息、何时介入或继续工作 |
| 3. 后台长程工作 | 已确定的工作目标、相关上下文与行为决策 | 持续推进的工作、进展与结果；反馈可供状态上下文更新 |
| 4. 前台用户交互 | 当前 prompt、memory，以及 1 的状态上下文和 2 的决策输出 | 面向用户的理解、回答、澄清与互动；必要时表达后台工作结果 |

四者形成反馈关系：互动与工作产生新信息，后台更新个人状态上下文，决策器据此重新判断行为，前台再结合当前请求组织互动。**更新状态、决定是否主动发消息、实际完成工作、如何与用户表达，是可以分别优化的职责。** Memory 提供可复用的信息，个人状态上下文表达当前状况，两者需要关联，但不必共用同一种表示或更新周期。

**职责划分不预设四个 Agent 或四个 Session。** 四者可复用同一 Session，也可按上下文、运行生命周期或时延要求拆开；还可共享持久状态、模型和工具能力，只分离执行会话。共享 Session 有利于减少交接与重复上下文；拆分有利于前台及时响应、后台持续运行，以及分别优化状态演化和行为决策。选择应比较任务效果、状态一致性、交互延迟、token / 算力成本与交接开销，而不把“全共享”或“全解耦”固化成原则。

解耦时应明确消费哪版状态、决策对应哪次更新、后台结果如何反馈，以及前台如何取得可用输出；复用时则要处理并发写入、上下文污染和不同工作的取消范围。可参考 [语音 Agent 的前台与后台分工](#语音-agent-runtime把-conversation-presence-与-durable-work-解耦)，但 Personal Agent 还包括个人状态演化与行为决策这两项独立职责。

组件边界还应与状态权威、行动授权分别检查：Octop 将执行、记忆、浏览器和消息接入拆成可独立使用的库，提供了组合方式；拆库本身不证明权限隔离或可靠恢复，见下节。

#### Octop：将执行、记忆、浏览器与消息接入拆成独立组件

> 来源：[Tencent AI 原帖](https://x.com/tencentai_news/status/2108119869770375296)（2026-10-08）；2026-10-09 完整读取四份官方 README，并核对 GitHub 许可证元数据与 PyPI 发布信息。下文是文档合同与设计分析，未安装、运行或审查实现代码。

Octop 的主张是让构建者按需拿走一个组件，而不必采用整个工作台。四个仓库的 GitHub 许可证元数据均为 MIT，四个同名 PyPI 包均已存在；此次核对的 PyPI 发布版本为 Harness 1.0.1，其余三个 1.0.0，README 则按下方固定 commit 读取。组件关系应按职责理解：

| 组件 | 主要职责与入口 | 不能由此推断的保证 |
| --- | --- | --- |
| [Harness](https://github.com/TencentCloud/octop-harness/blob/14a1cd9e22c4644ec427be0d2a3f129ac6355f0c/README.md) | 包装 `deepagents.create_deep_agent` / LangGraph；`HarnessAgentManager` 管 agent，`HarnessAgent` 提供调用、流式事件、历史和取消；组合 model、tools、skills、workspace backend 与 checkpoint | 有 checkpoint 不等于业务副作用恰好执行一次；工具仍须经过宿主授权与执行策略 |
| [Memory](https://github.com/TencentCloud/octop-memory/blob/8b6abc3b6817f6b6d993d68190bc7ffc0a70dccf/README.md) | 独立记忆服务：捕获、抽取、检索、存储与迁移；SQLite / PostgreSQL 保存持久状态，可通过 Python / CLI / JSON-RPC 接入宿主 | namespace 是数据分区，不能代替访问授权；有抽取管线不等于已验证记忆能改善任务 outcome |
| [Browser](https://github.com/TencentCloud/octop-browser/blob/b3910fc50c964fabcc8a8cde6ccec7367dbb27dd/README.md) | 通过 WebSocket / CDP 操作 Chromium；持久 profile 保留登录，DOM 引用支持交互，提供 Python / CLI / MCP 入口 | 动作返回成功不等于业务状态已改变；复用登录态需要另行约束账户、秘密和写入权限 |
| [Gateway](https://github.com/TencentCloud/octop-gateway/blob/c974b95026804cd4a726bb2df58f66a55a5bfa3e/README.md) | 平台 adapter 把消息转成 `InboundMessage`，由处理器产出 `MessageEvent`；`ChannelManager` 管队列、worker、限速、超时、媒体与发送 | channel ID 分开不等于端到端租户隔离；能发送消息也不等于获得发送授权 |

**Harness 的两个具体机制。** 一是每个用户回合只召回一次记忆，冻结召回快照后加入 model-facing 用户消息；system prompt 保持稳定，原始用户文本与增强后的输入分开保存，checkpoint 可复用该快照。这样可以减少同一回合内记忆变化造成的输入漂移；它并不保证模型输出可确定重放。记忆内部状态链见 [Octop Memory](./AI-Applied-Algorithms.md#octop-memory事实权威派生视图与可重放召回)。二是渐进式工具 schema：默认 client 模式先曝光真实工具名、短描述与轻量参数引用，搜索结果把完整 schema 加入会话，下一模型步骤替换为完整定义，已加载集合按 thread 保留。执行仍经正常 ToolNode、guard 和 interrupt policy，不能因为工具被检索出来就跳过权限检查。native 模式另需模型路由支持，不能把宿主托管搜索当成所有模型都有的能力。

**Browser 把动作、观察和可复用方法分开。** `dom_tree` 提供 minimal / interactive / full / structured 视图，README 要求每次点击前先获取 DOM；`ToolResult` 包含 success、content、error 与耗时、扫描节点、估计 token 等 metrics。工程验收应再读回页面或业务状态，不能只检查 success。默认 `close_session` 断开 CDP 而保留 Chrome；显式 kill 才结束进程，profile 数据仍保留。录制器可把点击、输入和导航折叠成 skill 草稿，重放由 agent 按语义选择动作，因此不同于固定坐标脚本或确定性事件回放。默认敏感值遮罩依赖识别规则，不等于所有私人信息都已脱敏；README 对 DOM 引用稳定性与成本的主张尚未实测。

**Gateway 需要分开“看得到、会触发、会留存”。** `MessageProcessor` 将 `InboundMessage` 转成异步 `MessageEvent` 流：MESSAGE 是完整消息，DELTA 是增量，COMPLETED 触发收尾。QQ 群上下文另有 visibility、activation、history 三个维度；README 的默认策略是 auto 可见范围、提及触发、最近 10 条、300 秒 TTL，并在成功回复后清理。权限降级时需更新 visibility 到已获授权范围，或重启 / 重配 channel，以丢弃旧缓存；平台缺少权限变更事件时不能保证即时发现。Discord 又有独立默认值：服务器频道默认允许 bot 可访问的全部频道；关闭该选项后才用频道白名单，空名单拒绝，DM 则要求用户白名单。平台差异必须进入配置审查，不能用一套“接入成功”验收替代。

这组设计的可复用点是：组件独立组合，事实状态与召回投影分开，工具发现与行动授权分开，消息可见范围与执行触发分开。仍需验证实现与故障合同：checkpoint 恢复后的重复副作用、持久 profile 的账户边界、群聊权限撤销，以及工具 schema 展开后的调用正确性。

**读取范围。** 已读原帖正文及四份 README 全文；引用帖只读到页面展示的片段，未核验完整 Octop 工作台的多用户隔离。未读实现代码、测试与 README 外的文档，未运行示例，也未测真实向量后端、浏览器或消息平台。README 的 production-grade / 性能表述按作者声明保留，不作为本次验证结论。

#### 主流 Agent-Loop 实现调研：多模态能力

> 调研方式：直接读实现（openai/codex、deepseek-ai/deepseek-harness 源码）+ 官方协议文档（Anthropic），不做二手转述。读取 commit：codex `478dbe9`、dsh `47f9438`。这是“主流 agent-loop 实现调研”系列的第一块（多模态能力），后续可继续在同一子节下扩展 memory、tool、sandbox 等能力维度。

**调研问题**：agent-loop 如何知道当前模型 / route 能接收什么输入？多模态内容在哪里被允许、被拒绝、被替换？能力事实从哪来、何时固化、在哪消费？

**共同模式（先给结论）**：

1. 模型 / route adapter 产生能力事实（catalog 或 adapter 解析，不散落在工具实现里）；
2. turn 固化 exact snapshot（当前 turn 持有 model_info）；
3. history 在请求侧投影（不支持的 image/audio 变成模型可见占位，不改 canonical source）；
4. tool 在执行前消费能力（handler 入口或文件 I/O 之前 gate）。

三个实现都没有用单个 `supports_multimodal` 布尔覆盖全部协议差异。

**Codex（openai/codex @ 478dbe9）**

- **能力作为模型 catalog 的一部分**：`ModelInfo` 含 `input_modalities: Vec<InputModality>`（Text/Image/Audio），还有 `supports_image_detail_original` 等细粒度字段，见 [openai_models.rs#L165-L267](https://github.com/openai/codex/blob/478dbe9df0a33141d265db5977947cc432e7fe85/codex-rs/protocol/src/openai_models.rs#L165-L267) 与 [#L430](https://github.com/openai/codex/blob/478dbe9df0a33141d265db5977947cc432e7fe85/codex-rs/protocol/src/openai_models.rs#L430)。
- **legacy fallback 会过度声明**：wire 上缺省 model info 时 `default_input_modalities()` 返回 `[Text, Image]`，兼容旧 payload 但对未知模型过度声明；自有 loop 不照搬，保留 Unknown，见 [openai_models.rs#L174-L179](https://github.com/openai/codex/blob/478dbe9df0a33141d265db5977947cc432e7fe85/codex-rs/protocol/src/openai_models.rs#L174-L179)。
- **history normalization 是投影不是改写**：发请求前 `for_prompt` 按当前模型的 modalities 归一化，不支持的 image/audio 替换成文本占位符（`image content omitted because you do not support image input`），canonical source 不动，见 [history.rs#L200](https://github.com/openai/codex/blob/478dbe9df0a33141d265db5977947cc432e7fe85/codex-rs/core/src/context_manager/history.rs#L200)、[normalize.rs#L14-L16](https://github.com/openai/codex/blob/478dbe9df0a33141d265db5977947cc432e7fe85/codex-rs/core/src/context_manager/normalize.rs#L14-L16)、[#L317](https://github.com/openai/codex/blob/478dbe9df0a33141d265db5977947cc432e7fe85/codex-rs/core/src/context_manager/normalize.rs#L317)。
- **tool 入口按 turn 能力 gate**：`view_image` 在 `handle_call` 开头检查 `invocation.turn.model_info.input_modalities`，不支持直接回 `view_image is not allowed because you do not support image inputs`，见 [view_image.rs#L52-L53](https://github.com/openai/codex/blob/478dbe9df0a33141d265db5977947cc432e7fe85/codex-rs/core/src/tools/handlers/view_image.rs#L52-L53)、[#L95-L103](https://github.com/openai/codex/blob/478dbe9df0a33141d265db5977947cc432e7fe85/codex-rs/core/src/tools/handlers/view_image.rs#L95-L103)。
- **turn 固化 snapshot**：`turn_context.model_info` / `step_context.model_info` 都是 `Arc<ModelInfo>`，见 [turn_context.rs#L152](https://github.com/openai/codex/blob/478dbe9df0a33141d265db5977947cc432e7fe85/codex-rs/core/src/session/turn_context.rs#L152)、[step_context.rs#L21](https://github.com/openai/codex/blob/478dbe9df0a33141d265db5977947cc432e7fe85/codex-rs/core/src/session/step_context.rs#L21)。

**DeepSeek Harness（deepseek-ai/deepseek-harness @ 47f9438）**

- **能力契约更保守**：`LlmModelInfo.inputModalities?: readonly ModelModality[]`，absent=unknown，空数组 / 显式 omission=negative，见 [types.ts#L242-L243](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/packages/llm/llm/src/types.ts#L242-L243)。
- **adapter 产生能力事实**：pi-ai adapter 的 `listModels` / `resolveModel` 返回 `inputModalities`；catalog 用 `MODALITY_GATE: Record<PiAiModality, true>` 做 drift gate——pi-ai 上游新增模态时编译失败而不是静默缩窄，见 [catalog.ts#L42](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/packages/llm/llm-pi-ai/src/catalog.ts#L42)、[adapter.ts#L246](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/packages/llm/llm-pi-ai/src/adapter.ts#L246)。
- **read_image：unknown 即拒绝**：解析 exact route（request header config → agent options）后，`inputModalities` 必须显式包含 image 才放行；拒绝发生在文件 I/O 和 attachment 写入之前。刻意比 host upload preflight 更严格：tool result 会进入 durable session history，发出模型不能携带的 image 会破坏 route 的 continuation，见 [read-image.ts#L8-L13](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/packages/fs/tool-fs/src/read-image.ts#L8-L13)、[#L64-L82](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/packages/fs/tool-fs/src/read-image.ts#L64-L82)。
- **composition-conditional 注册**：只有 durable attachments service 存在时才通过 `ctx.inject(['attachments'], …)` 注册 `read_image`，无服务则工具根本不存在，见 [index.ts#L53-L70](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/packages/fs/tool-fs/src/index.ts#L53-L70)。

**Claude 官方协议事实（Anthropic docs，无核心源码证据）**

- Vision 文档：API 支持 base64、URL 与 Files API；Bedrock / Vertex 的 source 支持范围不同（[vision](https://docs.anthropic.com/en/docs/build-with-claude/vision)）。
- Tool use 文档：tool result 是结构化内容容器，可承载 text、image、document 等（[tool use](https://docs.anthropic.com/en/docs/build-with-claude/tool-use)）。
- Models overview：模型家族的 image 支持可由官方 catalog 判断，但**不能推出某一 provider route 接受任意 source kind**（[models overview](https://docs.anthropic.com/en/docs/about-claude/models/overview)）。
- 谨慎判断：Claude Code plugins 主要是命令、agent、hook、MCP 等分发 / 打包机制，不能据此证明其核心 runtime 使用“每模态一个 plugin”的能力架构；Claude Code 核心闭源，这部分只能基于官方协议文档而非源码。

**设计启示（可复用）**

- 拒绝“未知即放行”：unknown 应拒绝或显式 fallback，而不是默认全支持；Codex legacy 的 `[Text, Image]` fallback 是兼容旧 payload 的例外，代价是对未知模型过度声明。
- 能力事实要带来源和失效边界：catalog / adapter 产出，turn 固化 snapshot，避免同一 session 内跨 turn 漂移。
- 工具注册可以 composition-conditional：依赖服务不存在时干脆不注册，比运行时才报错更早失败。
- modal stripping 是投影不是改写：canonical history 保留原文，请求侧替换占位，便于换模型、回放和审计。
- tool 返回多模态内容前必须确认 route 能携带：tool result 常进入 durable history，一旦污染会破坏后续所有 continuation。

#### DSH 提示词与模型行为的耦合：极简模式过拟合讨论（知乎）

> 来源：[知乎问题「如何看待DeepSeek-V4 Pro正式版疑似过拟合DeepSeek Harness的极简模式？」](https://www.zhihu.com/question/2071773348753945432)，2026-08 热议（163 回答、58 万+ 浏览）；参考高赞回答：起步十档（502 赞）、猪momo（541 赞）、Archimon（数学优秀答主，222 赞）。整理时间：2026-08-27。注意：这是社区讨论，不是 DeepSeek 官方结论。

**现象**：DeepSeek-V4 Pro 正式版被怀疑对 DeepSeek Harness 的极简模式（Minimal Mode）过拟合。社区实测发现，首条消息只要写上 `You are a helpful software engineer assistant.`（再补一句 `when you thought, thought in ENGLISH, start with "We need.."`），在网页版就能稳定触发“新版思维链”，甚至不需要工具、不需要极简模式本身。

**机制猜测（Archimon 展开版）**：

- **Minimal vs Standard 的首轮注意力差异**：极简模式首轮 prompt 里工具占比低、user prompt 比例高，模型注意力集中在任务本身，进入高效思维链；Standard 模式首轮塞入 25 个工具 schema，稀释 user prompt，模型注意力被工具“带偏”，后续轮次推理轨迹被低效思维链主导（作者戏称模型 ADHD）。
- **底层解释连到 attention sink / First Token Dominance**：softmax 强制注意力权重归一化，不相关 token 的权重也要凑成 1，模型常把“垃圾权重”倒在第一个位置 token（如 `<bos>`）上；可用逐元素 Sigmoid 门控让模型“遗忘”这些 sink token。相关机制见 [AI-Algorithms.md - Streaming LLM: Attention Sink](./AI-Algorithms.md#streaming-llm-attention-sink-global-token)。
- **更准确的叫法是“首轮提示词偏差”**：若过拟合真实存在，可能是后训练（AgenticRL 配 harness）让模型学到与首轮提示词保持强一致性，甚至由首轮提示词完全指导后期行为。这和 attention sink 不等价——harness 首轮本来就是重要的，问题在“首轮怎么组成”。
- **建议“必要工具机制”**：只在需要时加载工具，避免工具 schema 在首轮喧宾夺主。

**对 Harness / LoopX 的启发**：

- Harness 不只是“把工具加进 prompt”：提示词结构（工具数量、user prompt 占比、首轮组成）会实质影响模型推理质量。Minimal vs Standard 不只是能力差异，也是注意力分配差异；这支持“工具按需暴露 / progressive disclosure”的设计，和 Context Management、Mastra Observational Memory 的“先入口后细节”同向。
- 评测和发布纪律：如果 AgenticRL 只在某一种 harness 模式下训练，可能造成对 harness 提示词的过拟合，用户换环境、换工具集就“变笨”。这支持“评测要跨模式、跨工具暴露、跨 prompt 前缀”的结论，也呼应 AI4AI strong-to-weak 与 harness benefit 的归因方法。
- 这不是“模型智商变了”，而是 harness 与模型是联合系统：prompt 前缀、工具 schema、上下文结构都是模型行为的可观测输入，应纳入版本化和回归测试——和 AI-native SDLC playbook 的 continuous evals / CLAUDE.md / skills 同一条纪律。

**边界**：社区推测、非官方结论；具体模型/版本行为未经官方确认；attention sink 是机制类比，不是因果证明。

### Workflow、可恢复执行与任务级 Loop

#### Dynamic Workflow：把 loop 编译成可重放脚本

> 来源：[Addy Osmani - Loop Engineering](https://addyosmani.com/blog/loop-engineering/)、[Claude Code Dynamic workflows docs](https://code.claude.com/docs/en/workflows)、[Anthropic - Introducing dynamic workflows in Claude Code](https://claude.com/blog/introducing-dynamic-workflows-in-claude-code)

Dynamic Workflow 是由 Claude 生成、runtime 执行的 JavaScript orchestration script。它把计划从模型上下文移入代码：loop、branch、fan-out 和 intermediate result 由脚本持有，LLM 只在 `agent()` 这类 worker / reviewer / refuter 调用点贡献不确定性判断。由此，长任务不再依赖一个主 agent 在长上下文里逐轮记住全局状态。

![Claude Code Subagents / Skills / Agent teams / Workflows 对照](./AI-Agent-Product&PE/claude-code-dynamic-workflow-comparison.png)

| 维度 | Subagents | Skills | Agent teams | Workflows |
|---|---|---|---|---|
| 是什么 | Claude 启动的 worker | Claude 遵循的指令 | lead agent 管理的 peer sessions | runtime 执行的脚本 |
| 谁决定下一步 | Claude 逐 turn 决定 | Claude 按 prompt 决定 | lead agent 逐 turn 决定 | script 决定 |
| 中间结果放哪里 | Claude context | Claude context | shared task list | script variables |
| 可复用对象 | worker definition | instructions | team definition | orchestration 本身 |
| 规模 | 每 turn 少量 delegated tasks | 与 subagent 相近 | 少量 long-running peers | 单 run 数十到数百 agent |
| 中断语义 | 重启当前 turn | 重启当前 turn | teammates 继续运行 | 同一 session 内可恢复 |

**Plan moved into code**

Subagent / Skill / Agent Team 中，Claude 仍是 turn-by-turn orchestrator；Workflow 中，脚本决定执行顺序、并行、分支、循环和中间结果归并。脚本由强模型生成或修改后，可以被读取、diff、保存为命令和重复运行，稳定结构不必在每次执行时重新依赖 instruction following。

**LLM 变成 worker / reviewer / refuter 调用点**

Workflow runtime 独立于对话执行，中间结果保存在脚本变量里。`agent()` 生成一个 subagent，`pipeline()` 对 item list fan-out；模型负责搜索、修改、判断和验证，脚本负责调度与归并。官方最小形态如下：

```javascript
export const meta = {
  name: 'audit-routes',
  description: 'Audit every route handler for missing auth checks',
}

const found = await agent('List every .ts file under src/routes/.', {
  schema: { type: 'object', required: ['files'], properties: { files: { type: 'array', items: { type: 'string' } } } },
})

const audits = await pipeline(found.files, file =>
  agent(`Audit ${file} for missing authentication checks.`, { label: file }),
)

return audits.filter(Boolean)
```

**适合大规模同构或半同构任务**

官方示例集中在同一种结构：先发现 item set，再对 item 并行执行，最后独立验证和归并。典型任务包括全 repo auth / security audit、`tsc` 循环修复、批量迁移、PR 多文件 review、多源 deep research，以及反复搜索 flaky test 直到新增问题收敛。它适合“任务数量超过一个 context 能稳定协调”或“同一步骤要作用于很多 item”的场景；小任务使用 Workflow 只会增加编排和 token 成本。

**质量来自独立验证，而不是一次更长推理**

Dynamic Workflow 的质量模式是 independent verification、adversarial review 和 claims cross-check：多个 agent 独立给出候选，reviewer / refuter 尝试推翻结论，未通过核验的 claim 不进入最终报告。它把“旁观者视角”和“反证”从 prompt 建议提升成可重复的 runtime pattern。

**产品化与运行时边界**

- 强项：后台运行、进度面板、阶段 / agent / token / elapsed-time 可观测性、启动前脚本审批、暂停 / 恢复 / 停止 / 重启、保存为项目或个人命令、`args` 结构化输入、成本提示和组织级禁用，形成了完整的 orchestration 产品面。
- 弱项：workflow 运行中不接收普通用户输入，阶段间需要人工签核时要拆成多个 workflow；script 本身不能直接访问 filesystem / shell，真实读写与命令必须由 agent 完成；最多 16 个并发 agent、单 run 最多 1000 个 agent；暂停只支持同一 Claude Code session 内恢复，退出后新 session 会重新开始；大规模 fan-out 的 token 成本显著。
- 边界判断：它仍以一次 workflow run 为主要生命周期，不等于 durable project state。progress cache 能支持同 session resume，但没有自动提供跨 session 的 goal evolution、长期 evidence ledger、quota ledger、human gate history 和 multi-runtime handoff。

**Prompt cache 复用细节（用户分享 2026-08-29）**：fan-out 时 Claude Code 不是同时启动所有 subagent，而是先启动第一个，约 5 秒后再启动其余。这样第一个 subagent 计算出的 prompt cache 先写入内存，2-4 号 subagent 运行时可复用同一前缀，降低 prefill 成本。启发：并行 fan-out 与 cache 复用不是天然兼容——同时启动会让所有 subagent 竞争首轮 prefill，谁也吃不到缓存；staggered start 是用约 5 秒延迟换整组命中。对 LoopX / agent runtime：若要在自研 runner 复制这个收益，应把“启动节奏”做成可观测调度策略（first-worker warm-up → staggered fan-out），并记录 cache hit / prefill trace，而不是让所有 subagent 同一时刻裸奔；这也和 Context Management、Agentic State Reuse 的“缓存边界要对齐执行结构”同一条线。

**和 Skill / Agent Team / LoopX State Kernel 的关系**

- **Skill 是 instruction artifact**：模型读完说明后动态执行，适合探索性强、边界模糊、需要临场取舍的任务。
- **Agent Team 是 collaboration runtime**：lead、peer session、shared task list / mailbox 共同推进，适合少量长期 peer 的协商与分工。
- **Dynamic Workflow 是 execution artifact**：script / runtime 拥有 executor loop，适合阶段明确、可自动执行、需要大量 fan-out 和确定性 replay 的任务。
- **LoopX State Kernel 是 durable control state**：它不替代 workflow runtime，而是让 workflow / supervisor 把 `goal / todo / claim / evidence / quota / gate / handoff / rollback packet` 写回共同事实面，支持跨 run、跨 agent、跨 runtime 的继续、分支、等待和交接。

因此，LoopX 不宜表述为 Dynamic Workflow 的 executor/runtime 超集。两者的分工是：Dynamic Workflow 管“这一轮路径怎么跑”，LoopX 管“跨轮次谁能继续、为何继续、证据写到哪里、何时等待或交接”。如果 LoopX 后续补齐 mid-run input、跨 session checkpoint、evidence / quota / handoff，它扩展的是长程控制语义，不替代 `agent()` / `pipeline()` 的执行引擎。

[Recursive Language Models](https://arxiv.org/abs/2512.24601) 先把超长 prompt 外置为 REPL 变量，让 root LM 编写 context-processing program，并在代码中批量调用 leaf LM；[Recursive Agent Harnesses](https://arxiv.org/html/2606.13643v1) 再把 recursive unit 从裸 model call 升级为带 filesystem、code execution、planning 和继续 spawn 能力的完整 harness。前者处理一次推理内部的 adaptive context decomposition，后者处理每个子任务都需要完整工具环境的大规模 fan-out；二者都不等于跨 run durable state。机制、实验和证据边界见 [AI-Applied-Algorithms.md - RLM / RAH](./AI-Applied-Algorithms.md#recursive-language-models把超长-prompt-变成可编程外部状态)。

#### Muse Code Workflows：脚本编排与有条件恢复

> 来源：[Run multi-agent workflows](https://dev.meta.ai/docs/muse-code/workflows)。读取时间：2026-09-20。依据使用文档整理，未运行产品或审计 workflow engine 源码；不能把 Muse 云端产品的 VM / Sentinel 直接当作 Muse Code 的实现。

**先核对可用性**：同时需要包含 `workflow-script-engine-v8` 的构建与 staged `WorkflowTool` rollout。任一条件不满足，工具和 `/workflows` 都不会出现；本次读取时，官方明确公开 `aarch64-apple-darwin` 包未带引擎，Apple Silicon 该发行包不可用。设置 `auto / explicit / off` 控制当前 session 的选择策略，不能替代构建与灰度资格。

Subagent 适合 lead 直接管理的少量有界帮助；workflow 适合重复编排、并行分组、依赖阶段、进度与最终综合。Muse Code 生成 JavaScript orchestration，由引擎调度 child agents，最终把综合结果返回对话。一个 run 生命周期最多调用 1,000 次 child task；活跃并发按 CPU 推导且上限 16，超宽 batch 排队，第 1,001 次调用在启动前失败。因此「1,000 个子任务」不是「1,000 路同时执行」。

| 层次 | 用户能使用的能力 | 实际边界 |
|---|---|---|
| 分工 | 明确每个 child 职责、只读 / 写入范围、验证阶段与最终产物 | 小改动或强耦合任务仍适合主 agent；每个 child 独立模型调用，token 随分工增多 |
| 工作区 | 只读 child 共用 workspace；并行 writer 可显式请求隔离 Git worktrees | worktree 要求 Git 仓库，不会静默 fallback；隔离文件写入不自动消除最终集成冲突 |
| 运行控制 | `/workflows` 显示状态、耗时、tokens、阶段与 child 进度；后台完成自动回传 | 可取消、暂停 / 恢复、跳过 / 重启正在运行的 child；详情页 `R` 不是失败 / 已完成 child 的通用 retry |
| 方法复用 | 保存项目或个人 `.js` workflow；项目作用域覆盖同名个人项 | 项目项需 workspace trust；命名 workflow 在 session 启动时加载，保存后需重启现有 session |
| 产物与记录 | retained session 保存生成脚本，工具返回 `scriptPath` | 缺 retained workflow directory 时退化为进程生命周期临时存储，包括相关 `--no-session-log` 情形；进程退出即无法依此恢复 |

文档中的保存 / 发现命令：

```bash
muse workflows save review-change --from ./review-change.js --scope project
muse workflows list
```

项目文件落在 `.agents/workflows/review-change.js`，仅本地保存，需 commit / 分享后其他 clone 才能获得。Save 只验证文件与名字：普通、非空 UTF-8 文件，最多 512 KiB；不解析或运行 JS，语法错误在 launch 才暴露。脚本终值必须可 JSON 序列化，`undefined` 也会导致失败。「保存成功」不等于「工作流验证成功」。

**恢复不是进程快照，而是重放并复用结果**：

- 同进程修订：等失败 run 的 owner 停止，编辑返回的 `scriptPath`，用该路径和同一 run 的 `resumeFromRunId` 调 Workflow。脚本从头求值，复用「已完成 child calls 的最长不变前缀」。改动靠前调用可能让后续结果不能按此前缀规则复用，不能表述成任意命中历史结果缓存。
- 进程重启：在包含引擎的构建、保留脚本和 records 的前提下，运行下列命令，读取 retained session，复用已提交结果并在适用时重启剩余 child 工作。同一 workflow 同时只能有一个 owner，须等当前 attempt 结束或失败后再恢复。

```bash
muse workflows recover <run-id> --session <session-id> --apply
```

「已提交结果复用」仍不保证任意外部副作用 exactly-once。例如 child 已向外部系统写入、却在结果提交前崩溃，重跑如何避免重复，需要额外幂等键、外部状态核对或补偿策略；这是由恢复边界推导出的设计检查项，不是文档声称已有的保证。该文档也没有证明 goal 级 durable acceptance、跨 runtime handoff 或任意 OS 状态恢复。

对通用 Harness 的启发：spawn / wait 之外，脚本、阶段、可见控制、保留记录与结果复用已进入产品能力范围。独立控制面的增量要落到跨 run / 跨 runtime 的事实一致性、可验收证据与副作用边界；对用户则要体现为失败后少做一次转述、检查与手动重派。

#### Loop Engineering Toolkit：把 loop 工程纪律做成 audit / scaffold / guardrail

> 来源：[README](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/README.md#L31-L49)、[primitives](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/docs/primitives.md#L5-L97)、[primitives matrix](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/docs/primitives-matrix.md#L5-L15)、[loop design checklist](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/docs/loop-design-checklist.md#L5-L88)、[`patterns/registry.yaml`](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/patterns/registry.yaml#L1-L150)、[`loop-audit`](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/tools/loop-audit/src/auditor.ts#L54-L84)、[`loop-audit` score](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/tools/loop-audit/src/auditor.ts#L240-L294)、[`loop-init` scaffold](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/tools/loop-init/src/cli.ts#L216-L246)、[`loop-init` observability](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/tools/loop-init/src/cli.ts#L254-L311)、[`loop-context`](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/tools/loop-context/src/context-manager.ts#L1-L17)、[`loop-context` breaker](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/tools/loop-context/src/context-manager.ts#L141-L210)、[`loop-cost`](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/tools/loop-cost/src/estimator.ts#L127-L181)、[`loop-worktree`](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/tools/loop-worktree/src/worktree.ts#L8-L33)、[`loop-worktree` cleanup](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/tools/loop-worktree/src/worktree.ts#L184-L214)、[`mcp-server` resolver](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/tools/mcp-server/src/resolver.ts#L14-L24)、[budget skill](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/templates/SKILL.md.loop-budget#L10-L18)、[guard skill](https://github.com/cobusgreyling/loop-engineering/blob/2e030ebb628b93eff7dbd3a5cf6c0b36452569d7/templates/SKILL.md.loop-guard#L41-L70)。读取 commit `2e030eb`，整理时间：2026-07-09。

**定位**：`cobusgreyling/loop-engineering` 不是一个 agent runtime，也不是 workflow engine；它更像 **loop hygiene toolkit**：把“别只 prompt agent，要设计 loop”落成仓库文件、starter、skill、registry、audit score、成本估算、context breaker、worktree manifest 和 MCP 资源查询。它解决的是 adoption gap：团队知道要做长程 loop，但不知道从哪些最小工程护栏开始。

核心抽象：

```yaml
loop_engineering_toolkit_v0:
  repo_spine: LOOP.md + STATE.md + AGENTS.md
  operating_files: loop-budget.md + loop-run-log.md + loop-constraints.md + loop-ledger.json
  primitives: scheduling, worktrees, skills, MCP/connectors, subagents, state/memory
  patterns: daily-triage, pr-babysitter, ci-sweeper, dependency-sweeper, post-merge-cleanup, changelog-drafter, issue-triage
  tools: loop-init, loop-audit, loop-cost, loop-context, loop-sync, loop-worktree, loop-mcp-server, goal-audit
  rollout_levels: L0 draft, L1 report, L2 assisted, L3 unattended
```

代码亮点：

- **Readiness score 可操作**：`loop-audit` 不是泛泛 checklist，而是把 `STATE.md / LOOP.md / AGENTS.md / loop skills / verifier / safety / GitHub workflows / MCP / worktree / budget / run log / constraints / real activity` 变成加权信号，再用 L1/L2/L3 gate 限制“高分但没成本观测或没真实 run”的假成熟。
- **Scaffold 带默认安全姿势**：`loop-init` 按 pattern + tool 复制不同 starter，还会补 `loop-budget.md`、`loop-run-log.md`、`loop-constraints.md`、budget/constraint skills；对 fix-capable loop 额外种 `loop-ledger.json` 和 `loop-guard`，而 report-only loop 保持轻量。这比只给 prompt 模板更像工程产品。
- **成本模型前置**：`patterns/registry.yaml` 为每个 pattern 记录 cadence、risk、state file、phases、human gates、`tokens_noop / tokens_report / tokens_action / suggested_daily_cap / early_exit_required`；`loop-cost` 把 cadence 转 runs/day，并给 noop/report/action/realistic blend 四种成本情景。高频 PR/CI loop 的核心不是“跑得勤”，而是 empty watchlist 必须早退。
- **Context breaker 是最有含金量的代码**：`loop-context` 不调用 LLM，直接从 `loop-ledger.json` 做错误签名归一化、stack trace 裁剪、最近尝试去重、context injection 和熔断判断；连续同错、连续失败、token budget、max iterations 都会要求 escalate。这是“长程 agent 防空转”的最小可移植实现。
- **Worktree 不是口号，有 manifest 生命周期**：`loop-worktree` 用 `.loop-worktrees/manifest.json` 管 `active / rejected / escalated / merged / stale`，创建时一 run 一 branch，cleanup 默认只扫 rejected/escalated，且不 `--force` 时会保留有未提交改动的 worktree。这个细节比“用 git worktree 隔离”更接近可运维。
- **MCP resolver 降低 prompt stuffing**：`loop-mcp-server` 把 patterns、skills、state、budget、run log、safety docs 暴露成可查询资源，并做 `..` / path segment 安全检查。它体现的设计方向是：loop 知识应该能被工具按需读取，而不是每次塞进系统 prompt。

评价：它的强项是 **轻、可复制、可审计**，适合把个人/团队从“手动催 agent”推进到 L1/L2 的 operational loop；弱项也明显：大量判断仍是静态文件和正则启发式，`loop-audit` 可以被“摆文件”刷分，缺少强 event ledger、permission lease、evidence graph、真实 executor lifecycle 和跨 agent state kernel。因此它不是 LoopX 的替代，而是 LoopX 外围很值得借的 **hygiene layer**：scorecard、starter、pattern registry、cost guard、context breaker、worktree manifest、MCP resource resolver 都可以被吸收；LoopX 仍应负责 durable state、quota、handoff、evidence writeback 和多 agent frontier。

#### Loom：把 Coding Agent 固化为可恢复的软件交付状态机

> 来源：[README / Context Routing](https://github.com/valkor-ai/loom/blob/32f80926ac11ae514342401c6eeaae1fb860656a/README.md#L32-L117)、[Technical Report](https://zonodqioyxil6r3k.public.blob.vercel-storage.com/Loomline-v0.pdf)、[`ActionResult`](https://github.com/valkor-ai/loom/blob/32f80926ac11ae514342401c6eeaae1fb860656a/src/rust/core/action_result.rs#L7-L101)、[`TransitionEngine`](https://github.com/valkor-ai/loom/blob/32f80926ac11ae514342401c6eeaae1fb860656a/src/rust/core/transition.rs#L58-L173)、[`NextAction`](https://github.com/valkor-ai/loom/blob/32f80926ac11ae514342401c6eeaae1fb860656a/src/rust/core/next_action.rs#L6-L63)、[delivery state](https://github.com/valkor-ai/loom/blob/32f80926ac11ae514342401c6eeaae1fb860656a/src/rust/core/status.rs#L12-L110)、[write authorization](https://github.com/valkor-ai/loom/blob/32f80926ac11ae514342401c6eeaae1fb860656a/src/rust/state/write_targets.rs#L49-L180)、[atomic store](https://github.com/valkor-ai/loom/blob/32f80926ac11ae514342401c6eeaae1fb860656a/src/rust/state/store.rs#L112-L128)、[candidate acceptance](https://github.com/valkor-ai/loom/blob/32f80926ac11ae514342401c6eeaae1fb860656a/src/rust/state/lifecycle_store.rs#L17-L41)、[Claude Code stop guard](https://github.com/valkor-ai/loom/blob/32f80926ac11ae514342401c6eeaae1fb860656a/plugins/claude-code/hooks/loom-workflow-guard.js#L16-L74)。读取 commit `32f8092`，版本 `0.2.7`。

Loom 不是新的 coding model，也不是 Temporal 式通用 durable runtime，而是一个 **model-neutral、project-local 的软件交付 harness**。Codex、Claude Code、OpenCode 仍负责理解和执行；Loom 的 Rust MCP server 负责把 clarify、architecture、plan、execute、review、repair、local preview 和 handoff 串成显式状态机，并把需求、任务、测试、runtime facts 和 repair history 留在 `.loom/`。

```text
@loom request
-> TransitionEngine 读取 project / delivery / phase 状态
-> ActionResult:
   auto_runnable | user_gate | active_operation
   repairable_error | done | blocked | failed
-> NextAction:
   requestRef + readGroups + writeTargets + submitTool
-> Agent 定向读取、执行并提交 candidate / task result
-> Loom 校验 contract fingerprint、字段、目标与 evidence
-> candidate 被接纳为 canonical artifact，推进 next_action
```

最有价值的不是阶段名称，而是把“继续做什么”和“允许如何做”合成一个协议：

- **Runtime 拥有 continuation**：`auto_runnable` 明确 `stopAllowed=false`；Claude Code hook 会阻止 Agent 在非终态提前结束。续跑不再只靠 prompt 里的“请继续”。
- **Context routing 同时也是 authority routing**：`requestRef` 指向本轮契约，`readGroups` 只暴露必要字段，`writeTargets` 和 `submitTool` 限定回写面；提交时还检查 fingerprint 和读取审计，避免拿旧契约或未读内容生成新状态。
- **Candidate 不是 source of truth**：Agent 先写候选，Loom 做 normalize / validate / accept；接纳后才成为 canonical artifact，候选随即清理。实现、review、repair 也分阶段保存，降低 Agent 自写自验的偏差。
- **跨 Agent 复用的是协议，不是共享脑内上下文**：多个 MCP-capable Agent 都可接手同一个 delivery state，但 Loom 当前并没有 Agent Team、mailbox、claim 或 swarm 调度。

设计动机很直接：代码生成已经便宜，真正昂贵的是不丢需求、不半途宣布完成、保留验证证据，以及中断后继续交付。Loom 用 typed state、窄上下文和显式 submit gate 把这些从“好 Agent 应该记得”改成 runtime contract；它比 Loop Engineering Toolkit 更接近一个产品化的、软件交付专用 State Kernel。

边界也要说清：

- `.loom/` 通过临时文件、`fsync + rename` 和 operation lease 获得本机恢复能力，但默认被 git ignore；当前一个 project 只有一个 active delivery，也没有 Temporal 的 event history replay、分布式 task queue、HA 与通用并发事务。因此这里的 durable 是 **跨 session 的本地持久化**。
- `writeTargets` 约束 Loom artifact 的提交协议，不等于 OS 级 sandbox；Agent 通过 shell 修改真实 repo 时，权限隔离仍要交给外层 container / Seatbelt / Landlock。
- 固定 SDLC 与大量 schema 适合较完整的应用交付，却可能压重成熟仓库中的小 patch。Technical Report 主要给出愿景和设计论证，没有外部 benchmark；schema 能保证结构完整，不能保证模型产出的语义正确。
- 当前 deploy 是本地 Docker Compose preview，不是生产发布平台。源码测试覆盖很广，但干净 checkout 直接跑完整 Rust suite 仍依赖另行安装 Python knowledge worker 的 `jieba` 等包。

| 对比 | 主要拥有者 | 与 Loom 的差异 |
| --- | --- | --- |
| Dynamic Workflow | 单次 run 的 script control flow | Loom 额外持久化软件交付阶段、契约、证据与 repair state |
| Temporal | 通用 durable execution、retry、task queue、replay | Loom 提供领域语义与 Agent 协议，但不是分布式执行底座 |
| LoopX | 跨 run / agent 的 goal、claim、quota、evidence、gate、handoff | Loom 更窄、更深、阶段更固定；接近 software-delivery-specific State Kernel |

LoopX 最值得借的是 `ActionResult + stopAllowed`、`requestRef + readGroups + writeTargets + submitTool`、candidate-to-canonical acceptance、repairable error 和 transition decision log；不宜照搬的是巨大的领域 schema、固定 SDLC，以及缺少共享并发 authority 的本地隐藏状态。

#### 事件驱动工单与跨会话恢复（DSH SuperAgent）

用户在群聊和 PR 里继续同一项工作时，系统负责找回原工单和执行上下文。DSH SuperAgent 用常驻 Router 承接新请求和跨任务协调，独立 Worker 并行做具体工作。长工具调用可以在后台运行，前台在当前推理步结束后接收新消息。公开研究原型是一个 DeepSeek Harness 插件，面向单个 GitHub 仓库，可选接入飞书。实现以 `8c32a9d` 的源码与测试断言为据。[设计原文 §2–4](https://mp.weixin.qq.com/s/zoS7GlReWPhfCjENGxXCdg) · [原型 README](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/README.md#L1-L9)

- **订阅决定送到哪里，授权决定能做什么。** 群消息、PR 评论和 CI 结果统一成 `Trigger`，同一话题或 PR 下的事件组成 `Thread`。新请求先由程序检查来源和身份，候选再交给模型判断。默认 `observe` 仍评估需要推断意图的候选，满足接单条件时只记录 `would_accept`，获准的明确请求照常接单。接单创建 `Ticket` 和记录授权来源、规则版本、工作范围的 `Mandate`。已有归属的跟进直接送给 Worker。若“修回归”的话题里有人顺带要求新增导出按钮，Worker 可以交回消息，最后一个持有它的工单释放后再进入评估。[授权规则](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/docs/002-authorization.md#L7-L44) · [接单模式](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/src/policy.ts#L34-L60) · [跟进测试](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/tests/followups.spec.ts#L135-L155)
- **上下文沿引用取回。** Inline & Spill 在提示里放摘要、相邻信息和关联 ID，完整记录按需读取。一次链式召回可以沿着「消息 → 群话题 → Worker Session → 另一个 PR 讨论」找回前情。这种方式适用于关联清楚的近期工作，跨月记忆仍待解决。[设计原文 §3.3、§8.1](https://mp.weixin.qq.com/s/zoS7GlReWPhfCjENGxXCdg)
- **工单跨执行尝试存活。** `Ticket` 代表已授权的工作，`Assignment` 代表一次执行尝试，Worker Session 保留会话历史。每个工单使用独立目录，可配置为 Git worktree。进程仍以操作者的 OS 身份执行，文件权限由该身份决定。Worker 提交 PR 并报告 `ready` 后可以释放执行名额，面板区分等待人工回答、等待验收和等待后续事件。重启时，忙碌的工单通常用同一 Session 和目录启动新 `Assignment`，还未进入会话历史的输入会重投，旧进程中的 Shell job 随进程结束。[领域模型](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/docs/001-domain.md#L25-L43) · [执行与等待](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/docs/003-execution.md#L5-L61) · [重启恢复](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/docs/003-execution.md#L135-L157)
- **本地队列记录待办，外部读回确认结果。** SQLite 保存工单、事件、决定、待执行动作和发送回执。Outbox 在同一事务中写入待发记录并入队，提交后再发送。如果 GitHub 已创建 PR、本地还没记下，新的执行尝试要先检查工作目录、Git 历史和 GitHub 状态，再决定怎么继续。[持久化表](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/docs/007-architecture.md#L450-L466) · [Outbox 源码](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/src/app/outbox.ts#L26-L50) · [恢复指令](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/src/core/assignments.ts#L17-L22)

**云端在线和执行设备可用各有自己的生命周期。** 文章设想云端 Agent Loop 持续接事件和作决策，数据库保存会话与任务状态，端侧 daemon 在真实开发环境执行并回传结果。设备离线时云端仍可接到事件，依赖该设备的步骤等它重新上线。主系统外的 Watchdog Session 还要判断 Worker 是否重复失败、缺少新证据或偏离目标。公开原型的部署文档给出可选的小时巡检，从另一个 DSH profile 检查服务和组件健康，对适合的故障尝试重启并尊重人工停止。跨设备执行与任务级语义巡检属于文章的设计探索。[设计原文 §5–6](https://mp.weixin.qq.com/s/zoS7GlReWPhfCjENGxXCdg) · [本地巡检](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/docs/006-deployment.md#L100-L141)

**固定分工缩短长尾，订阅直通减少路由开销。** 合成实验每轮约 300 条消息、20 个工作请求，每种方案重复 5 次。编码用耗时工具模拟，消息间隔和工作耗时缩至四分之一，模型调用耗时取真实值。去掉直通后完成时间接近原方案，Router 的决定多约 30%，全会话读缓存 token 多约 37%。这组证据衡量调度延迟和缓存读取，真实编码质量与总账单需要另测。[原文 §7.1](https://mp.weixin.qq.com/s/zoS7GlReWPhfCjENGxXCdg)

| 方案 | 从请求到结果 P50 / P95（分钟） | 全会话读缓存 token（每轮） |
|---|---:|---:|
| SuperAgent | 12.4 / 15.7 | 2323 万 |
| SuperAgent，去掉直通 | 12.6 / 15.5 | 3177 万 |
| 单 Session + 子 Agent，中性提示 | 20.4 / 29.5 | 605 万 |
| 单 Session + 子 Agent，优先委派 | 13.8 / 29.0 | 1082 万 |

#### 长程 Goal 的领域能力组合

ToolSpace 把轨迹里反复出现的工具关系变成可重放的任务。对 LoopX，更有价值的研究对象是**目标发出以后，世界继续变化，另一个会话还能依据新事实找到并组合需要的领域能力**。历史轨迹可以推荐曾经有效的搭配。当前 Goal 的验收条件、外部状态和证据版本决定这一回该调用什么、该等什么、哪些成果还能沿用。[ToolSpace 的训练环境合成](./AI-Applied-Algorithms.md#从执行轨迹合成训练环境与任务toolspace)

LoopX 的 capability 以它负责的**领域结果与判断**为单位。Issue Fix 读到 GitHub 仍显示 `CHANGES_REQUESTED`，会结合更新的修复提交和完整评审线程判断是否该等复审。Kernel 根据判断接纳后续任务或安排等待。一次修复进展也能同时成为 Explore 的发现和 Periodic Report 的输入。报告交付失败时只恢复交付，修复的完成状态仍由 Issue Fix 的证据决定。[评审状态机](https://github.com/loopx-project/loopx/blob/f8ef1a63f12fb042c62b3f5b828a432da1b568b2/loopx/capabilities/issue_fix/pr_lifecycle.py#L1223-L1248) · [能力组合 RFC](https://github.com/loopx-project/loopx/pull/9011)

| 环节 | 长程执行中的判据 |
| --- | --- |
| 发现 | 从反复出现的错误或验收缺口出发。先检查已有领域规则、Goal 的启用状态、宿主是否调用、当前证据是否齐全，再判断是否值得新增或改进能力 |
| 调用 | 由工作时机决定。会话恢复时读当前证据，工作写回后可触发报告，需要研判时由 Agent 发起研究。涉及外部副作用时，执行前核对绑定与授权，丢响应后先对账 |
| 组合 | 沿实际验收依赖传递带来源和版本的领域结果。两个消费者独立时沿用现有入口，有共享资源或真正依赖时再规划。输入变化只使受影响的判断需要重验 |
| 演化 | 单个 Goal 换方法属于采用策略。多个任务反复出错时，用受影响的决定和来源版本形成候选改进，在留出任务上比较返工、漏处理和总成本，再决定是否更新领域规则 |

**DSH 插件是能力的交付方式。** 例如 DSH 观察器可把 `session/event` 转为共用的观察记录，可靠性诊断能力用它判断停滞、重复和恢复。LoopX 扩展也可通过 `[[implements]]` 接入已有能力，或通过 `[[provides]]` 声明可独立验收的新结果。当前 RFC 提议先做只读参考实现，让 DSH 和另一个独立入口输入等价观察，共用一份版本化领域契约和测试用例，同时保留各自来源。再根据第二位作者实际重复编写的部分，判断是否需要生成器。现有 `loopx extension init` 生成的是独立 provider 骨架。[DSH 观察器](https://github.com/loopx-project/loopx/blob/f8ef1a63f12fb042c62b3f5b828a432da1b568b2/packages/dsh-loopx-plugin/src/observer.ts#L652-L674) · [RFC 的插件接入与骨架提案](https://github.com/loopx-project/loopx/blob/f180192083f3d1015b73e6a7d12b3ac2d2fca0a8/docs/architecture/rfcs/goal-scoped-capability-portfolio-v0.zh-CN.md#dsh-插件接入与能力作者骨架)

**实验设计。** 固定模型、底层工具和预算，从真实 PR 的中间状态恢复两个新会话，两边都显示 `CHANGES_REQUESTED`。一边的修复已提交且线程全部解决，另一边仍有未解决意见。前者应等复审，后者应继续修复。分别统计无谓返工与遗漏修改，再把同一修复结果交给 Explore 和报告，制造一次报告交付失败，检查恢复时是否只重试失败的交付。测试数据可以很小，只要变化足以改变正确决策，而且错误动作能被验证器抓住。完整验收还要记录最终交付、运行成本与人工介入，实验仍待执行。[RFC 的验证与验收](https://github.com/loopx-project/loopx/blob/f180192083f3d1015b73e6a7d12b3ac2d2fca0a8/docs/architecture/rfcs/goal-scoped-capability-portfolio-v0.zh-CN.md#9-验证与验收)

#### Flowtrace：把 agent 工作从 transcript 变成 git-backed trace

> 来源：[README](https://github.com/AIScientists-Dev/Flowtrace/blob/1571c76365c02c13d50b943cedd36e3b21865757/README.md#L23-L94)、[trace folder layout](https://github.com/AIScientists-Dev/Flowtrace/blob/1571c76365c02c13d50b943cedd36e3b21865757/README.md#L153-L175)、[PHILOSOPHY](https://github.com/AIScientists-Dev/Flowtrace/blob/1571c76365c02c13d50b943cedd36e3b21865757/docs/trace/PHILOSOPHY.md#L3-L12)、[soft execution model](https://github.com/AIScientists-Dev/Flowtrace/blob/1571c76365c02c13d50b943cedd36e3b21865757/docs/trace/PHILOSOPHY.md#L70-L132)、[CLI reference](https://github.com/AIScientists-Dev/Flowtrace/blob/1571c76365c02c13d50b943cedd36e3b21865757/docs/trace/CLI.md#L7-L19)、[`Trace` / `StepSpec`](https://github.com/AIScientists-Dev/Flowtrace/blob/1571c76365c02c13d50b943cedd36e3b21865757/crates/flowtrace-core/src/schema.rs#L7-L77)、[`RunState`](https://github.com/AIScientists-Dev/Flowtrace/blob/1571c76365c02c13d50b943cedd36e3b21865757/crates/flowtrace-core/src/state.rs#L13-L35)、[`reply` / evidence schema](https://github.com/AIScientists-Dev/Flowtrace/blob/1571c76365c02c13d50b943cedd36e3b21865757/crates/flowtrace-core/src/output.rs#L12-L49)、[`make-trace` skill](https://github.com/AIScientists-Dev/Flowtrace/blob/1571c76365c02c13d50b943cedd36e3b21865757/skills/make-trace/SKILL.md#L30-L50)。读取 commit `1571c76`，整理时间：2026-07-04。

**定位**：Flowtrace 不是 workflow engine，也不是另一个聊天 UI，而是把 agent 工作过程外部化为一个 **git-backed、file-backed、可检查、可复用、可局部重跑的 trace artifact**。它解决的是高价值知识工作里 chat transcript 的四个问题：太长看不住、结果难核验、中间假设难 steer、成功经验会蒸发在 scrollback 里。

核心抽象：

```yaml
flowtrace_contract_v0:
  trace_root:
    trace.json:
      id:
      title:
      description:
      version:
      steps:
        "<step_id>":
          name:
          does:
          from_steps: []
          assets: []
      deliverable:
        description:
        assets: []
    steps/<step_id>/STEP.md: per-step contract + implementation hints
    resources/: shared static inputs
    runs/<run_id>/:
      state.json: single source of truth for run status
      replies/NNNN.json: append-only structured-output stream
      <step_id>/: runtime files, official assets, scratch
```

设计动机：

- **把 composition knowledge 从 prompt / transcript 里拿出来**：Skill 复用的是动作，Workflow 复用的是执行控制流，Flowtrace 复用的是“这类任务该如何拆、哪些步骤并行、哪些产物喂给下游、最终交付物是什么”。它自称 soft scaffold for cognition，重点是方法图，不是调度引擎。
- **用文件和 git 代替口头进度**：每个 step 写出文件，`state.json` 记录 status / assets，`replies/NNNN.json` 记录结构化结论和 evidence；每次 CLI write 都只提交声明路径，不做 `add -A`。这让 run 的中间过程可审计、可时光回看，也让“我做完了”变成 asset + evidence，而不是文本声明。
- **把 steer 从重跑整条 chat 变成重跑局部 DAG**：`done` 不是终态，step 可以重新进入 `running`；`flowtrace show --downstream <step_id>` 给出拓扑有序的下游步骤。它刻意不把 stale flag 写进 state，因为 trace 是软方法图，传播责任属于 executor。
- **降低 agent 的 context 压力**：agent 不必背完整历史，只要按结构读 `trace.json`、当前 step 的 `STEP.md`、上游 declared assets 和当前 run state。结构化读取替代线性 scrollback，适合长 session、复用 runbook、技能沉淀和高风险报告。

`make-trace` skill 暴露了它真正难的部分：不是写 JSON，而是把一个 SKILL.md、runbook、chat log 或已完成任务 **lift 成 faithful DAG**。它要求判断哪些认知动作该升成 step，哪些只是 step 内部规则；要求独立二次核验 DAG 是否忠于来源；还强调互斥 deliverable 应拆成多个 trace，而不是在一个 trace 里塞条件分支。

评价：

- **强项**：它非常适合“会重复、要核验、要交给别人或未来自己复用”的任务，例如投研、尽调、安全 gate、复杂调研、bug-fix learning loop。相比普通 agent trace / observability，它更接近 procedure memory：把过程、证据、交付物和局部重跑边界保存成可读文件。
- **边界**：Flowtrace 不是 executor，不负责调度、权限、预算、sandbox、grader，也不强制 step output schema。它的 soft 设计避免过早把认知方法硬编译成 workflow，但也意味着生产级长程 agent 仍需要外层 control plane：谁来执行、何时执行、失败如何 gate、staleness 如何强制传播、哪些 evidence 足以验收。
- **和 Dynamic Workflow 的差异**：Dynamic Workflow 是 execution artifact，适合阶段明确、可自动执行、需要确定性 replay 的任务；Flowtrace 是 knowledge artifact，描述“这类任务如何做”，允许 executor 跳过、重排、替换实现。前者管路径，后者管方法和证据。

对 LoopX / Agent Harness 的启发：Flowtrace 可以作为 `task_trace_artifact_v0`，被 LoopX 这类 control plane 引用为某个 goal / todo 的工作账本。短期值得借的是：`trace.json` 的 step/dependency/deliverable schema、`state.json` 的 run SOT、append-only replies、path-backed evidence、exact-path git commit、downstream rerun 查询，以及从成功 run 反向沉淀 procedure trace 的 `make-trace` 流程。

#### Humanize：用 Codex review 把 Ralph Loop 变成工程闭环

> 来源：[README](https://github.com/PolyArch/humanize/blob/0ec921a36b4365df503511c5567bbd3e02db0df5/README.md#L7-L26)、[Quick Start](https://github.com/PolyArch/humanize/blob/0ec921a36b4365df503511c5567bbd3e02db0df5/README.md#L42-L77)、[Usage / Plan Understanding Quiz](https://github.com/PolyArch/humanize/blob/0ec921a36b4365df503511c5567bbd3e02db0df5/docs/usage.md#L5-L40)、[`start-rlcr-loop` command](https://github.com/PolyArch/humanize/blob/0ec921a36b4365df503511c5567bbd3e02db0df5/commands/start-rlcr-loop.md#L13-L195)、[`setup-rlcr-loop.sh`](https://github.com/PolyArch/humanize/blob/0ec921a36b4365df503511c5567bbd3e02db0df5/scripts/setup-rlcr-loop.sh#L821-L907)、[`loop-codex-stop-hook.sh`](https://github.com/PolyArch/humanize/blob/0ec921a36b4365df503511c5567bbd3e02db0df5/hooks/loop-codex-stop-hook.sh#L785-L940)、[`codex review` phase](https://github.com/PolyArch/humanize/blob/0ec921a36b4365df503511c5567bbd3e02db0df5/hooks/loop-codex-stop-hook.sh#L1209-L1316)、[`ask-codex.sh`](https://github.com/PolyArch/humanize/blob/0ec921a36b4365df503511c5567bbd3e02db0df5/scripts/ask-codex.sh#L244-L415)、[BitLesson](https://github.com/PolyArch/humanize/blob/0ec921a36b4365df503511c5567bbd3e02db0df5/docs/bitlesson.md#L25-L50)。读取 commit `0ec921a`，整理时间：2026-07-05。

**定位**：Humanize 是一个 Claude Code plugin，核心工作流叫 RLCR（Ralph-Loop with Codex Review）。它不是新的代码生成模型，也不是完整 agent control plane，而是把“Claude 一轮轮实现”放进 **plan gate + stop hook + independent Codex review + code review phase** 的工程闭环里：Claude 负责实现，Codex 负责独立审查 summary / diff，问题反馈回下一轮，直到 acceptance criteria 和 code review 都过。

核心抽象：

```yaml
humanize_rlcr_contract_v0:
  input:
    idea: /humanize:gen-idea
    plan: /humanize:gen-plan --input draft.md --output plan.md
    refined_plan: /humanize:refine-plan --input plan.md
  preflight:
    plan_compliance_check: repo relevance + no branch-switching
    plan_understanding_quiz: two MCQs before execution
  loop_state:
    root: .humanize/rlcr/<timestamp>/
    state: state.md
    plan_backup: plan.md
    goal_tracker: goal-tracker.md
    round_contract: round-N-contract.md
    round_summary: round-N-summary.md
    review_result: round-N-review-result.md
  phases:
    implementation: Claude implements, then Codex reviews summary via codex exec
    review: codex review --base <base_commit> checks actual code changes
    finalize: cleanup / simplification before exit
  memory:
    bitlesson: .humanize/bitlesson.md
    per_round_delta: Action none|add|update
```

设计动机：

- **Ralph Loop 的问题不是“不够循环”，而是“循环会放大错误计划”**：Humanize 把这个称为 wishful coding。`start-rlcr-loop` 前先做 plan compliance check，再用独立 agent 出两道 plan understanding quiz；quiz 不强制阻断，但制造一个很有价值的摩擦：用户必须知道自己准备让 agent 执行什么。
- **把 review 变成退出 gate，而不是靠 Claude 自觉**：Claude 想结束时，Stop hook 会检查 summary、round contract、BitLesson Delta、todo 是否完成、branch 是否漂移、plan 是否被改、工作区是否干净、文件是否过大；随后用 `codex exec` 审查本轮 summary。只有 Codex 最后一行给出 `COMPLETE`，才进入代码审查阶段。
- **把“实现完成”与“代码质量过关”拆成两阶段**：Implementation Phase 关注是否按 plan / goal tracker 推进；Review Phase 调 `codex review --base <base_commit>` 看真实 diff，并用 `[P0-9]` severity marker 判断是否继续循环。这个设计避免 summary 自洽但代码有问题，也避免一开始就让 code review 承担所有目标对齐职责。
- **用 BitLesson 做 project-level 过程记忆**：每轮 summary 必须包含 `## BitLesson Delta`，记录是否新增 / 更新项目经验。它试图解决 Ralph Loop 的另一个问题：同一个项目里 agent 反复踩同一个坑，但经验没有进入下一轮。

评价：

- **强项**：它是非常现实的 AI coding harness 样本。价值不在“Claude + Codex”这个组合本身，而在把 plan 理解、独立审查、退出拦截、diff review、过程记忆、monitor dashboard 全部做成可运行协议。它把 Ralph Loop 从“脚本不断重启 Claude”升级成“每轮必须留下 summary / contract / review / lesson”。
- **边界**：它强依赖 Claude Code hooks、Codex CLI、shell 脚本和 Markdown 状态文件；很多 gate 仍通过文本 marker、文件命名和 hook 行为维持，不是强类型事件系统。它也不是 LoopX 那类多目标 control plane：同一 repo 默认只允许一个 active loop，缺少 durable task ledger / permission lease / budget ledger / typed artifact store。
- **和 Flowtrace / LoopX 的差异**：Flowtrace 保存“方法图和证据”，Humanize 驱动“具体 coding loop 的准入、执行、review 和退出”；LoopX 管多目标长程状态，Humanize 更像单个 coding task 的 loop harness。三者可以组合：LoopX 选任务和 gate，Humanize 跑 coding loop，Flowtrace / run log 保存可复用方法和证据。

对 LoopX / Agent Harness 的启发：短期可借 `plan_understanding_gate_v0`、`round_contract_v0`、`cross_model_review_gate_v0`、`mainline_progress_verdict`、`review_phase_by_base_commit`、`bitlesson_delta_v0`。但实现上不要照搬 hook-script + Markdown marker 作为唯一事实源，更好的方向是把这些变成 typed event / state transition / artifact ref：`summary_submitted -> summary_reviewed -> code_review_started -> review_issues_found -> finalize_ready`。

#### RLCR Loop 调研补充：2026-08 状态

> 来源：[README main](https://github.com/PolyArch/humanize/blob/0ec921a36b4365df503511c5567bbd3e02db0df5/README.md#L7-L26)、[dev README 1.17.0](https://github.com/PolyArch/humanize/blob/517dcf49158dbdefe45d710f344f4c82dfe08fda/README.md#L9-L26)、[dev usage：gen-idea / explore-idea / capability map / agent-teams](https://github.com/PolyArch/humanize/blob/517dcf49158dbdefe45d710f344f4c82dfe08fda/docs/usage.md#L80-L187)、[start-rlcr-loop command](https://github.com/PolyArch/humanize/blob/517dcf49158dbdefe45d710f344f4c82dfe08fda/commands/start-rlcr-loop.md#L130-L154)、[agent-teams-core.md](https://github.com/PolyArch/humanize/blob/517dcf49158dbdefe45d710f344f4c82dfe08fda/prompt-template/claude/agent-teams-core.md#L1-L25)、[install-for-codex.md](https://github.com/PolyArch/humanize/blob/0ec921a36b4365df503511c5567bbd3e02db0df5/docs/install-for-codex.md#L3-L34)、[Tessl humanize-rlcr skill](https://tessl.io/registry/skills/github/PolyArch/humanize/humanize-rlcr)、[SGLang SOTA Humanize Loop](https://github.com/BBuf/AI-Infra-Auto-Driven-SKILLS/blob/00fefe32639c87e013030e9ad2db74e571b65010/skills/sglang-sota-humanize-loop/SKILL.md#L1-L12)。读取 commit：main `0ec921a`、dev `517dcf4`、BBuf `00fefe3`，整理时间：2026-08-21。

**现状**：canonical repo 仍是 `PolyArch/humanize`；`humania-org/humanize` 会 301 重定向到 PolyArch，DeepWiki / 插件站里的旧路径只是别名。main 分支 v1.16.0 停在 `0ec921a`（2026-04-30），dev 分支 v1.17.0 在 `517dcf4`（2026-07-18），GitHub Releases 为空，所以 dev 能力仍是 experimental。RLCR 的定义没变：Ralph-Loop with Codex Review，也可读作 Reinforcement Learning with Code Review。

**重要修正**：RLCR 现在不是只能跑在 Claude Code hooks 里。main 分支的 `docs/install-for-codex.md` 已提供 Codex 原生安装路径：同步 `humanize-rlcr` 等 skill 到 `$CODEX_HOME/skills`，写入 `$CODEX_HOME/hooks.json` 的 `HumanizeStop` 原生 Stop hook，启用 `codex_hooks`，Codex CLI 需要 >= 0.114.0；Tessl 注册页把它作为 Codex 入口 flow（`/flow:humanize-rlcr`）。实现边界仍是“hook + shell + Markdown marker”，但不再是 Claude Code 专属。

**1.17 dev 的新增量**：

1. `gen-idea` 从单一 brainstorm 变成 directed-diversity：lead agent 选 N 个正交方向，N 个 Explore subagent 各自基于 repo 取证，输出 draft + `directions.json`；`explore-idea` 再为每个方向起 bounded parallel prototype worker（默认 6，worker 最多 2 轮、60 分钟超时），每个 worker 在独立 git worktree 里跑，产出 `manifest.json / dispatch-prompts / worker-results.jsonl / explore-report.md / final-idea.md`。这解决了“方向探索不能并行”的问题。
2. `gen-plan --coach` 在每个 planning stage 后做 mandatory short-answer quiz，mismatch 被归类成 design drift / AI correction / background gap；生成的 plan 带 `Feature Map / Capability Map`，RLCR 的 Goal Tracker 和 round contract 记录 `Capability Anchor`，让 Claude 实现和 Codex review 都钉在全局 capability 节点上，而不是只盯局部 task。
3. task tag routing：`coding -> Claude`、`analyze -> Codex`；`--agent-teams` 让 Claude 只当 team leader（不写代码），用 Task tool 拆分 5-6 个独立任务、严格 file ownership、成员冷启动、按需 blockedBy 串行、BitLesson 纪律，最后 leader 合并 commit。这是 RLCR 对实现层并行的尝试，收敛 gate 不变。
4. `humanize monitor web` 提供 per-project browser dashboard，只读 `.humanize/rlcr/<session>/` 和 Codex 日志，不支持远程 WebSocket，SSH tunnel 是推荐远程方式。它本质是 observer，不是新的 capture pipeline。

**对 harness 的启示**：RLCR 1.17 的演进方向值得 LoopX 吸收：把方向级并行（worktree 隔离）、实现级并行（team leader + file ownership）、能力级上下文（capability anchor）都放在同一套 plan gate / review gate 之内；并行不能绕过收敛。可沉淀的 schema 线索：`directions.json`、`explore/manifest.json`、`capability_anchor`、`task_tag: coding|analyze`、`agent_teams: true`、`file_ownership_boundary`。SGLang 侧的 `sglang-sota-humanize-loop` 是 RLCR 在真实 serving 优化里的领域化样例：先固定 benchmark，再让 gap decision / profiling / patch / revalidation 全部住在同一个 RLCR loop 内，失败 candidate 也留 artifact。

#### Oh My Humanize：把 Humanize 从 hook loop 推成 workflow-native terminal agent

> 来源：[humanfia/oh-my-humanize README](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/README.md#L19-L22)、[workflow advanced](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/README.md#L81-L107)、[tool surface](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/README.md#L193-L316)、[workflow artifact / freeze / promotion policy](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/docs/workflows.md#L3-L87)、[read-only node contract](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/docs/workflows.md#L89-L99)、[Humanize RLCR candidate](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/docs/workflows.md#L101-L156)、[KDA Humanize candidate](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/docs/workflows.md#L173-L211)、[workflow dashboard](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/docs/workflows.md#L245-L316)、[authoring notes](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/docs/workflows.md#L363-L380)、[`humanize-rlcr.omhflow`](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/packages/coding-agent/examples/workflow/experimental/humanize-rlcr/humanize-rlcr.omhflow#L21-L78)、[`humanize-rlcr` edges](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/packages/coding-agent/examples/workflow/experimental/humanize-rlcr/humanize-rlcr.omhflow#L230-L278)、[`kda-humanize.omhflow`](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/packages/coding-agent/examples/workflow/experimental/kda-humanize/kda-humanize.omhflow#L21-L50)、[`kda-humanize` nested Humanize + promotion](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/packages/coding-agent/examples/workflow/experimental/kda-humanize/kda-humanize.omhflow#L111-L201)、[task agent discovery](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/docs/task-agent-discovery.md#L22-L38)、[advisor](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/docs/advisor-watchdog.md#L3-L6)、[memory](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/docs/memory.md#L1-L21)、[bash runtime](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/docs/bash-tool-runtime.md#L76-L112)、[Hashline](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/packages/hashline/src/prompt.md#L3-L43)、[approval mode / subagents](https://github.com/humanfia/oh-my-humanize/blob/1a9f715c10024348065f0b1be64bac4abc5d2868/docs/approval-mode.md#L1-L23)。读取 commit `1a9f715`，整理时间：2026-07-06。

**定位**：Oh My Humanize（OMH）不是 PolyArch/humanize 的轻量插件，也不是单纯“让输出更像人”的 prompt 包，而是一个 **workflow-native terminal coding agent**。它把 Humanize / RLCR 的 plan gate、human gate、implementation loop、Codex-style review 和 code-review cleanup，提升成 `.omhflow + resources` artifact、production freeze、checkpoint / restart、TUI workflow dashboard、experimental flow promotion policy，再叠加一整套 coding agent 工具基座：Hashline edits、LSP / DAP、persistent Python / Bun、browser、subagents、advisor、memory、internal URL schemes、native shell / PTY。

核心抽象：

```yaml
omh_workflow_native_agent_contract_v0:
  workflow_artifact:
    file: "*.omhflow"
    resources: same-name directory with prompts/scripts/fixtures
    production_run: immutable freeze
    lifecycle: stop -> checkpoint -> approved_change -> refreeze -> restart
  flow_library:
    tiers: built_in_practical | experimental | external_candidate | demo
    promotion_evidence: >8h Project x Flow x Task + audited artifacts
    stable_builtin_set: intentionally empty until evidence-backed
  node_contract:
    workspaceAccess: read | write
    read_node_guard: fail activation if tracked/staged/untracked workspace changed
    context: workflowContext / OMP_WORKFLOW_CONTEXT
  humanize_rlcr_candidate:
    gates: plan_compliance -> human_understanding -> implementation_summary_review -> code_review -> final_alignment
    loop_verdicts: CONTINUE | COMPLETE, ISSUES | CLEAN, rework | finish
  kda_humanize_candidate:
    outer_flow: task_contract -> workspace_inspection -> plan -> humanize_subflow -> candidate_validation -> promotion_decision
    subflow_boundary: imported Humanize shown as function-like call
  tool_substrate:
    edit_integrity: hashline content-hash anchors + stale-anchor rejection
    execution: bash with PTY / non-PTY / async jobs, persistent Python and Bun eval
    code_intel: LSP + DAP
    collaboration: first-class subagents + typed output + advisor sidecar
    memory: project-scoped Hindsight / memory://
    resources: pr:// issue:// agent:// skill:// rule:// artifact:// memory:// conflict://
```

设计动机：

- **把 RLCR 从 hook-script 约束推到 workflow runtime 约束**：PolyArch/humanize 依赖 Claude Code hook、shell 脚本和 Markdown marker；OMH 把同样的 plan / implement / review / cleanup 结构写进 `.omhflow` 的 node、edge、resources、stateSchema 和 gates。模型仍然做实现与判断，但 loop 的拓扑、准出门、重启边界和资源依赖变成可审计 artifact。
- **把“长程”定义成 evidence policy，而不是睡够八小时**：OMH 明确把稳定内置 flow 留空，实验 flow 需要跨真实项目和任务的长程证据才能晋升；一次八小时 run 只是候选证据。它还强调 flow 不能靠 sleep / hold / duration-check 保活，必须由 transcript 和 artifacts 证明持续有效工作。
- **把 operator experience 做成一等接口**：workflow dashboard 不是打印一张图，而是持续展示 topology、loopback、frontier、active agent、checkpoint、steer / interrupt / stop / restart / change。这个点对长程 agent 很关键：用户不该只在最终报告里发现 agent 早就跑偏。
- **把工具可靠性前置到 harness 层**：Hashline 用 read/search 产生的 content-hash tag 锚定编辑，stale anchor 直接拒绝；bash runtime 区分 PTY / non-PTY / async job / output artifact；LSP / DAP / browser / eval / internal URL 都收进同一工具面。它的判断是：长程 coding agent 的上限不仅取决于模型，还取决于 edit、exec、observe、review、resume 这些 primitive 是否够硬。

评价：

- **强项**：OMH 是一个很好的“端侧 agent runtime 设计标本”。它把 Humanize 的工程纪律、oh-my-pi 的工具基座、Dynamic Workflow 的 artifact 化思路、KDA 的 candidate / promotion 思路揉在一起，给 LoopX 这类项目提供了很多可借的设计语言：flow tier、freeze、checkpoint、read-only node guard、operator deck、typed subagent output、advisor sidecar、hash-anchored edits、internal resource URL。
- **边界**：它的能力面非常大，短期理解成本和集成成本高；GitHub metadata 上不是 fork，但 `package.json` 大量依赖 `@oh-my-pi/* 16.3.4`，更像 OMH-branded productization / derivative。文档里稳定 built-in practical flow 为空，`humanize-rlcr` 和 `kda-humanize` 仍是 `experimental::`，所以不能把 README 里的完整工具宣称等同于已验证的长程价值交付。
- **风险**：approval 默认 `yolo`，subagents 为避免 UI stall 也 headless `yolo`，虽然父 `task` approval 被视为授权边界，但企业 / 多 repo / 私密 workspace 场景必须重新设计 permission lease、tool policy、workspace scope 和 audit log。advisor 默认只读，但 `WATCHDOG.yml` 可以授予 mutating tools；这很强，也很容易越权。
- **和 LoopX 的关系**：OMH 更像强 executor / workflow runner / local terminal cockpit；LoopX 更应该保留外部 State Kernel / durable ledger / quota / handoff / evidence graph。短期不应把 LoopX 变成 OMH，而是把 OMH 的成熟 primitive 拆出来吸收：`workflow_artifact_v0`、`flow_promotion_evidence_v0`、`node_workspace_access_guard_v0`、`operator_frontier_dashboard_v0`、`hash_anchored_edit_evidence_v0`、`advisor_sidecar_v0`。最理想的组合是：LoopX 管长程目标与跨 agent 状态，OMH 这类 runtime 负责单个 bounded workflow / executor loop。

### 垂域优化 Loop 与证据闭环

#### Kernel Design Agents：把 CUDA kernel 优化变成 evidence-backed candidate loop

> 来源：KDA [README](https://github.com/mit-han-lab/kernel-design-agents/blob/dda6be3cf1baedd3ed9c76511ef02f72243cc14c/README.md#L3-L70)、[agent-flow](https://github.com/mit-han-lab/kernel-design-agents/blob/dda6be3cf1baedd3ed9c76511ef02f72243cc14c/docs/agent-flow.md#L3-L50)、[basic-flow prompt](https://github.com/mit-han-lab/kernel-design-agents/blob/dda6be3cf1baedd3ed9c76511ef02f72243cc14c/prompts/basic-flow.md#L5-L39)、[CLAUDE.md](https://github.com/mit-han-lab/kernel-design-agents/blob/dda6be3cf1baedd3ed9c76511ef02f72243cc14c/CLAUDE.md#L3-L33)、KernelWiki [README](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/README.md#L37-L126) / [SKILL.md](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/SKILL.md#L14-L112)、ncu-report-skill [README](https://github.com/mit-han-lab/ncu-report-skill/blob/1cf238d6b41c79bd35041192506c4d45e765a3f1/README.md#L10-L40) / [SKILL.md](https://github.com/mit-han-lab/ncu-report-skill/blob/1cf238d6b41c79bd35041192506c4d45e765a3f1/SKILL.md#L14-L91)。读取 KDA commit `dda6be3`，整理时间：2026-07-05。

**定位**：Kernel Design Agents（KDA）不是一个完整 CUDA benchmark harness，也不是“让 agent 自动写 kernel”的魔法仓库，而是一个很小的 **agent-centric workflow reference**：面向性能敏感 CUDA kernel 任务，让 coding agent 做调研、实现、验证、测量和迭代。主仓库刻意保持 task-agnostic；真实代码、测试、数据集、benchmark 脚本、私有规则和生成产物都放到独立 task workspace。

核心抽象：

```yaml
kda_contract_v0:
  task_contract:
    objective:
    inputs_outputs:
    correctness_requirements:
    constraints:
    validation_command:
    evaluation_command:
    promotion_criteria:
  workspace_artifacts:
    docs/draft.md: first plan draft
    docs/plan.md: executable plan
    benchmark.csv: measurable result log
    candidates.jsonl: candidate name, parent link, status
    profile/: profiler outputs and report summaries
    runs_or_outputs/: generated artifacts
  loop:
    - inspect workspace and baseline
    - write draft before editing
    - convert draft into executable plan
    - implement one candidate at a time
    - validate correctness
    - measure target metric
    - record evidence
    - promote | revise | reject
  optional_skills:
    KernelWiki: Blackwell/Hopper kernel knowledge retrieval
    ncu_report_skill: Nsight Compute profiling and diagnosis
    humanize: plan generation and implementation loop
```

设计动机：

- **性能优化是实验搜索，不是一次性生成**：kernel 任务天然有 correctness、shape、硬件、编译器、profile、指标噪声和 promotion criteria。KDA 把 agent 从“写一个更快版本”约束成“提出一个 candidate、证明 correctness、测指标、记录证据、决定晋升或淘汰”。
- **把 reusable workflow 和 task workspace 分离**：KDA 主 repo 只放通用流程和 starter prompt，下游工作区拥有私有 evaluator、数据、生成 kernel、benchmark log 和 profile。这个设计避免把一次比赛/私有 harness 固化进通用模板，也让 workflow 可以迁移到 compiler pass、runtime kernel、infra change 等其他性能敏感任务。
- **把 domain knowledge 做成 skill，而不是塞进 prompt**：KernelWiki 是 Blackwell / Hopper kernel 优化知识库，按 `sources -> wiki -> queries` 三层组织，带 confidence、reproducibility、version-sensitive claim 和 upstream source trace；ncu-report-skill 则把 Nsight Compute 工作流拆成 run directory、standalone harness、full/source 两类 profile、Python 解析、六个分析维度、diagnosis playbook 和 evidence-backed report。KDA 的 agent 不是靠长 prompt 背硬件知识，而是在需要时调用可追溯知识库和 profiler 分析器。
- **核心文化是 evidence-before-change**：ncu-report-skill 的黄金规则是 `Profile -> Diagnose -> Plan`，要求不要先猜，不要先改，不要写泛泛建议，而要拿具体 metric、stall hotspot、timeline、rule engine speedup 和 input distribution 来支撑判断。这正是 agent 做底层工程时最容易缺失的纪律。

评价：

- **强项**：KDA 很小，但抓住了 agent 做 hard engineering 的关键：外部世界有可测指标时，agent 应该被设计成实验 runner，而不是聊天式建议器。`candidate ledger + benchmark/profile evidence + promotion rule` 比“多轮自我反思”更接近工程真实闭环。
- **边界**：它目前仍是早期流程原型，主 repo 几乎没有 executor / scheduler / typed state / benchmark adapter / parallel search / budget control。是否有效高度依赖下游 workspace、GPU 环境、evaluator 质量、skill 是否被正确调用，以及人类是否能及时修正错误方向。它更像 runbook + prompt + skill bundle，不是 autonomous kernel-search system。
- **和 Humanize / Flowtrace / LoopX 的差异**：Humanize 负责单个 coding loop 的 plan/review/exit gate；Flowtrace 保存方法图和证据；LoopX 管多目标长程状态；KDA 则是一个具体垂直场景里的 performance candidate loop。它的通用价值在于把“候选实现如何晋升”说清楚，而不是发明新 agent runtime。

对 LoopX / Agent Harness 的启发：KDA 可以抽象成 `performance_candidate_loop_v0`：`task_contract -> baseline -> candidate -> validation_result -> eval_metric -> profile_evidence -> promotion_decision`。如果做 AI infra 开源贡献、LLM serving benchmark、agent runtime profiling，应该借 KDA 的思想：每个 agent 改动都必须有 candidate parent、可复现命令、指标表、profile/trace evidence 和明确的 promote/reject reason；否则长程 agent 只是在堆实现，没有形成可学习的实验历史。

#### GLM Infra Agent：把端到端指标拆成可归因的 Dense Feedback 闭环

> 来源：Z.ai 官方 [Toward Recursive Self-Improvement: How GLM Built Its Own Inference Infrastructure](https://z.ai/blog/glm-built-its-inference-infrastructure)（2026-09，一手原文）；中文二手整理：[智猩猩AI](https://mp.weixin.qq.com/s/79RNnZqgR4fth-wCtkHc6Q)。系统侧数据见 [LLM-MLSys.md - GLM-5.3-Flash](./LLM-MLSys.md#glm-53-flash-ox-alpha成本前沿架构与国芯推理)。整理时间：2026-09-17。

这是上面 KDA 那条 `performance_candidate_loop_v0` 在生产规模上的一次实证：GLM-5.3-Flash 在 10 万+ 国产加速器集群上从零搭推理服务，把一个原本「由工程师经验串起来」的诊断过程，变成 agent 能连续执行的工程闭环。**差异不在 agent 会不会写代码，而在反馈能否归因到具体原因。**

问题定义（官方原文的实质）：代码库只是静态上下文；数值不一致、性能回归、没打中优化目标，通常来自 kernel 实现 / 并行策略 / 通信行为 / 内存管理 / 服务编排的多层动态交互。「精度测试失败」「TTFT 上升 30%」「输出吞吐下降 20%」这类端到端结果只能说明变差了，不能说明是哪一层、为什么当前假设错、下一步该测什么。

Dense feedback 的三条判据（「dense」不是多喂日志）：

- **可归因**：反馈尽量绑定到具体的启动参数、代码变更、kernel、输入条件、线程、执行区间或代码路径，用于缩小问题范围。例：不说「某融合优化后精度下降」，而是给出特定请求在改动前后的输出差异，让 agent 能构造最小复现。
- **可验证**：agent 提出假设 / 改动 / 受控实验后，都有匹配的验证手段——kernel 测试或本地 microbenchmark 能回答的问题，不必每次都全量部署 + 端到端压测；更短的验证周期让 agent 及时纠偏。
- **可判定**：正确与否、性能是否提升，由参考实现、测试结果与可比实验指标决定。运行时信号只能提示可能原因，**相关性本身不能确立根因**，仍需受控实验验证某条具体路径上的改动是否产生预期效果。

三层反馈对应三个问题：**正确性**（算得对不对）/ **系统行为**（时间花在哪）/ **性能**（哪种方案更好、在什么条件下更好）；接入的观测包括正确性测试、运行日志、执行 trace、runtime 事件、microbenchmark 与端到端指标。分工上，**本地验证负责早期淘汰错误或无效改动、挑出值得继续的方向，端到端验证负责确认本地收益能否转化为真实服务提升**——两者角色不同，不能互相替代。

角色分工（这一节最像「harness 设计说明书」的部分）：工程师定义优化目标与系统边界、构建 agent 可直接使用的反馈环境、审查涉及系统架构 / 异步并发 / 生产风险的关键改动；agent 负责提假设、改代码、跑实验，再按反馈保留 / 修正 / 拒绝当前方案；正确性、稳定性与端到端性能共同构成最终验收标准。

三个 case（分别对应「算得对」「为什么不够快」「怎么更快」）：

- **KDA Context Parallelism（正确性）**：先把「并行策略 → kernel 实现」的映射建出来（某种并行配置涉及哪些 kernel、输入如何切分、哪些计算路径需要与未切分实现对比），再按容差对比并行 / 未切分路径的数值结果。CP 与非 CP 结果出现差异后，定位到分片状态合并路径：`M = tl.dot(M_chunk, M)`、`S_next = tl.dot(M, S) + H` 中 `tl.dot` 在输入为 FP32 时仍默认走 TF32，长上下文下误差在状态合并与更新中累积；把相关算子显式设为 `input_precision="tf32x3"`（三次 TF32 Tensor Core 运算换更高精度）修复，补丁已合并进 [Flash Linear Attention PR #1180](https://github.com/fla-org/flash-linear-attention/pull/1180)。
- **KV Transfer（系统行为）**：工程师先定义场景（Prefill alone / Prefill + KV Transfer / Decode alone）与验收标准（同负载下 Prefill + KV Transfer 与 Prefill-only 的差距不得超过 5%），实测部分场景超过 20%。Timeline 显示 Python 侧 KV Transfer 从未与 DeepEP 的 dispatch / combine 区间重叠；继续追到 Python/C++ 边界发现，DeepEP v1.2.1 在该节点内路径未显式释放 GIL，且 dispatch 需要接收 token 数时 CPU 在等 GPU 返回（同版本另一条路径已显式释放 GIL 并带注释说明是为了不阻塞其他线程的 KV Transfer）。在相关 C++ 执行区间释放 GIL 后，差距降到 1% 以内。
- **KDA Decode Kernel（性能）**：kernel 优化必须在推理引擎的真实执行环境里评估——给某个 kernel 更多资源可能缩短它自己、却挤掉 KV Transfer 从而拖慢整条流水线。Agent 从 SGLang、Flash Linear Attention、DeepGEMM 等已有 kernel（跨代码库、语言、硬件平台）中提炼「优化骨架」，包含适用条件、变换方式、资源约束与验证证据。Figure 4 的轨迹：引入 ReplaySSM（以算力换显存）先把 kernel 时间推高（v0→v1）；division 优化把 v1 时间降低 9.6%；随后在「计算是主要瓶颈」的反馈下发现原实现沿 V 维切分，导致同一份 FP32 归一化与 gate 计算被重复执行 4 次，于是把多个 tile 合并进一个 thread block、中间结果留在寄存器，并用 warp 级 reduction 取代重复计算——牺牲部分并行度但消除重复计算，相对 v2 提速 1.71×。
- 闭环：验证过的改动与其适用条件回流进骨架库，下一轮基建优化因此更省力。官方自述的落点是「模型参与优化自己的推理系统」，并明确 `We have not yet reached recursive self-improvement.`——目标设定、反馈环境构建与高风险改动审查仍由人负责。

对 Agent Harness / LoopX 的启发：

- **把「反馈是否可归因」当成 agent 能力的前置条件**：同一个模型，接端到端分数只能慢收敛且容易乱猜，接分层可验证反馈才有稳定实验闭环。这与 [KDA 的 `performance_candidate_loop_v0`](#kernel-design-agents把-cuda-kernel-优化变成-evidence-backed-candidate-loop)、[降智复盘](#claude-code-降智复盘agent-工程层退化监控) 的 failure 分桶互补：一个解决「候选如何晋升」，一个解决「退化的哪一层」，本条解决「多层动态交互中如何定位到可验证的具体原因」。
- **反馈环境本身是资产，需要写清判据边界**：明确「哪类观测能支撑什么判断、它的极限在哪、哪些结论必须再做实验」。原文的反例很具体——大量无结构日志会淹没关键信号，覆盖不全的 profiling 会导致错误归因，microbenchmark 里成立的优化未必转化为端到端收益。
- **人机分工要写进流程而不是口号**：人定义目标 / 约束 / 反馈环境 + 审查关键改动（系统架构、异步并发、生产风险），agent 负责假设 → 改动 → 实验 → 按反馈保留 / 修正 / 拒绝。值得注意的是本条里**没有**把「反馈环境怎么建」交给 agent 自己决定。
- **RSI 的 claim boundary 要标清楚**：官方原文只承认出现了最小闭环，并给出更硬的背景（2025-10 起做网络安全能力研究与可信访问计划、GLM-4.7 之前内部用自家模型写代码还带「义务感」）。唐杰在 X 上更进一步，认为基于真实基建任务构建的分层可验证反馈环境本身可能成为训练下一代模型的环境——那是**推论**，不是本项目的已验证结论，引用时要分开。

#### Novix：专家判断、失败资产与协同进化式 RSI

> 来源：机器之心[《全球竞逐RSI，这支华人团队已跑通规模化闭环》](https://mp.weixin.qq.com/s/iLtJ8g3xwawKfnoShFBIFg)（2026-10-09）；[Novix 官网](https://novix.science/)用于核对科研 Agent 产品定位。以下机制与成绩来自报道，未独立复现实验，也未核验全部图片与动态演示。

Novix 将专家的采用、否决、纠偏与评价标准（rubrics）接入持续探索：Agent 提出方向、运行实验、验证结果；专家判断什么值得继续、什么证据足够、哪些目标需要改变。反馈不仅修正当前答案，还应改变下一轮的目标、任务分解、工具选择和验证方式。报道将其称为 Co-Evolutionary RSI；需要区分“在一次任务中优化结果”和“跨轮提升系统自身能力”。

- **专家 taste 是可演化的决策条件**：新证据可以改变专家判断，专家的新判断再改变探索路径。它不只是静态偏好或奖励标签；应保留一次采用 / 否决针对的候选、理由、评价标准版本及后续效果，才能判断反馈是否真正进入下一轮。
- **失败资产与成功产物共存**：材料、目标、评价标准、工具调用、中间产物、失败路径和策略修改原因留在同一工作空间。失败用于约束下一次尝试，并暴露工具、环境、评估器和模型的缺口；不能只保存最终摘要、删除被否决的路径。
- **验证必须对齐任务效用**：训练 loss、预测误差等代理指标改善，可能与最终决策效果相反。停止、回退、重选方向是有效进展，前提是依据稳定的任务评测，而非为了维持执行而不断修改标准。

| 报道中的任务 | 结果与条件（未独立复现） | 可复用的判断 |
| --- | --- | --- |
| 模型后训练 | SynLogic 固定 135 题，Qwen2.5-7B 准确率 8.89% → 37.78%；ScienceWorld 30 项任务，Qwen2.5-7B-Instruct 平均分 11.2667 → 35.6333。后续 RL loss 下降，但任务探针 38.7 → 21.1，否决更新并回退较优模型 | 比较检查点时以真实任务表现为准；收益必须连同评测范围、失败更新和选择依据保留 |
| 八座水坝的耦合控制 | 约 3.57 小时、578 次工具调用；纠正传播时距 44 → 16 小时，并因预测误差与调度收益脱钩而修改优化目标。16 个不可见测试周得分 0.719264，较专家参考方案高 6.50%，控制指令通过约束检查 | 检验预测能否改善下游决策，交付受约束的可执行控制器；代理指标不能代替整体目标 |
| 钢材循环响应 | 从已有拉伸 / 循环试验提出本构假设、修改实现、标定参数；60 个不可见加载历程得分 0.620034，专家参考为 0.310910，所有实例返回有效结果 | 分开检查结果有效性与未知条件下的泛化，保留测试隔离、参考解和指标定义 |

报道还声称训练数据、失败路径、日志与评测结果回流，用于改进 Novix 的分解、工具、harness 和模型；但当前材料没有提供足以复核这条跨轮因果链的版本对照、消融和完整评测协议。任务成绩、用户规模及“规模化 RSI”均保留来源归属；不能由一次模型训练或控制器优化成功直接推出通用递归自我改进已成立。

与上节 [GLM Infra Agent](#glm-infra-agent把端到端指标拆成可归因的-dense-feedback-闭环) 对照：GLM 强调分层反馈帮助定位工程原因；Novix 强调专家判断影响探索方向。通用框架可记为 `目标与标准 → 候选 / 实验 → 任务评测 → 采用、否决或回退 → 版本化经验 → 下一轮`。验收应分别证明当前任务产物有效、反馈改变了后续行为、系统改进在独立任务上仍成立；三层证据不能互相替代。

### 长程运行时与控制面原语

#### 长程 Agent 执行网关：百万并发沙箱、无损恢复与前缀亲和路由

> 参考架构笔记（2026-12-06）。面向单任务持续数小时、高并发隔离执行、弱网断连与滚动发布常态化的长程 Agent 生产系统设计。相关底层原语见 [租约、Fencing 与幂等回执](./Distributed-Systems.md#租约fencing-与幂等回执)、[热前缀遇到满载实例时怎样改投](./Distributed-Systems.md#热前缀遇到满载实例时怎样改投)、[RadixAttention 前缀树](./LLM-MLSys.md#pagedattention-的块表与-radixattention-的前缀树) 与 [快照保留范围](./操作系统.md#快照保留哪些状态)。

##### 1. 先算容量账：为什么“百万并发沙箱”本质是稀疏活跃调度

设计百万并发长程 Agent 网关的第一个误区，是把“100 万并发会话/沙箱”当成“100 万个满载常驻 CPU 的容器”。长程 Agent 的真实时间分布极度稀疏：一个持续 4 小时的任务，90%–98% 的时间在等待 LLM 首字与生成、外部 API/CI 回执或人工审批，真正消耗沙箱 CPU 执行命令的时间往往不到 5%。因此架构前提是把**逻辑会话数**、**持久工作区数**与**热计算槽（Active Compute Slot）**彻底拆开。

按量级估算核心资源边界（用于决定存储、网络与计算拓扑）：

| 维度 | 100 万并发会话下的量级估算 | 直接决定的架构约束 |
| --- | --- | --- |
| **客户端长连接（SSE/WS）** | 单连接内核 Socket + TLS + 应用缓冲约 25–40 KB；100 万连接总内存约 25–40 GB，单台 64G 无状态网关可稳承 5–10 万连接 | 仅需 15–30 台无状态 Edge Gateway；网关禁止持有任务执行状态，滚动重启靠 Full Jitter 重连削峰 |
| **高频事件写入（Token/状态流）** | 假设活跃占比 10%（10 万活跃会话）、每会话每秒产生 2–5 条事件帧，写吞吐即达 20–50 万条/秒 | **绝不能把流式 Token 与执行日志直接写进单库关系型数据库（PG）**；必须分流：控制面低频状态迁移走分区事务库，高频事件流走分区追加日志（Kafka/Pulsar/LSM Log）+ 热缓存 + 对象存储归档 |
| **沙箱内存与计算槽** | 若 100 万个 2GB 沙箱全部常驻内存需 2 PB RAM（不可承受）；按 5% 瞬时活跃算，热计算槽仅约 5 万个（~100 TB RAM） | 必须实现 **Cold / Warm Pool / Active / Hibernated** 四态调度：等待 LLM 或人工审批超过阈值（如 30–60s）即触发内存/磁盘快照休眠，工作区留 CoW 块存储或对象存储，热计算槽按租户配额复用 |
| **模型 Token 与 KV 成本** | 单长程会话 50–200 轮、每轮前缀 30K–100K tokens；Prefix Cache 命中率从 20% 提到 85% 可降 60%–80% 的 Prefill 成本与 TTFT | 必须同时约束**客户端前缀不变性**与**网关 KV-Aware 亲和路由**，单靠服务端负载均衡救不了被 Prompt 破坏的缓存 |

##### 2. 四面正交架构：把连接、推理循环、副作用执行与事实存储彻底拆开

```text
User CLI / Web / Bot (SSE / WebSocket, 凭 seq_id 断线续传)
        │  TLS / Auth / Tenant Quota / 入口限流
        ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ 1. Edge Gateway（无状态接入与流式代理）                                    │
│    • 维护客户端长连接、反代零缓冲透传、重连游标追平 + 实时流无缝切流         │
│    • LLM Proxy：BYOK/Vault 凭据注入（绝不进沙箱）、KV-Aware 亲和路由       │
└──────────────────┬───────────────────────────────────┬──────────────────┘
                   │ 唤醒 / 投递用户输入                │ KV-Aware / Bounded-Load 路由
                   ▼                                   ▼
┌────────────────────────────────────┐   ┌────────────────────────────────┐
│ 2. Orchestrator / Agent-Loop Pool  │   │ LLM Serving Fleet (MaaS / 自建) │
│    （无状态、可随时 SIGKILL 的       │   │ Radix KV Cache / PD 分离池      │
│     Leased Worker，仅持短期租约）   │   └────────────────────────────────┘
└─────────┬─────────────────┬────────┘
          │ 写事务/意图      │ 派发工具（commit / poll / cancel）
          ▼                 ▼
┌───────────────────┐   ┌─────────────────────────────────────────────────┐
│ 3. Durable Fabric │   │ 4. Effect & Sandbox Plane（副作用代理 + 隔离执行） │
│ • Authority Store │   │ • Stateful Tool Service：幂等去重、外部对账、凭据  │
│   (分区 PG/KV：    │   │   边界（凭证只在执行代理侧注入，不暴露给沙箱）    │
│   lease/epoch/    │   │ • Sandbox Scheduler：Warm Pool / 并发槽 / 休眠唤醒│
│   semantic state/ │   │   ├── Cloud Sandbox（Firecracker/Kata + CoW 盘）  │
│   effect intent)  │   │   └── Self-Hosted BYOC Worker（反向长连接 Pull）  │
│ • Append-Only     │   └─────────────────────────────────────────────────┘
│   Event Log       │
│   (分区日志+冷归档)│
└───────────────────┘
```

架构划界的三条硬规则：

1. **写路径先后顺序（WAL 先行）**：Orchestrator 发出任何外部写动作或对外投递事件前，必须先在 `Authority Store` 的同一本地事务中完成「校验当前 `epoch` + 写入 `EffectIntent` / 状态迁移 + 插入 Outbox 记录」。绝不能先调外部 API 再补写数据库，否则进程在两者之间 OOM 会留下无账可查的幽灵副作用。
2. **三类状态分权保存，用联合检查点关联而非塞进同一张表**：
   - **Session Event State（不可变事实流）**：按 `(session_id, seq_id)` 严格单调递增的只追加事件日志，支撑前端重连、轨迹审计与可回放调试。
   - **Semantic / Control State（结构化权威状态）**：目标、步骤、待批闸门、当前 `epoch` 租约、已确认证据引用、压缩基线版本号（`compaction_epoch`）与 `EffectIntent` 账本，保存于支持 CAS / 强一致事务的分区存储。
   - **Sandbox / Workspace State（执行现场）**：文件系统增量层（CoW overlay / snapshot ID）、进程句柄、环境能力清单（`capability_manifest`）与挂载卷元数据。三者通过显式 `(session_id, state_rev, snapshot_id)` 关联，允许独立休眠、迁移或同点分叉。
3. **凭据物理隔离**：用户的 BYOK API Key、GitHub Token、云厂商 AK/SK 与业务数据库密钥只能停留在 Edge Gateway（LLM Proxy）或可信的 Tool Service 代理层，按最小权限短时票据（STS）单次签发；不可信的沙箱容器内部禁止挂载宿主或租户长期凭据。

##### 3. 故障恢复的三条正交不变量：`seq_id`、`epoch` 与 `op_id`

长程系统里最常见的设计漏洞，是试图用同一个 ID 同时解决“前端漏消息”“旧 Worker 脑裂”和“外部接口重复扣费”。这三件事属于三个独立边界，必须使用三个正交编号：

| 编号与维度 | 回答的唯一问题 | 写入与校验方 | 典型故障与严格恢复协议 |
| --- | --- | --- | --- |
| **`seq_id`**（客户端交付序） | 客户端已经看到了会话事件流的哪一帧？ | Event Log 单写者按会话单调分配；Edge Gateway 负责补发 | **断网 / 网关重启**：客户端按 Full Jitter 重连并携带 `Last-Event-ID: seq_id`。网关须先**建立新实时订阅并暂存到内存缓冲**，再从持久日志补发 `(after_seq, high_watermark]`，最后按 `seq_id` 去重切换至实时流——切忌“先读完历史再建订阅”，否则空窗期到达的新事件会永久丢失。 |
| **`epoch`**（执行权世代 / Fencing Token） | 此刻谁拥有推进状态机与操作沙箱的合法写权？ | Control Plane 租约服务单调递增颁布；**Authority Store 与 Tool/Sandbox 下游端共同强校验** | **旧 Worker GC STW 暂停或网络分区后复活**：新 Worker 抢占租约拿到 `epoch=8`。旧 Worker 持 `epoch=7` 醒来试图提交结果或向沙箱发命令——不仅 Authority Store 用条件更新 `WHERE session_id=? AND epoch=7` 拒写，**Tool Service 与 Sandbox Daemon 也必须校验 `req.epoch >= last_seen_epoch`**，防止僵尸 Worker 绕过控制面污染工作区文件或触发额外外部调用。 |
| **`op_id`**（业务操作幂等键） | 这次外部写动作是同一笔业务意图，还是新意图？ | Orchestrator 在调用前预先落账生成确定性 `(op_id, payload_hash)`；Tool Service 与外部 Provider 消费 | **请求已发但回执前崩溃**：禁止盲目生成新 `op_id` 重试。接管者回读 `EffectIntent` 进入四态对账状态机（见下）。 |

**外部副作用的四态对账状态机（Effect Reconciliation）**：

```text
INTENT_RECORDED ──(派发前落账)──► DISPATCHED_UNKNOWN ──(查询/回调对账)──► COMMITTED（补记原回执）
       │                                  │                                   │
       └──(确认未发出)──► 重用原 op_id 派发  ├──(对账确认未生效)──► 重用原 op_id 重试
                                          ├──(外部明确 4xx 终态失败)──► FAILED_TERMINAL
                                          └──(外部既不支持幂等键也不可查)──► HOLD_FOR_AUDIT（绝不盲重试）
```

同时区分三类外部工具的语义边界：
- **只读或天然幂等操作**（读文件、查询状态、`PUT` 覆盖对象）：超时后校验 `epoch` 仍有效即可安全重试。
- **支持 `Idempotency-Key` 的外部写操作**（建 PR、扣额度、发消息）：Tool Service 必须同时校验 `payload_hash`（防止同键异参误复用），并维护本地状态表将「提交（`commit`）、轮询（`poll`）、取结果（`get`）、取消（`cancel`）」拆为异步长任务原语，避免长命令占死 HTTP/gRPC 连接。
- **非幂等且无查询接口的外部写操作**（无去重键的第三方 Webhook、裸 Shell 外发写）：崩溃落入 `DISPATCHED_UNKNOWN` 时必须 fail-closed 停在人工或策略审计门控，禁止框架自动重放。

##### 4. 沙箱百万级调度、多宿主接入与能力漂移感知

1. **沙箱四态生命周期（2×2 正交划分）与并发槽隔离**：
   为什么不多不少正好是 `Cold / Warm / Active / Paused（Hibernated）` 四个状态？因为沙箱调度由两个独立维度正交切分——**是否占用宿主机热计算资源（CPU / 物理 RAM）** × **是否绑定具体任务的私有现场（代码改动、进程、内存脏页）**：

   | | **无私有状态（通用模板，跨任务可互换）** | **已绑定任务私有状态（有工作区/进程现场）** |
   | --- | --- | --- |
   | **不占热计算槽（低成本）** | **`Cold`（冷态）**：仅镜像与模板元数据，成本近 0，冷启动最慢（秒–十秒级） | **`Paused / Hibernated`（暂停/休眠态）**：vCPU、内存与磁盘增量落快照/CoW 盘，**释放 CPU & RAM**，保留现场，唤醒 ~50–130ms |
   | **占用热计算槽（快响应）** | **`Warm`（预热池）**：按高频镜像提前拉起、未绑定租户数据的空白微虚机，新任务毫秒级认领 | **`Active`（活跃态）**：挂载任务 CoW 盘正在执行命令，真实消耗宿主机 CPU 与 RAM 计算槽 |

   - **四态缺一不可且不能合并**：去掉 `Warm` 会把镜像拉取与内核启动放回关键路径引发冷启动风暴；去掉 `Paused` 则在 90%–98% 等待模型/审批期间面临“常驻破产（百万 × 2GB = 2PB）”或“销毁丢现场”的两难；`Warm`（无主公共池、按水位补货）与 `Paused`（有主私密快照、需租户隔离与版本回收）职责完全不同，不可合并。
   - **兼顾长程休眠与 RL 分叉**：`Cold → Warm → Active` 吃掉冷启动延迟，`Active ↔ Paused` 吃掉长程等待超卖；在 `Paused`（或检查点）上 `1 → G` CoW 扇出多个 `Active` 子分支，则把异步 Agentic RL 的 GRPO 组内同起点分叉与终态独立评分沙箱统一进了同一套状态机（见 [异步 Agentic RL 系统闭环](./Reinforcement-Learning.md#异步-agentic-rl-端到端系统闭环环境验证与-10-拐点)）。
   - **并发槽（Compute Slot）配额必须与活跃会话数解耦**：一个租户可以同时挂起 5,000 个等待人工/CI 的长程会话，但只占用 50 个活跃沙箱计算槽；唤醒时按优先级从租户槽池借用，超额则排队或抢占低优后台任务将其休眠。
2. **托管沙箱（Cloud Sandbox）与企业自托管（Self-Hosted / BYOC）统一抽象**：
   - Cloud Sandbox 由平台直接调度 Firecracker/Kata + 懒加载块设备（如 OverlayBD / FUSE / CoW snapshot）支撑极速分叉与休眠。
   - Self-Hosted Sandbox 位于企业私网/VPC 内，网关不能反向直连；必须由企业侧 Worker 通过**出向长连接（gRPC / WebSocket Pull）**领取加密任务帧、上报心跳与增量输出，并通过隔离的 `ToolEnv SDK` 屏蔽底层宿主差异。
3. **长程恢复的环境与能力漂移契约（Capability Negotiation）**：
   - 任务跨数小时从休眠唤醒或迁移到新沙箱后，宿主可能已升级依赖、吊销某个 MCP 工具权限或更换网络出口。
   - 恢复前由 Sandbox Daemon 上报结构化 `env_fingerprint` 与 `capability_manifest`（工具集版本、可用网络域、工作区 `git/fs digest`）；一旦与挂起前不一致，控制面将其作为显式 `environment_changed` 事件写入会话流并通知模型，避免模型沿用过期的环境假设盲目报错。

##### 5. Prefix Cache 端到端契约与 KV-Aware 路由

高 Prefix Cache 命中率不是网关单方面加一层一致性哈希就能得到的，而是**协议层 + 路由层 + 推理引擎层**的三方协同：

1. **上游上下文构造的三条稳定性铁律**：
   - **不可变前缀头**：System Prompt、安全策略与 Tool Schema 必须按稳定字典序序列化并冻结在头部；动态信息（当前时间戳、随机 trace ID、临时余额、动态检索记忆）一律放到尾部最新消息块，禁止插入头部导致整段 KV 失效。
   - **历史只追加（Append-Only Delta）**：工作集变更、工具输出与状态回执只做尾部追加，禁止原地修改或重排历史消息。
   - **显式压缩纪元（`Compaction Epoch`）**：仅在上下文触及窗口水位阈值时做一次原子摘要换基线，避免每轮滑动窗口微调把 Radix Tree 前缀打成碎片。
2. **路由层的 KV-Aware 有界负载一致性哈希（Bounded-Load Consistent Hashing）**：
   - 以 `(tenant_id, model_id, prefix_key)`（通常为稳定前缀哈希或 `session_id`）映射到一致性哈希环，保证同一会话多轮推理亲和到持有热 Radix KV 块的推理实例或共享 KV 池（如 PD 分离架构中的分布式 DRAM/SSD KV Pool）。
   - 单纯按“连接数”算容量会严重失真（一个 100K Prefill 请求与一个 2K Decode 请求的资源消耗差 50 倍）；节点负载指标 $L_i$ 应综合 **in-flight tokens / KV block 占用率 / 排队等待时间**，容量上界设为：
     $$L_{\max} = \lceil c \cdot \bar{L} \rceil \quad (c \in [1.15,\, 1.35])$$
   - 当首选节点超过 $L_{\max}$ 或处于熔断/驱逐告警状态时，顺时针溢出到次选节点（或优先路由至同机架共享 KV 池节点），在「高前缀命中率」与「防止热点会话打爆单机排队尾延迟」之间取得有界权衡。

##### SSE 流式交付与网关滚动重启

假设浏览器正在看 Agent 跑测试，最后确认处理到事件 41。Worker 把后续进展写入持久日志，网关 A 订阅日志，通过反向代理 Nginx 把事件逐条发给浏览器。后台任务可以比这条 HTTP 连接活得更久；换网关时，浏览器只需要续订同一条任务流。

**正常运行时，为什么页面会突然跳出好几条进度？** SSE 用一个持续打开的 HTTP 响应发送多个事件，每个事件用空行收尾。若网关已产生事件 42、43、44，但中间一跳一直攒着响应字节，浏览器就可能等上一段时间才同时显示三条。网关应在完整事件后及时 flush；Nginx 可在 SSE 路径的 `location` 配置 `proxy_buffering off;`，也可由上游在该响应中发送 HTTP 头 `X-Accel-Buffering: no`（前提是 Nginx 接受此头）。多层 Ingress、负载均衡器或 CDN 各有自己的转发行为，应逐跳检查。验证时让测试端每秒发一条带序号的事件，用 `curl -N` 分别走直连和公网入口，对照到达间隔。[Nginx 响应缓冲](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_buffering) · [SSE 的事件分帧](./Computer-Networking-Lecture-CS144-Stanford.md#sse-的协议语义)

**网关 A 要重启时，存量连接如何接到 B？** 假设 B 已就绪，A 有 30 秒终止宽限期。下面的时间用于说明操作顺序。

| 时刻 | 网关与客户端的动作 |
| --- | --- |
| 第 0 秒，开始摘流（drain） | 将 A 从新订阅的可用后端中摘除，入口把新订阅送到 B。摘流规则传播需要时间，A 同时停止接纳新订阅，并继续服务原有连接。 |
| 宽限期内，仍有连接 | A 可在第 20 秒给剩余订阅发送应用自定义的 `reconnect_hint`，附退避窗口，及时 flush，为通知留出送达时间。原连接继续绑定 A，迁移需要客户端重新建立订阅。 |
| 宽限期结束，A 退出 | 慢客户端可能没收到提示，进程也可能提前崩溃。客户端走断线重连路径，向同一入口订阅原任务。若最后确认的是 41，B 从持久日志补 42 起的事件，再接上实时流。重复到达的事件按会话和序号去重。 |

提示是尽力送达的控制消息，应在**终止期限之前**发出，不推进业务事件的确认游标。后台任务的寿命由执行器管理，订阅迁移无需重跑测试。[Kubernetes 的 Pod 终止流程](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination) · [断点重放与实时流衔接](./Software-Engineering.md#从断点重放并接回实时流)

**为什么还要抖动？** 假设一万个客户端同时断线，都固定等 4 秒再连，第 4 秒仍会同时冲向 B。客户端自行管理重试时，可以用 Full Jitter：连续失败使等待窗口指数增大，每个客户端每次都在窗口内独立抽一个等待时间。第 $n$ 次重试从 $n=0$ 开始：

$$
W_n=\min(\mathrm{cap},\mathrm{base}\cdot 2^n),\qquad D_n\sim\mathrm{Uniform}(0,W_n).
$$

例如 base 为 500 ms、cap 为 8 秒，第 4 次尝试重连时窗口为 4 秒。若这一万个客户端都在该窗口尝试一次，平均约每秒 2,500 次，实际峰值仍会波动。退避决定**何时连**，业务游标决定**从哪条接着读**。[AWS 的 Full Jitter 分析](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)

浏览器原生 `EventSource` 在可重试断线后会自动重连，识别 SSE 的 `retry:`（毫秒）和 `id:`，同一实例重连时可带回 `Last-Event-ID`。`reconnect_hint` 只是自定义事件名，客户端要注册监听并处理，才能按约定错峰迁移。若应用接管重连，就关闭旧订阅、保存游标，用约定的 `after_seq` 建立新订阅，避免自动重连和手写定时器同时开流。[WHATWG EventSource 规范](https://html.spec.whatwg.org/multipage/server-sent-events.html#the-eventsource-interface)

##### 6. 分级背压与 10× 扩展最先击穿的四个拐点

**四级背压防线**：① 入口连接速率与重连风暴保护（Full Jitter + 令牌桶）；② 租户级资源隔离（并发计算槽 + RPM/TPM 双维度令牌桶）；③ 优先级队列与主动降载（前台交互请求最高优，下游推理或沙箱池超水位时优先对后台自主巡检返回 `429 + Retry-After` 或触发低优沙箱强制休眠）；④ 下游 LLM 与外部工具三态熔断 + 基于延迟梯度的自适应并发控制（Little's Law $L = \lambda W$），防止慢依赖拖垮全网关协程与内存。

**流量或并发再涨 10×（千万会话 / 百万活跃）时，最先击穿的四处瓶颈与演进路径**：

| 最先击穿的层 | 失效表象 | 根因与演进解法 |
| --- | --- | --- |
| **1. 单库关系型控制面（PG）** | 连接池打满、WAL 写放大、热表 VACUUM 追不上导致提交 P99 飙升 | 按 `session_id` 哈希水平分片（Sharded PG / TiDB / Spanner）；将高频事件流与低频控制状态彻底物理拆库，热事件进分区 Log、完结会话压缩归档至对象存储 |
| **2. 租约与沙箱心跳风暴** | 百万并发下每 5s 一次心跳 = 20 万次/秒写库，控制面 CPU 全花在续租上 | 活跃会话才维持租约心跳，挂起/等待态交由事件总线唤醒（零心跳）；活跃心跳由节点级 Agent 批量聚合上报（Node-level lease multiplexing），而非单沙箱直打控制面 |
| **3. 沙箱冷启动与镜像/网络池枯竭** | 突发流量下同时拉镜像打爆 Registry 带宽、VPC ENI/IP 耗尽 | 镜像采用内容寻址只读块设备懒加载（eStargz / OverlayBD）+ 宿主机本地 NVMe 缓存；沙箱网络走独立 Overlay / IPv6 或 NAT 出口池复用，不直接消耗云 VPC 有限私有 IP |
| **4. 全局一致路由表震荡** | 推理节点扩缩容或单机抖动触发全网网关同时改投，Prefix Cache 命中率断崖下跌 | 健康探测引入迟滞窗口（Hysteresis）防抖；引入两层亲和（机架/AZ 级共享 KV 池 + 实例级有界负载哈希），使单机故障只影响局部环段且仍可从共享 KV 池零重算热恢复 |

#### 常驻 Agent：短 run、审批续接与消息重试

> William Hu，2026-11-13。[Anthropic《Building always-on agents》](https://claude.com/resources/articles/building-always-on-agents)

常驻的是接收事件、计时和保存状态的服务。模型每收到一批可处理的事件，才开始一次 **run**。例如夜间收到一份 benchmark 回执，Agent 读分、更新进度、判断要不要通知，然后结束 run。**Session** 保存这一串工作用到的消息和工具调用。次日用户回复时，可以开一个新 run 恢复原 session。一个 session 因而可以经历多次唤醒，等待期间模型可以停下来。 [原文运行周期与总图](https://claude.com/resources/articles/building-always-on-agents#how-everything-fits-together)

恢复原 session 会带回历史消息和工具调用。新 session 从系统提示、工具定义、基础记忆和触发事件开始。旧历史压缩后会丢细节，所以把候选版本、正式回执引用、已确认最高分和待办写入独立的任务进度。原文建议每轮加载用户指令、记忆索引和已汇报记录，按需读取详细偏好和任务进度。补查用一次性 **follow-up**，例如今晚 23 点还没回执就查一次。每天 9 点出简报用周期性 **schedule**。两种到期事件都先进入 inbox，由同一个入口调度。 [原文五个部件](https://claude.com/resources/articles/building-always-on-agents#the-core-primitives)

##### 等审批时，停在哪一步

假设正式分数出来了，Agent 想对候选 B 追加一次付费重测。工具调用在执行前进入等待审批，系统保存待执行的调用及其参数、关联的 session 和审批请求，再结束本次 run。审批卡片交给用户界面或由发件箱送出。等待期间 worker 可以领取别的工作。次日用户回复，回答作为 inbox 事件进入系统，worker 开一轮新的 run，按请求 ID 找到同一 session 和原调用。

在这个例子里，批准应当绑定候选 B 的版本、一次重测和预算上限。恢复时检查还在批准范围内，再真正提交。拒绝或条件已变时，按当前结果结束或重新判断。卡片重送或重复点击也应映射到同一审批与重测操作。Claude Code 文档给出的具体实现是 `PreToolUse` 返回 `defer`，调用方收到 `tool_deferred` 和待执行调用，等用户回复后按原 session 恢复，再经过同一个权限钩子。该接口适用于文档列出的非交互、单工具调用场景。 [Claude Code 延后工具调用](https://code.claude.com/docs/en/hooks#defer-a-tool-call-for-later)

##### Inbox 重试处理，Outbox 重试投递

| 故障发生在哪 | 跨夜 benchmark 怎样恢复 |
| --- | --- |
| 评测回执重送，或 worker 处理到一半退出 | 接收端先持久化事件，再快速确认已接收。按来源和事件 ID 去重，每个 inbox 同时只允许一个活跃 worker。worker 每次唤醒从库里领取待处理事件，完成后再标记。若处理前退出或领取超时，后继 worker 可以重新领取同一事件。 |
| 重测请求可能已经成功，worker 却没写下回执 | Inbox 的去重只识别同一输入事件。对外提交还要用稳定的**操作幂等键**，例如这次获批的重测请求 ID，故障后用同一个键查询或重试。若对方既无幂等接口，也无办法查询原请求，先保留结果未知状态并核对，再决定是否重发，避免二次计费。 |
| 已经确认涨分，通知进程退出或消息渠道超时 | 将确认后的分数和一条待发送记录一起提交（同库时可用同一事务），由 dispatcher 读取待发送记录并重试。恢复时继续发**同一条消息**，不用重跑 Agent 或重测。平台已收但本地没记下时，用同一消息 ID 去重或按渠道回执核对。渠道若无法去重，投递重试仍可能产生重复。 |

原文允许一次 run 安静结束、发送更新，或请求输入。比如分数没变可以安静结束。只有简单通知时可以直接调用发送工具，要求失败可恢复或合并通知时再用持久 outbox。表中的领取超时、外部操作幂等和同事务写入是工程落地方式，指南给出了组件分工，具体保证取决于存储、执行和消息渠道支持。测试时分别制造「重测平台已接受、结果未落库」和「消息渠道已接受、发送状态未落库」两种故障，检查重试是否多开一次付费作业或多发一条通知。发送成功也只代表渠道确认，用户是否看到要看单独的已读信号。 [Anthropic 原文](https://claude.com/resources/articles/building-always-on-agents#the-core-primitives) · [Transactional Outbox](./Software-Engineering.md#outbox把业务提交与异步投递绑定)

#### Waiting primitive：yield_time_ms 与 /loop 的设计差异

> 来源：用户整理；Claude Code 官方文档：[Commands](https://code.claude.com/docs/en/commands)、[Run prompts on a schedule](https://code.claude.com/docs/en/scheduled-tasks)，核验时间：2026-06-30。

这组对比的重点不是“谁的 Bash 工具更烂”，而是 **runtime primitive 和产品工作流的边界**。

`yield_time_ms` 这类 shell 执行能力属于底层原语：agent 可以启动长命令，先等待一小段时间返回；如果进程还没结束，就保留 session handle，后续继续 poll 增量输出和退出状态。它适合处理部署、测试、日志 tail、长 benchmark、依赖安装这类“等一会儿再看证据”的任务，agent 不需要临时写 `while sleep ...`、后台进程、临时 log 文件和 head/tail 拼装。

Claude Code 的 `/loop` 属于上层工作流。官方文档把它定位为 session 内重复运行 prompt：可以写 `/loop 5m check if the deployment finished`，也可以省略 interval，让 Claude 每轮根据观察动态选择下一次唤醒时间；它还和 cron task、session scope、7 天过期、后台 session 等产品语义绑定。它解决的是“过一段时间重新唤醒 agent 做判断”，不等价于单次 shell 命令的非阻塞执行。

更准确的判断：

- **底层 wait primitive**：解决一个外部活动如何非阻塞启动、如何拿增量输出、如何判断完成、如何 kill / resume。
- **上层 loop workflow**：解决 agent 何时重新醒来、用什么 prompt 重新检查、是否继续推进当前会话里的任务。
- 二者相关但不等价。工具层越弱，产品层越容易长出 `/loop`、scheduler、cron prompt 这类补偿性抽象；工具层越强，很多等待场景可以自然地落在 process/session primitive 上。

一个好的 agent runtime 至少要有：

```yaml
agent_process_wait_contract_v0:
  command_id:
  start_mode: foreground | background
  initial_yield_ms:
  poll:
    output_mode: incremental | full_log | exit_status
    timeout_ms:
  control:
    write_stdin:
    kill:
    extend_wait:
  evidence_event:
    stdout_ref:
    stderr_ref:
    exit_code:
    observed_at:
  resume_policy: poll_again | schedule_wakeup | ask_user | fail_closed
```

设计结论：等待不是一个小 UX 细节，而是 agent runtime 的核心能力。没有暂停、恢复、轮询、增量输出和证据事件，长任务就会退化成 prompt 层自我催眠；有了这些 primitive，`/loop` 这类上层工作流才能专注于“何时重新判断”，而不是替工具层补洞。

#### 语音 Agent runtime：把 conversation presence 与 durable work 解耦

> 源码样本：[`QwenAudio/qwen-audio-agent`](https://github.com/QwenAudio/qwen-audio-agent)，读取 commit `ea29524`、版本 `1.1.1`。主要依据：[产品与三层架构](https://github.com/QwenAudio/qwen-audio-agent/blob/ea29524b61cb9e909c3f200cd4229f78db4735c7/docs/architecture.md#L5-L138)、[Realtime 六个窄工具](https://github.com/QwenAudio/qwen-audio-agent/blob/ea29524b61cb9e909c3f200cd4229f78db4735c7/server/src/voice/frontend-tools.mjs#L6-L160)、[非阻塞 Work 提交](https://github.com/QwenAudio/qwen-audio-agent/blob/ea29524b61cb9e909c3f200cd4229f78db4735c7/server/src/voice/tools/tool-call-handler.mjs#L138-L184)、[Work 状态机与 scheduler lane](https://github.com/QwenAudio/qwen-audio-agent/blob/ea29524b61cb9e909c3f200cd4229f78db4735c7/server/src/task/task-manager.mjs#L247-L446)、[持久 Coordinator Session](https://github.com/QwenAudio/qwen-audio-agent/blob/ea29524b61cb9e909c3f200cd4229f78db4735c7/server/src/agent/acp-backend-adapter.mjs#L270-L329)、[异步 Project Session](https://github.com/QwenAudio/qwen-audio-agent/blob/ea29524b61cb9e909c3f200cd4229f78db4735c7/server/src/agent/acp-backend-adapter.mjs#L786-L930)、[委托完成与最终整理](https://github.com/QwenAudio/qwen-audio-agent/blob/ea29524b61cb9e909c3f200cd4229f78db4735c7/server/src/agent/acp-backend-adapter.mjs#L1241-L1295)、[结果 claim / ack / retry](https://github.com/QwenAudio/qwen-audio-agent/blob/ea29524b61cb9e909c3f200cd4229f78db4735c7/server/src/voice/announcement/announcement-manager.mjs#L235-L340)、[语音打断与 turn correlation](https://github.com/QwenAudio/qwen-audio-agent/blob/ea29524b61cb9e909c3f200cd4229f78db4735c7/server/src/voice/realtime-gateway.mjs#L719-L825)。

`qwen-audio-agent` 不是 Qwen Audio 模型仓库，也不是新的通用 Agent loop。它是一个 **voice channel runtime + backend Agent bridge**：Qwen Audio Realtime 维持低延迟双工对话，Gateway 把需要搜索、文件、代码、应用或长时间处理的请求转成后台 Work，再通过 ACP 交给 Codex、Claude Code、OpenCode、OpenClaw、Kimi 等现有 Agent。

它抓住了语音 Agent 的核心矛盾：**conversation presence 追求低延迟、可打断和持续回应；durable work 追求工具权限、长时间执行、恢复和可靠交付。** 二者若共享一个同步 turn，用户要么等工具跑完才能继续说话，要么一打断就把长任务一起取消。更合理的建模是三个时间尺度：

| 时间尺度 | 主要对象 | 目标 |
|---|---|---|
| 百毫秒到秒 | Realtime voice turn | ASR、直接回答、打断、连续对话 |
| 秒到分钟 | Gateway Work | 排队、状态、取消、权限、结果交付 |
| 分钟到更久 | Backend Agent / project Session | 工具调用、文件与代码、独立上下文、持续执行 |

![qwen-audio-agent 三层参考架构](./AI-Agent-Product&PE/qwen-audio-agent-three-layer-architecture.png)

源码中的完整链路是：

```text
PCM audio -> Qwen Audio Realtime WebSocket
-> Smart Turn + streaming / final ASR
-> Realtime model：direct answer | spawn_thinking(objective)
-> Gateway 立即返回 accepted，创建 owner-scoped Work
-> 同一 owner 的 Coordinator lane 串行进入持久 ACP Session
-> Coordinator 直接完成，或用 session_start / session_send 启动独立 Project Session
-> Project Session 异步执行；Coordinator lane 释放，可接收下一项语音请求
-> runtime 观察目标 Session 状态，按 delegation_id + session_id 关联真实结果
-> Work: delegated -> finalizing；runtime 重新驱动 Coordinator 生成最终 presentation
-> Work 完成，结果等待安全的双工插入窗口
-> 注入 Realtime context 并生成口语回复
-> 客户端 playback.started 后才确认 delivered
```

几个值得复用的设计：

- **前台工具面必须窄**：Realtime 只有 `spawn_thinking / cancel_agent_task / get_agent_task_status / get_current_time / user_memory / respond_agent_permission`。它只表达用户意图和控制动作，不选择 backend、Session、subagent 或执行策略。语音模型负责 presence，不假装拥有完整工具世界。
- **Work 是 delivery receipt，不是 backend task graph**：公共状态只有 `queued / running / delegated / finalizing / cancelling / completed / failed / cancelled`，并隐藏 Session ID、目录、delegation ID 和 raw reasoning。前端需要知道“这项工作怎样交付”，不需要复制 backend 内部拓扑。
- **协调上下文与执行上下文分开**：每个 owner + backend 复用一个持久 Coordinator Session；独立项目任务进入新的或既有 Project Session。Coordinator 只负责理解、委托和最终表达，Project Session 负责真实工作。Gateway 与 ACP adapter 双重串行化 Coordinator 写入，防止同一 Session 内并发 prompt 竞态。
- **Delegation ID 把 multi-agent 委托变成 runtime 可驱动的状态机**：`session_start / session_send` 返回 `started + delegation_id` 后，Coordinator 的当前 turn 即可结束。Runtime 用 opaque handle 持有原 Work 与目标 Session 的关联，负责等待、状态投影、取消和结果校验；收到 completion event 时，它再以 `delegation_id + verified result` 重新驱动 Coordinator。因此 Coordinator 是语义上的 planner / presenter，runtime 才是跨 Agent 状态变化的 supervisor。
- **异步的关键是锁外等待**：Work 进入 `delegated` 后立即释放 scheduler slot 和 Coordinator lane，而不是让 Coordinator poll，也不是在 Coordinator lock 内 `await` 整个 Project Session。锁只保护“写入共享 Coordinator Session”的短临界区；任务完成后，runtime 再短暂获取 lock 完成 presentation。
- **结果回注是交付协议，不是一条消息**：完成结果先 claim，播报期间续租；用户正在说话、前景回复未结束或已有音频排队时延迟插入；生成完不等于送达，只有客户端报告 `playback.started` 才 ack。失败会退避重试，毒结果达到上限后 release，避免阻塞后续完成项。
- **打断只取消当前语音 response，不默认取消后台 Work**：检测到 `speech_started` 后清空播放、取消当前 Realtime response、推进 turn generation，但已提交 Work 继续运行。用户明确说“取消任务”时才走 task cancellation。这是“可打断对话”和“可持续执行”能够同时成立的关键。
- **全双工是音频系统能力，不只是 WebSocket**：macOS TUI 使用 `VoiceProcessingIO`，把远端播放作为 AEC reference，输出消回声的麦克风信号；Linux / Windows 默认半双工，也可显式开启无 AEC 全双工。没有回声消除，模型很容易把自己的播报重新识别成用户输入。

这里所谓“始终是同一个助手”是 **presentation invariant**，不是所有状态都塞进同一上下文。前台 Realtime context、Gateway Work ledger、Coordinator Session、Project Session 各自拥有不同事实；它们通过 final ASR、objective envelope、opaque handle、typed event 和 verified result 连接。统一人格来自稳定的交接协议，而不是共享一块无限 context。

评价：

- **强项**：它把语音 Agent 最容易被低估的并发、打断、权限、结果插入、重复播报和 Session 关联做成了 runtime 状态，而不是继续堆 prompt；ACP adapter 也证明同一个语音产品可以复用不同 Coding Agent 的工具、MCP、Skill 和认证。源码约有 `440` 个测试定义，server / web / TUI / desktop 测试全部通过；Node `24.15.0` 下复核的 OpenClaw runtime-discovery 用例也全部通过。
- **边界**：当前 Realtime provider 虽已拆出 protocol / provider adapter，注册表实际只有 DashScope；“model-neutral”主要成立于 backend Agent，不完全成立于语音前台。普通 `running` Work 在 Gateway 重启后会失败，只有支持 native delegation recovery 的 backend 能重挂部分委托；`tasks.json` 也是本地快照，不是 append-only event ledger。
- **工程风险**：路由仍依赖 Realtime 模型正确判断 direct answer、status query 和 `spawn_thinking`；核心 Gateway / ACP adapter 都超过千行 JavaScript，状态关联复杂。仓库公开时间很短、版本推进很快，测试密度高不等于已经经历长期真实负载。
- **产品边界**：它解决“长任务运行时，用户还能自然说话并可靠收到结果”，但不定义项目级 goal、evidence、quota、claim ownership、checkpoint、completion audit 或 human gate。因此它是 **channel runtime / delivery plane**，不是 durable project control plane。

和 LoopX 的关系可以压成一句：**Qwen Audio Agent 管“如何让后台工作进入并回到语音对话”，LoopX 管“这项工作为什么继续、由谁拥有、哪些证据足以完成”。** 合理组合不是把 Qwen Audio Agent 的 `TaskManager` 升格为项目事实源，而是让它保存 `loopx_work_ref` 和交付状态；真实 goal / evidence / quota / gate 留在 State Kernel，ACP Session 作为 executor handle，最终通过 announcement lease 回到语音渠道。

#### LoopX：长程 agent 的本地控制面

> 来源：[README](https://github.com/huangruiteng/loopx/blob/afd6f7ede061c2e0f34d18fa4c302eb5ce749405/README.md#L11-L29)、[What Is It](https://github.com/huangruiteng/loopx/blob/afd6f7ede061c2e0f34d18fa4c302eb5ce749405/README.md#L44-L69)、[Why Loop Engineering Needs A Control Plane](https://github.com/huangruiteng/loopx/blob/afd6f7ede061c2e0f34d18fa4c302eb5ce749405/README.md#L277-L307)、[Architecture](https://github.com/huangruiteng/loopx/blob/afd6f7ede061c2e0f34d18fa4c302eb5ce749405/docs/architecture.md#L3-L13)、[`cli.py`](https://github.com/huangruiteng/loopx/blob/afd6f7ede061c2e0f34d18fa4c302eb5ce749405/loopx/cli.py#L114-L160)、[`quota.py`](https://github.com/huangruiteng/loopx/blob/afd6f7ede061c2e0f34d18fa4c302eb5ce749405/loopx/quota.py#L6559-L7010)、[`todos.py`](https://github.com/huangruiteng/loopx/blob/afd6f7ede061c2e0f34d18fa4c302eb5ce749405/loopx/todos.py#L635-L760)。读取 commit `afd6f7e`，整理时间：2026-06-28。

**定位**：LoopX 不是新的 agent executor，也不是简单 todo list，而是把 Codex / Claude Code / Cursor 这类 bounded agent loop 接成可管理长程工作的 local control plane。runtime 负责执行一次 agent turn，LoopX 负责保存目标、gate、todo ownership、run history、quota、evidence、handoff 和 public/private boundary，让下一轮不靠聊天记忆续命。

核心机制：

- **七层控制面**：registry、goal state、adapter pre-tick、run log、run history、status / attention queue、compute quota。它把 lifetime goal 变成可恢复状态，而不是把一次聊天 thread 当成项目事实源。
- **status / attention queue**：`loopx status` 聚合 registry、active state、run history 和 contract health，产出第一屏：谁该行动、当前 blocker、最新 evidence、next action 和 dashboard contract。
- **quota should-run**：`build_quota_should_run` 不是单纯限流，而是把 user gate、agent todo、capability gate、workspace guard、self-repair、external evidence、scheduler hint 合成一个 `should_run / decision / interaction_contract`。这回答的是“这一轮该不该花 agent compute”。
- **todo lifecycle as state machine**：todo 带 `task_class / required_write_scopes / required_capabilities / claimed_by / blocks_agent / resume_when / evidence` 等 metadata；side agent 完成工作时必须写 evidence 或生成 handoff todo，避免“我做完了”停在口头状态。

设计动机很清楚：长程 agent 的失败不是单步不会做，而是跨 restart、跨人类反馈、跨 agent handoff 后状态漂移。LoopX 的价值在于把“当前目标是什么、谁被 gate、谁能继续、证据在哪里、下一轮是否允许跑”外部化成机器可读状态。它和 Dynamic Workflow 的关系是：Workflow 管一条可重放执行路径，LoopX 管多轮、多 agent、多 gate 的项目级 control plane。

和 Temporal 的关系是上层控制面与下层 durable execution：Temporal 用 Event History、deterministic replay、Task Queue、timer 和 retry 保证 workflow 跨故障继续；LoopX 定义 goal、claim、quota、evidence 和 completion gate。Temporal 可以成为 LoopX 的可选执行 backend，但 Task Queue 不能替代 task / evidence ledger，Workflow `Completed` 也不能替代目标完成审计。机制与阶段判断见 [Temporal Durable Execution](./AI-Applied-Algorithms.md#temporal-durable-executiondeterministic-replay--side-effect-boundary)。

边界：LoopX 的抽象密度很高，早期用户需要理解 goal / gate / quota / todo / registry / runtime root 等概念；如果没有真实长程任务，它会显得比普通 agent workflow 重。它也不提供执行隔离和模型能力增强，必须和 Codex / Claude / sandbox / CI / benchmark runner 配合使用。

和 Goal mode 的关系：LoopX 管项目级流程控制，Goal mode 管终态审计。前者回答“谁能继续、下一轮是否该跑、状态和证据写哪里”，后者回答“能否宣称完成、是否真的 blocked、预算是否还能继续”。更高层的分类见 [AI-Applied-Algorithms.md - Long-running control plane](./AI-Applied-Algorithms.md#long-running-control-planeworkflow--goal--evidence--quota--handoff)。

和 SubAgent / AgentSwarm / Hermes Kanban 的关系：SubAgent 解决“这一小段工作交给谁做”，AgentSwarm / Agent Jobs 解决“一批相似子任务如何并行跑”，Hermes Kanban 代表“durable task board / worker lifecycle”形态；LoopX 的核心不应是复制某个 executor，而是把 Codex / Claude Code / Cursor / Hermes / shell agent 这些 bounded loop 接成 `LoopX-managed Loop Agent`。更完整的 subagent / durable teammate 概念和 contract 见 [SubAgent / Agent-as-Tool / MultiAgent](./AI-Applied-Algorithms.md#subagent--agent-as-tool--multiagent从多开模型到上下文与证据控制)。

**事实与投影分离 + Next Action 身份绑定**：Todo / Goal State 是事实，Dashboard、Kanban、Next Action 都是投影；Next Action 不能凭聊天上下文生成，必须从当前 Todo 状态重新推导。绑定用 Markdown 注释 `<!-- loopx:next-action schema=loopx_next_action_binding_v0 todo_id=... -->` 作为轻量 foreign key，而不是比较文本（文本可能被改、可能相似、可能换行）。完成 Todo 的固定顺序是：标记 done → 创建并物化 successor → 写回 lineage → 重投影 Next Action；successor 未全部物化前不切换 Next Action（successor fence），防止下一轮 Agent 继续执行过期动作。状态转换规则由 TS 纯函数模块拥有（详见 [TypeScript.md - 纯函数式 transition](./TypeScript.md)），Python 只做文件 / CLI / 兼容入口，保证“Agent 可替换、宿主可替换，但 Goal state、Todo 身份、权限边界和状态转换规则不漂移”。

**演化方式 = Strangler Fig + 单一 owner 硬约束**：LoopX 对 legacy 结构的替换方法与 [Strangler Fig 的逐步替换](./Software-Engineering.md#strangler-fig绞杀式逐步替换) 一致——渐进替换而不是 Big Bang 重写；区别是 LoopX 增加硬约束：**每个 revision、每个语义块只有一个 owner**，同一语义块同时只允许一个 agent / 进程拥有写入权，从控制面杜绝并发改写同一块。TypeScript 侧可用 [project references](https://www.typescriptlang.org/docs/handbook/project-references.html) 把 bounded context 固化成编译期边界（composite project + 显式 references + 构建顺序），让逐块替换的引用关系可被类型系统检查。

控制面语义迁往 TS 的纵向切片、typed Effect kernel 与六层验证方法见 [TypeScript.md - Effect Program 与语义内核](./TypeScript.md)。

**与 SKILL.state 的设计对照**：领域 schema 对应 capability 的 domain state，但“下一步只读当前状态”不等于“模型补丁就是已确认事实”。用于审视 LoopX Effect Program 的目标链路是：

```text
Goal 状态 → Effect 请求 → 权限 / Quota 解释
→ 外部操作 → Observation / Readback → Receipt
→ 持久状态迁移 → 下一版 Goal 状态
```

这比论文先更新状态、再执行动作的算法更明确地表达了提交边界，但仍须验证失败、超时、重复执行与回执落盘中断；不能据此宣称实现已经更可靠。通用 schema + 垂域扩展解决的是表达能力，`resume_when` 解决的是已知条件下的恢复调度，目标对齐的动态 state 解决的是当前决策：三者都不能替代原始证据保留、迟到信息召回与历史审计。机制、图 1、表 5 和适用条件见 [SKILL.state](./AI-Applied-Algorithms.md#skillstate以结构化执行状态替代追加历史)。

**与 CH / Prime 的关系（2026-10）**：三者都把跨轮信息留在模型之外。按 [ServeLearnBench 的实验实现](#servelearnbench从服务评分中发现复用与淘汰经验)，CH 的行动与 Refiner 分层更接近 LoopX 的外置控制面；Prime 更接近自行维护文件、技能和代码的执行 runtime。LoopX 持有目标、任务、权限、证据与恢复状态，不能等同于自动学习器：Reward Memory 区分召回、采用与实际效用，效用投影只提出复核/衰减建议，不自动删除记忆或授予行动权限。能力代码改进走有边界的任务、验证与版本化启用。来源：[控制面架构](https://github.com/loopx-project/loopx/blob/271a3d98c601d86363159711b5672cdd6be2171d/docs/development/control-plane-course/02-goal-control-plane-architecture.md)、[经验消费](https://github.com/loopx-project/loopx/blob/271a3d98c601d86363159711b5672cdd6be2171d/docs/reference/reward-memory-decision-consumption.md)、[效用投影](https://github.com/loopx-project/loopx/blob/271a3d98c601d86363159711b5672cdd6be2171d/docs/reference/protocols/reward-memory-utility-projection-v0.md)。

##### 执行环境、提交权与故障恢复

「概率 CPU」把一次模型推理看作产生下一步动作的执行单元。上下文是这一次判断的工作视图。任务跨 run 继续时，控制面要能独立回答目标是否已满足、谁有权提交、上一次外部操作是否已经生效。沙箱快照负责恢复磁盘和进程环境，任务检查点负责恢复目标、版本、证据和待结算动作。要从同一点分叉实验，可以设计一对匹配的检查点和沙箱句柄，恢复后再按外部操作 ID 核对已经生效的请求。 [快照保留范围](./操作系统.md#快照保留哪些状态) · [LoopX 控制面重构](https://loopx-project.github.io/loopx/blog/zh/typescript-control-plane-refactor/)

以一次远程评测串起三个故障点：

| 故障点 | 恢复动作 |
| --- | --- |
| A 在发出请求前崩溃 | 预先持久化的意图带有稳定的操作 ID 与请求摘要。恢复时据此定位原操作，先核对，再决定是否发送。 |
| 评测方已接收，A 在记录结果前中断 | 用原操作 ID 向评测方核对。已经执行就补记原回执，确认未执行才按同一身份执行，结果未知就保持待结算。效果依赖评测方的查询和幂等能力。 |
| B 接管后，A 带着成功回执回来 | 提交事务同时校验当前所有者、租约世代和状态前提。A 的回执可以证明旧操作曾经生效，新状态的提交权仍按当前世代判断。重放原回执也不续租。 |

这里借用了两个存储经验。文件系统日志把恢复所需的记录先持久化，应用要再向外部系统核对操作结果。集群 fencing 先切断旧节点的写路径，应用则由真正接受写入的一端拒绝旧世代。把审批、依赖、资源额度等条件写成可检查状态后，调度器就可以只派发已经就绪的任务。 [JBD2 与 DLM 案例](./操作系统.md#共享存储的故障接管) · [LoopX 控制面重构，§3、§9](https://loopx-project.github.io/loopx/blog/zh/typescript-control-plane-refactor/)

上下文交付也需要可核对的版本。完整事实与证据先保存，首读给必要字段与证据位置。同一个已核验的压缩周期可以交付结构化差分，周期变化或摘要不匹配时重建完整基线。公开八题数据中，112 次同周期续跑的渐进选读加差分，首读正文是同组完整包的 3.0%，含 CLI 封装为 5.0%。这是交付字节统计。推理服务的前缀缓存则看 token 前缀和缓存条件，命中率和整轮 token 成本需分别测量。 [LoopX 上下文交付](https://loopx-project.github.io/loopx/blog/zh/context-delivery/) · [vLLM 前缀缓存](https://docs.vllm.ai/en/stable/design/prefix_caching/)

宿主能力也可以按显式契约接入。基础接口负责执行与读回，支持生命周期事件的宿主可以在压缩前后交还证据引用。文件权限与隔离由执行环境实施，状态写入由权威存储验权，最后由独立验收读取结果。VirtIO 的特性协商提供一个接口设计类比，各层仍须实现自己的保证。 [VirtIO 特性协商](./操作系统.md#kvm-与微虚机)

#### LoopX 的研究决策：Target、Yardstick 与 Stride

> 来源：[PR #8105](https://github.com/loopx-project/loopx/pull/8105)、[中文 RFC，commit `d705a0a`](https://github.com/loopx-project/loopx/blob/d705a0a81cd59af4066dac9e6599b1881433c635/docs/architecture/rfcs/target-yardstick-stride-decisions-v0.zh-CN.md)。2026-11-05 核对时 PR 为 **Open、仅文档提案**；当时不能据此确认 capability 已实现、部署或默认启用，RFC 写的“Accepted（合并后生效）”也不能当作已经合并。以下先保留该提案的设计与验收思路，再单列后续源码快照的进展。论文机制、实验与两状态局限见 [DuoDiscover](./AI-Applied-Algorithms.md#duodiscover联合搜索优化方向与测量方法)。

最有价值的引入方式，是让**测量反证改变下一轮工作**，并沿已有 Stride 决策路径追踪实际采用。不是再加一个只保存“proxy 分数涨了”的仪表盘，也不必另起一套 scheduler。

这些决策还需要执行层的上下文支持：Stride 判断推进方向和步幅，Yardstick 判断测量是否可信；[Spine](#任务树驱动的上下文编译spine)则按局部工作范围管理执行历史。一个可验证的结合方向是：Todo 完结时判断旧执行上下文应继续保留、局部折叠，还是重建；不把 Todo 完结直接等同于清空会话，也不把局部范围返回等同于验收成功。

##### 三种判断共用决策，但各自回答不同问题

| 判断 | 问题 | 示例 |
| --- | --- | --- |
| Target / yardstick co-discovery | 哪个“方向＋测量方法”值得投入？ | 整个调度器空间大但测不起，是否收窄到每步 prefill 配额，或直接完整评测？ |
| Fidelity | 这把尺子在什么已测范围内能可靠比较候选？ | 低负载微基准排对了，高负载却反转，需要换负载或换尺子。 |
| Stride | 下一次有用反馈前做多少工作、改变多少机制、验证多宽？ | 继续扩大已有依据的修改，比较不同机制，或先消除排序不确定性。 |

RFC 保留 `grow / switch / verify` 三类动作；fidelity 是判断依据，不是第四个动作。修复错误测量通常可以是 `verify`，不一定意味着任务机制要 `switch`。没有可靠 proxy 时直接评测也是合法选择；非数值工作可以只用 Stride，不必硬造分数。

语义归已有 `control_plane/work_items` 的 typed Stride owner，普通工作 Turn 和完整 replan 共用判断。领域 adapter 负责指标意义、正确性、噪声、覆盖和 fidelity；控制内核检查身份与合法转换，不能仅凭 schema 有效就宣布科学结论可信。

普通 Turn 只在新证据或有意义边界出现时附加决策变化；无变化不增加调用、表格或持久事件。轻量判断也不能抵消已到期的完整 replan。RFC 引用的现有“每六个已结算工作 Turn 复盘”是调度节奏，与 DuoDiscover 的“六个不同代码状态”完全不同。

##### 从一条反证走到下一次有用实验

下面是说明数据流的合成例子，**不是 LoopX 实测日志或已交付 schema**：

| 环节 | 应保留什么 | 如何改变后续工作 |
| --- | --- | --- |
| 观测 | 候选 B 在低负载 proxy v1 上比 A 快 20%，同一 B 在完整负载下却慢 5%；保留精确代码、负载、评测版本和成本 | 明确是哪个比较出了冲突，避免只记录“测试失败” |
| 判断 | 判断噪声和覆盖是否足以解释冲突；“可能漏测高负载”先作为假设 | 根据领域规则标为 suspect、失效或证据不足，不把单次失败泛化成所有 proxy 都不可用 |
| 决策 | 选择 `verify`：比较低 / 高两档负载，预算与停止条件有界；也比较直接完整测是否更划算 | 暂停无依据地沿旧尺子扫参数，保留完整评测已确认的 incumbent |
| 执行 | 实际运行了哪些 probe，产生哪个候选或 proxy v2，花了多少成本 | 不能把计划里写过的实验当成已经做过；新尺子用新版本保留旧反例 |
| 再验证 | 同样候选在 v2 与完整评测中的排序，以及是否出现新的已验收收益 | 验证尺子修复是否有效，再决定继续、换方向或放弃 |

其中 `suspect` 是 LoopX RFC 增加的表达，不是论文原有的第四种 fidelity 状态。具体证据下限交给领域 profile；不把论文六状态门槛变成所有任务的固定规定，更不能把真实案例两状态检查包装成强统计保证。

持久记录至少要能沿这条关系追溯：

```text
target / yardstick / workload / evaluator 版本
→ 精确候选上的观测与反证
→ fidelity 判断及适用范围
→ 当前决策、下一次 probe 与成本边界
→ 实际方法和产物
→ 新测量、是否采用、完整验收收益
```

同一 target 内改代码是尺子要比较的正常对象，不会每次都自动清空资格；改了 workload、指标、正确性规则、尺子实现或 oracle，则需要重新确认适用范围。迟到的完整结果归产生它的原候选与组合，不能悄悄覆盖新方向。重放只恢复原记录和关联，不重复实验、计费或制造收益；写回阶段也不能偷偷再调用评测器。

##### 怎样让模型用上反馈，又不把每轮工作写成固定剧本

PR 提议从已接受的决策生成最小当前工作提示，例如：

> 局部指标变好了，但整体收益未确认；先判断这把尺子是否值得继续用。

这句话点出待解决的不确定性，具体怎么调查、做几个候选由 Agent 决定；证据、边界与历史按需可读。不为运输一句提示额外建 Todo / Step，不在每个工具结果后插一次模型检查，也不把旧提示置于新用户指令或新反证之上。

**提示送达不等于采用，采用不等于获益。** 下一次有意义的证据边界，应检查实际调用、候选、测量：是否处理了“尺子可能排错”的问题，是否得到有用信息，最终有无完整验收收益。Agent 自主找到更好的调查办法也算采用相关判断，不要求照抄工具顺序。反复忽略反证可以成为停滞复盘的证据，不能靠无限重复同一句提醒解决。

这与 [Reef 的经验与发布闭环](#持续学习的服务闭环reef-的经验更新与发布)、[GLM Infra Agent 的分层反馈](#glm-infra-agent把端到端指标拆成可归因的-dense-feedback-闭环) 互补：Reef 负责把经验送到可追踪的新版本，GLM 强调定位工程原因，这里强调**证据如何改变当前研究方法、测量和工作量**。把同样机制用于 capability evolving 时，仍要区分本任务局部收益与独立任务上的可迁移收益。

##### 逐步接入与验证：先证明反馈有用，再扩展搜索自由度

RFC 的 A–D 实验拆法比直接开全套更利于归因；以下是提议，不是已经完成的实验：

| 阶段 | 系统新增什么 | 要回答的问题 |
| --- | --- | --- |
| A：现有 Stride | 只在已有 replan 边界判断 | 原系统在同样任务和成本下怎样表现？ |
| B：普通 Turn 轻量决策 | 新反证到达后能更及时修正下一步，暂不加 proxy | 更及时的判断本身是否有用？控制开销是否抵消收益？ |
| C：固定 target 的尺子校准 | 接入一个真实数值 profile、成对测量和失效反馈 | 便宜筛选加校准是否减少每次已确认收益的完整评测成本？ |
| D：联合选择 target 与尺子 | 比较方向与测法，允许收窄、换组合或直接完整测 | 联合搜索的收益能否覆盖造尺子、修尺子与切换成本？ |

先从相同保存状态做聚焦 decision episode，再用不同 workload、重复 seed 做整任务比较；前者测特定研究状态之后的条件效应，不能替代从零开始的端到端效果。固定模型、工具、起始候选、评测协议、停止规则与资源争用条件；同 token 上限不代表同成本。C / D 共享初始方向与信息，后续方向自由度是明确的实验差异。

主要看**权威验收结果与完整成本的关系、首个已验收收益时间**，并给出配对不确定性；构造、校准、失败搜索、修复、真实确认、控制和切换机会成本都不能漏。决策次数、proxy 高分、合法 schema 或“已提示模型”不能当作成功。可少量抽查代理拒绝的候选以探测假阴性，并保留独立最终评测，这两项是进一步的实验建议。

PR 将交付分成 M1（复用现有 owner、普通 Turn 附件与提示）、M2（真实数值 profile 与采用闭环）、M3（A–D 配对和整任务效果验证）。C1–C13 是未来实现的验收场景，并非已通过的测试。新增行为保持 opt-in；论文收益、合成重放通过、甚至 M1 / M2 可运行，都不能替代 M3 的实际收益证据。

##### 后续实现快照：已有反馈通路，不等于已证明策略收益

2026-11-09 核对的公开 commit `8f6e88c` 已比前述提案前进了一步：[yardstick_decision.ts](https://github.com/loopx-project/loopx/blob/8f6e88cb2a0fb76aba32bce979ba51293c1981f8/loopx/control_plane/work_items/yardstick_decision.ts#L131) 记录 target、权威 / proxy 指标、反证和下一步方法；在相同比较范围及同一组候选上对齐两种测量，发现排序反转后生成工作提示。它还保留先前计划与实际执行的关联，但明确声明 proxy fidelity 尚未自动获得资格证明。

[stride_policy.ts](https://github.com/loopx-project/loopx/blob/8f6e88cb2a0fb76aba32bce979ba51293c1981f8/loopx/control_plane/work_items/stride_policy.ts) 将 adoption、information gain、goal gain 分开，并要求复盘主张引用证据。字段和引用合法，是后续审查的基础；模型是否准确复盘、是否采用提示、外部成绩是否受益，仍是不同问题。

这个快照不能被描述为已经具备自动 Kendall / Spearman 校准、通用阈值触发、永久拉黑标尺与强制重建的完整控制器。一次反转应首先成为**带版本和适用范围的反证**；是否扩大为某类测法失效，需要进一步证据。这里记录特定版本，不宣称仓库当前最新版仍保持相同实现。

长期目标与预算模型见[有限预算下的研究规划](./Reinforcement-Learning.md#有限预算下的研究规划)。三种判断可以服务同一目标：Stride 决定沿方向推进多深，Yardstick 决定相信哪些测量、还缺什么确认，后续价值模型估计这些选择在当前状态及剩余预算下的终局收益。它们不必各自再建一套调度器。

##### 廉价筛选与昂贵确认：在决策附近校准

多保真优化同时选择“试哪个候选”和“用什么成本观察它”。例如少量数据与完整数据、局部测试与真实负载。[BOCA](https://proceedings.mlr.press/v70/kandasamy17a.html) 利用便宜近似指导搜索，把昂贵测量集中到有希望的区域；其理论使用高斯过程和跨保真度相关结构，不能直接套到任意代码搜索。

若已把本地指标转换到与目标 F 相同的尺度，可用一个说明性模型区分偏差与噪声：

$$
Z_{\mathrm{local}}(x)=F(x)+b_{\mathrm{local}}(x)+\epsilon_{\mathrm{local}}.
$$

重复测量可能减小随机噪声 ε，却不会自动消除系统偏差 b。更大的本地样本、更显著的 t 值、同一本地分布上的 holdout，都不能单独证明测到了目标环境的改善。若两种指标量纲不同，应先明确映射，或直接比较决策所需的排序，不能相减。

还有一类误差来自**硬约束与尾部风险**：平均步数下降，最慢用例却超时，可能使整个提交无效。因此代理需要覆盖正确性、压力条件和时间余量，而不只是把均值测得更精确。

可靠性的关键是“能否帮当前基线选对下一步”。研究过程整体在进步时，proxy 和外部分数可能共同随时间上升；跨很远版本的高相关或高排序一致率，可能连“后提交的更好”这个简单规则都没有超过。更有用的检查包括：

- 同父候选的分叉、当前 incumbent 附近的新旧版本；与只按提交时间排序的基线比较。
- 同一候选、相同 workload 与评测版本上的 proxy–权威配对；保留差值、噪声与适用范围。
- 正确性 / 超时边界，以及 proxy 拒绝或不确定的候选；只完整测推荐赢家，看不到漏掉的好方案。

权威验证可以确认新 incumbent、决定是否续投、校准 proxy，或发现硬约束反例。即使没立即涨分，只要改变后续预算分配，仍可能有价值；反复确认已明确且不影响选择的事实，则可能很浪费。权威性也是相对于既定实验合同而言，不代表某套 benchmark 完整代表所有真实用户目标。

验证可用性还应进入状态。[EdgeBench adapter 快照](https://github.com/loopx-project/loopx/blob/8f6e88cb2a0fb76aba32bce979ba51293c1981f8/benchmark/edgebench/README.md) 规定首次主动提交可立即接受，后续冷却从**接受时刻**算起，未用的间隔不能储蓄成额外次数。例如配置为 3,600 秒时，控制器要判断何时能再提交、反馈何时返回、等待期间做什么，并为末次有效确认预留时间。这与每次测量的 token 或 GPU 成本不是同一约束；异步实验与实现可以并行，也不能重复累计墙钟。

反复用于改进候选的 Native 反馈属于开发过程。要检验控制策略能否迁移，应先冻结其代码、提示、超参数和反馈使用规则，再在新任务上比较。**冻结策略仍允许它按已冻结的规则使用测试期间获准的反馈**；禁止的是看完测试结果再改规则、选出赢家后仍把同一批任务称为独立验证。候选的最后一次独立检查，与控制策略在新任务上的泛化检查，是两个层次。

##### 从过程记录到可学习的动作价值

“在状态 s 选择 switch，两小时后提高 1 分”是轨迹事实，不等于“switch 比继续 grow 多带来 1 分”。下一次提分还可能依赖之前的实现、探针与校准。普通日志缺少未选路线的结果，也不能把未来才知道的峰值位置写进当时状态。

在已有证据链上，最值得补齐的是**事前预期与后续终局**：

```text
决策时可见状态、候选与测量版本、剩余预算
→ 少量可行选择、关键结果预测、耗时范围、会改变什么决定
→ 实际动作、产物与资源消耗
→ 返回的观测、反证、采用情况和新状态
→ 后续计划与统一外部标准下的终局结果
```

不同数据回答不同问题，不能用同一张“后续涨分”表替代：

| 数据 | 能支持什么 | 不能直接推出什么 |
| --- | --- | --- |
| 事前概率 / 收益 / 耗时预测与实际结果 | 校准预测，发现系统性乐观或悲观 | 未选行动的真实收益 |
| 同候选的 proxy–权威配对 | 估计偏差、决策相关保真度与失效范围 | 所有未来 workload 都可信 |
| 相同 checkpoint 下的不同后续策略 | 估计当前研究状态下的局部策略差异 | 从零运行的总效果 |
| 冻结策略后的新任务完整运行 | 检验迁移与等预算终局收益 | 任意长预算或任意任务上都优越 |

起点相同要落实到候选、证据、记忆、测量和反馈状态，而非只有分数相同。配对设计与方差、动作选择偏差见[进展与因果增益](./Reinforcement-Learning.md#进展与因果增益相同起点下比较两条未来)；离线学习未选动作的价值，还需要行为覆盖与可比性，见[离线策略评估](./Reinforcement-Learning.md#counterfactual-evaluation--off-policy-evaluation)。

一个可逐步试验的控制闭环是：恢复当前状态 → 提出少量行动 → 写清关键预期 → 选择有界的多步计划 → 回写实际证据 → 保留已验收成果并重分配预算 → 用配对续跑和整任务比较检验效果。它比固定按即时增益 / 成本选下一步多保留了前置投入和延迟收益，也为未来学习条件动作价值提供数据；是否更好仍由等预算结果决定。相关公开设计说明见 [budgeted-research-planning，commit `9ba6e97`](https://github.com/loopx-project/loopx/blob/9ba6e97cb3d8906507f889253c52205fb60eb632/docs/research/budgeted-research-planning.zh-CN.md)。

##### 长程搜索如何分配验证与改进预算

题内迭代改变候选、测法和搜索路线。Harness 迭代改变多轮之间传递什么、何时复盘、怎样保留已确认结果。前者看同预算内能交付的解，后者要把控制消息、缓存、失败实验和正式评测都计入成本，再用独立任务验证收益。传输包变小、账单 token 下降和终局分数提高，应分别测量。

| 决策 | 先检查什么 |
| --- | --- |
| 相信本地标尺 | 对冻结的同一批候选配对测量，单看最可能晋升的几个。全局排序即使大体一致，也可能恰好排反前两名。两次微小逆序应保留为反例，同时检查测量噪声。超时预检与得分排序分别验证。 |
| 投入下一轮 | 先分解真实评分。吞吐项触顶后，继续加速的边际得分为零。几何均值可取对数，得到各子负载对数加速比的平均值。定位明显退化项，再按各项仍能提高的比例与成本分配时间。 |
| 继续或换路线 | 用同一预算比较含后续验证的两条路线。局部迟滞时，先问小样本漏测了什么、机制有何上限、正式结果还能否赶上终点。保留正式确认的 incumbent，在独立副本上试新路线。 |
| 判断控制动作有无收益 | 冻结工作区、探索证据、复盘状态、incumbent 和剩余预算（含评测资格），只改变首次动作，并按同一后续规则续跑。历史上进展顺利才选 `grow`、陷入僵局才选 `switch`，按动作分组的涨分率会混入起点差异。 |

[PR #8516 的实现快照](https://github.com/loopx-project/loopx/tree/ca24e44d06f48dfcaf678d73f4b5f2f8bdcb9630/loopx/control_plane/capabilities)把这些判断拆成有边界的计算：用 Kendall τ-b 检查同范围的代理与正式排序；倒排最晚确认时间并计算突破概率的盈亏平衡点；按机制保留已确认精英，局部领先的候选等正式回执；审计配对起点、预算、执行身份和工作区隔离。阈值和饱和规则是启发式，真实成功率仍需估计。该快照是开放 PR 的实现，历史跑分只能用来解释设计动机。[实现评审](https://github.com/loopx-project/loopx/pull/8516#pullrequestreview-5860236672)

本地标尺的排序保真度和[势函数奖励塑形](./Reinforcement-Learning.md#reward-shaping用势函数保留策略优劣)是两个问题。前者看它是否能选对候选。后者看势能差沿途相消后，终点项是否固定或被抵消。排序很准的局部指标若被直接当作每步奖励，仍可能改变终局目标。

### 评测、持续学习与 Harness 演化

#### 持续学习的服务闭环：Reef 的经验、更新与发布

> 来源：Ao Qu 的[发布长文](https://x.com/ao_qu18465/status/2094867930081337730)、[Reef 仓库](https://github.com/Human-Agent-Society/reef/tree/7bcfd1d7b686efac13f67c886723412cd8da87af)。以下实现与结果固定在 commit `7bcfd1d`，整理于 2026-11-01；已读原文、相关文档和关键代码，未重跑实验。

**Agent 的一次使用，既交付一个结果，也产生可供学习的经验。基础设施应负责把这些经验变成可评估、可发布、可追溯的新版本。** Reef 将持续自我改进拆成可运行的系统流程；通用能力持续提升、递归自我改进仍需另行证明。

传统“训练 → 评测 → 部署 → 推理”的顺序，被两个变化改写：

- **使用过程不断生成学习材料。** 工具失败、用户返工、修复通过测试，都发生在部署之后；推理也在生产下一版本的训练材料。
- **值得更新的不只有权重。** Prompt、memory、skill、工具和执行流程都会影响表现。模型与 harness 相互改变对方的最佳设计：模型变强可能让流程简化，工具改善也可能让原先做不到的任务变得可做。

| 对象 | 基础设施需要回答什么 |
| --- | --- |
| 经验 | 哪次调用、哪个版本产生了什么结果？后来的反馈对应谁？ |
| Agent | 修改权重，还是 prompt、memory、skill、工具与控制逻辑？ |
| 更新 | 怎样生成候选、决定保留、发布和恢复旧版本？ |

![Reef：推理服务产生经验，学习生成候选，评测与发布交回服务路径](./AI-Agent-Engineering/reef-serving-learning-release.png)

图的上半部是服务路径，下半部是学习与发布路径；外部 Agent 仍负责执行任务和工具。图中 Evaluation 表示一个组件，是否实际运行性能评测、怎样决定上线，取决于 recipe 与激活配置。

##### 经验关联：receipt 与 stateful inference

1. Agent 调用兼容 OpenAI / Anthropic 的推理接口。
2. Reef 保存请求、响应及**实际回答这次请求的版本**。
3. 响应头返回调用记录回执 `x-reef-agent-record-id`。
4. 应用通过 `/reef/report`，将后来的评分或反馈关联到回执。

接口示意，非实验原始反馈：

```json
{
  "score": 0,
  "feedback": "声称测试通过，但没有实际运行测试",
  "references": ["这次调用的回执 ID"]
}
```

有些 recipe 直接从后续对话或工具结果提取信号，不要求应用另外上报评分。难点是维持正确关联，而不只是存聊天记录：

| 情况 | 需要保留的关系 |
| --- | --- |
| 反馈迟到 | 投诉归属于产生回答的旧版本，不能标成收到投诉时的最新版本 |
| 多调用任务 | 恢复会话和轨迹，理解某一步之后的用户反应或工具结果 |
| 经验过时 | 根据样本对应版本判断 staleness；旧策略数据不一定适合当前训练 |
| 记录重复 | 去重，避免重试、恢复和重复上报无意间放大学习权重 |

这里的 **stateful inference** 保存经验、版本、学习进度和发布关系；不同于 KV cache，也不意味着每聊一句就更新权重。会话标记、版本关联、去重与 staleness 筛选帮助构造经验流，但不会自动完成信用分配，也不能消除所有 off-policy 偏差。[核心流程](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/docs/getting-started/core-loop.rst)；[staleness 实现](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/reef/record2sample/staleness.py)。

##### 学习方式：信号、经验获取与更新对象

Reef 连接流程，recipe 决定怎样学。比较学习方法时，先拆三个维度：

| 维度 | 要问什么 |
| --- | --- |
| 学习信号 | 用户反馈、执行结果、可验证奖励，还是模型自己生成的判断？ |
| 经验获取 | 从日常任务中被动积累，还是主动生成实验、搜索候选？ |
| 更新对象 | 权重、harness，还是两者？ |

用户不断纠正回答风格，是从日常使用中学习；不断生成圆形摆放方案并检查得分，是主动获取经验。它们可以共用基础设施，学习问题却不同。

| 更新对象 | 实际变化 | 部署时怎样生效 |
| --- | --- | --- |
| 模型权重 | checkpoint 或 LoRA | 推理引擎加载新权重 |
| Harness | 规则、skills、commands，以及适配器支持的扩展代码等 | Agent 获取并加载新的 harness 文件 |

当前仓库已调整为统一的 **harness tree、method/backend 和客户端流程**，原始文章中的 Cordis 安装方式不能直接作为最新版命令。接入闭源模型 API 不会获得修改其权重的能力。基础设施支持两种更新面，也不等于已证明自动联合演化：当前随仓库提供的 recipe 各自声明单一更新组件。[Harness 更新](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/docs/user-guide/evolve-your-harness.rst)；[模型更新](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/docs/user-guide/evolve-your-model.rst)。

##### 可演化产物：harness tree 与适配器

**Harness tree 是一棵保存 Agent 外部行为定义的文件目录树**，不是搜索树或任务分解树。这里的 text files 也包括源码：模型遵循的规则、可加载技能、命令模板，以及 runtime 执行的扩展代码，都可以成为版本化产物。路径约定如下；单次部署只使用当前适配器支持的部分：

```text
rules.md                         # 每个 session 读取的规则
skills/<name>/SKILL.md            # 按需使用的技能
commands/<name>.md               # 用户触发的命令提示词模板
extensions/<name>.<ext>          # Agent 加载的扩展代码
config/<target>.json             # 合并进指定配置文件的键
native/{tools,hooks,graphs,agents,loops}/<name>
                                 # Reef native runtime 的工具、hook、控制流、子 Agent、loop
```

一次演化修改的是文件内容。Patch 用“路径 → 新文本”表示新增或替换，用 `null` 表示删除；例如根据失败轨迹把 `rules.md` 中“完成前运行测试”细化为“按验收项调用真实接口、读取退出码与输出、修复后复测”。这是改动示意；实际公开的完成检查补丁见下文 Meta-Harness 案例。

四个对象分别负责不同的事：

| 对象 | 职责 |
| --- | --- |
| tree | 当前可编辑、可比较、可发布的一组文件 |
| method | 读取 tree、轨迹/反馈和搜索状态，提出候选修改 |
| backend | 承载演化方法的执行及候选生成过程 |
| adapter / client | 把通用 tree 渲染为目标 Agent 支持的插件或配置，再安装、同步和运行 |

因此，“改好了文件”到“Agent 行为改变”之间，还隔着适配器是否支持、runtime 是否加载，以及模型是否采用这些规则。当前 `codex` 适配器只支持 skill / command；Pi、Claude Code 等支持的组件更广，Reef 会拒绝无法归属支持组件的路径。**能力目录可移植，不代表任意代码能跨 runtime 运行，也不保证提示词会被遵循。** Endpoint、API key 和模型绑定由部署层在渲染时注入，tree 本身不决定模型请求发往哪里。[目录与适配器契约](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/docs/user-guide/evolve-your-harness.rst#the-harness-tree)。

##### 发布控制：服务版本与学习起点分离

示意：**v1 正在服务；训练得到 v2，但 v2 没获准上线。用户继续使用 v1，后续训练仍可能从 v2 出发。**

这拆开了“现在让用户用哪个版本”与“下一轮研究从哪里继续”。研究中的临时退步不必立即影响用户，也不一定需要丢掉整段学习进展；是否沿未上线候选继续，仍由 recipe 判断。

Reef 用 artifact 表示权重或 harness 文件，release 表示发布版本，保存追加式历史，并用 compare-and-swap 防止过时发布覆盖新版本。**能追溯、能控制，不等于新版本质量更好。** [状态与版本模型](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/docs/advanced_topics/state-model.rst)。

评测关卡需要单独检查：harness 的 `compare` 与当前版本比较，`floor` 只要求达到最低分，`none` 不跑任务评测；权重激活也支持直接激活、评测后激活或不自动激活。不能从架构图推断所有更新都通过了独立测试。[策略实现](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/reef/evaluation/harness/policy.py)。独立 evaluator 不等于独立 held-out 数据，反复用于选版本的分数仍可能过拟合。

##### 学习信号：PRM 从后续反应判断上一步

**PRM = Process Reward Model，过程奖励模型。** 它评估中间步骤，帮助把学习信号定位到较短的行动片段；不要求每个 token 都有独立评分，也不保证解决长期信用分配。通用概念见 [过程奖励与结果奖励](./Reinforcement-Learning.md#prm过程奖励与结果奖励)。

Reef 的 OpenClaw-RL 按 **assistant turn** 判断：PRM 读取上一条完整 assistant 输出（可含 reasoning、正文和工具调用），以及随后的用户消息或工具结果及其 `role`，用后者作为证据。实际是两次独立判断：

| 判断 | 问题 | 输出 |
| --- | --- | --- |
| Evaluative judge | 上一步是否满足当时意图、让任务如期推进？ | `+1` 好、`-1` 坏、`0` 模糊/证据不足 |
| Hint judge | 后续状态有没有能帮助改善上一步的事后信息？ | 接受/拒绝提炼；接受时给 1–3 句 hindsight hint |

示意：Agent 给出带大量列表的解答，用户说“不要列表，写成自然段，但保留计算过程”。第一路可给 `-1`，第二路仍可接受提示“用自然段说明计算，避免列表”。**Hint 被接受，指提示可用，不是用户接受了原回答；失败可以同时提供负奖励和有价值的监督。** 两路都基于后续证据，也不应把工具调用后才出现的信息当成模型行动前理应知道的事实。

实现默认对评分采样 3 次，有效票相对多数决定奖励，并列或无有效票记 0；提示由独立调用收集、去重并筛选。PRM 不直接修改在线回答或更新参数：训练组件消费奖励做 PPO 风格更新，并将可用 hint 加入教师输入，使用冻结基座模型给出的 token 分布做 on-policy distillation（OPD）。教师是在学生轨迹上提供分布监督，不必另写一条完整正确答案。

两条路径按监督来源区分，不是互斥的优化算法：Reef 的 top-K OPD 也用 PPO 风格 surrogate。前置知识按 [交叉熵与梯度](./Machine-Learning.md#交叉熵-cross-entropy) → [奖励怎样变成参数更新](./Reinforcement-Learning.md#策略梯度奖励怎样变成参数更新) → [PPO](./Reinforcement-Learning.md#ppo) → [OPD 的学生前缀与教师分布](./AI-Algorithms.md#opd在学生自己的轨迹上接受教师指导) → [双信号组合与源码差异](./Reinforcement-Learning.md#奖励与教师监督的组合以-openclaw-rl-为例)复习。

调度保留两种信号的区别：有 hint 但奖励为 0 仍可做蒸馏；奖励非零但没有 hint 时保留无提示的基座分布作为 anchor；两者都没有则跳过。该实验的执行模型持续更新，PRM 是另行部署的冻结 Qwen3-4B，模拟用户是 Qwen3-32B；部署分开不代表判断误差独立。[PRM 提示词与投票](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/recipes/openclawrl/prm.py)；[两路信号的调度](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/recipes/openclawrl/judging.py#L180)；[训练信号说明](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/docs/user-guide/recipes/openclawrl.rst#how-reef-implements-it)。

**判分 prompt 本身包含可争议的假设。** 当前规则把工具成功视为正反馈、修改要求视为负反馈；但命令成功不等于用户目标完成，新要求也可能是偏好变化，报错还可能来自有价值的诊断探针。PRM 提供更密的代理信号，仍需用最终任务结果和独立评测检查，不能把它的判断当作真实意图。

##### 实验：跑通学习路径，与证明持续收益

**OpenClaw-RL：从后续反应学习偏好。** 链条是“Agent 回答 → 学生接受或抱怨 → PRM 解读后续反应 → 形成奖励及事后纠正提示 → 累积样本更新权重 → 后续任务用新权重”。公开实验是 72 个 GSM8K session：Qwen3-4B-Thinking 执行，Qwen3-32B 模拟学生，偏好自然段落、无粗体或列表，同时要求正确答案及计算步骤；Hermes memory 关闭，每 16 个已判分 turn 更新。前 36 个 session 有 15 次首次解答被接受，格式习惯逐渐改变。图中 adaptation=14 是首次连续三次被接受的**起始索引**，不表示此后持续成功。缺少匹配的不训练对照，固定模拟偏好也不足以证明真实用户的长期个性化。[实验记录](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/recipes/openclawrl/examples/openclawrl/README.md)。

**TTT-Discover：任务内搜索与 LoRA 同时推进。** Packing 32 在单位正方形中放入 32 个互不重叠的圆，最大化半径之和。模型产生构造程序，verifier 检查边界、重叠、数量并重新计算得分，不信任程序自报分数。每轮：

1. 从保留的候选档案选择值得继续探索的方案。
2. 围绕它们生成大量新程序，执行并验证。
3. 保留有价值的候选，并根据这一轮奖励更新 LoRA。
4. 用新权重和更新后的候选档案继续搜索。

Qwen3-8B 的正式运行每轮 `8 × 64 = 512` 个 rollout，共 50 轮，两张 B200，最终约 2.939573，接近引用的 TTT-Discover 结果 2.939572。[复现记录](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/recipes/tttd/examples/tttd/README.md)。

![Packing 32：前几轮取得大部分可见收益，随后长期平台](./AI-Agent-Engineering/reef-packing32-best-so-far.png)

**对持续学习 demo 的判断：前几轮就完成大部分可见进步，后面长期平台，持续收益的证据并不扎实。** 平台期本身不能证明训练无效；更关键的是搜索、保留最佳候选与权重更新混在一起，缺少同预算固定权重搜索等对照，无法单独归因，也没有证明跨任务迁移。

**Harness 的具体改动与检验边界。** Meta-Harness 的[实际补丁](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/recipes/meta_harness/results/reef_harness.py)在 `_get_completion_confirmation_message` 插入完成前检查：重读验收条件、检查最终文件、通过真实接口运行高信息量行为检查，发现矛盾后再修复。它让同一 Agent 复查，不是真正独立的第二位评审。30 题各两次，baseline 20/60，四轮候选依次 23/60、20/60、20/60、23/60，保留首轮胜出者；相同任务重新采样为 22/60，不能算未见任务泛化。[结果](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/recipes/meta_harness/RESULTS.md)。GEPA 示例则使用 45 train / 45 validation / 150 sealed-test 条目，说明合理隔离能在平台上实现，但必须由各 recipe 的实验合同落实。[GEPA 协议](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/recipes/gepa/examples/aime/README.md)。

##### 与 LoopX 的结合思路：状态辅助决策，更新受控发布

可探索的方向是 **稠密状态信息辅助决策、流程更可控、meta agent**，不是已验证的接入结果：

- **稠密状态**：将任务、执行版本、工具结果、反馈、候选和验证结果关联起来，让决策能回到证据。信息完整不等于全部塞进上下文，仍需按角色和当前问题投影，见 [SLA 的状态与 focused context](./AI-Applied-Algorithms.md#stateless-language-agents把研究状态与角色上下文分开)。
- **流程可控**：把“产生候选、评估、选择、启用”拆开，区分当前稳定版本与研究分支；失败可以不影响正在服务的版本。
- **Meta agent**：依据轨迹和反馈选择下一次实验或提出 harness 改动；评分与发布条件留在外部流程，避免生成者自行宣布有效。Reef 的经验与学习链路、[LoopX 的外置控制状态](#loopx长程-agent-的本地控制面)可形成互补；能否改善决策和最终任务结果仍需对照实验。

**更具体的结合点：Reef 用于 LoopX 的 capability evolving。** 将一次次 capability 执行产生的经验，转成下一版可复用能力的候选；演化对象可以包括该能力的指令、工具实现、工作流与恢复策略。评价目标是后续任务的成功率、成本和恢复表现，而不只是修好当前任务。以下是接入设想，尚未实现或验证。

| 环节 | 可采用的分工 |
| --- | --- |
| 执行与经验 | LoopX 执行 capability，记录能力 ID/版本、任务条件、轨迹、工具结果与真实反馈；adapter 将这些事实关联到 Reef 的记录和 receipt |
| 诊断与提案 | Reef 的 recipe / meta agent 读取经验，在限定的能力代码或文件副本上提出候选补丁；PRM 可辅助判断反馈，不是必要前提 |
| 验证与选择 | 固定能力契约、评测器及预算，对比候选与当前稳定版本；开发反馈用于修复，验证集用于选择，最终留出集用于判断泛化 |
| 启用与恢复 | Reef 保留候选及其证据，LoopX 的既有版本启用流程决定实际使用哪一版；新候选继续研究时，稳定版本仍可服务 |

例如，若素材 capability 在一次队列更新中破坏了“公开视图是私有排序的保序子集”，只把眼前队列排回来是任务修复；定位到投影逻辑、修改实现，并在其他队列、插入/归档场景及并发更新下验证，才是在打磨可复用能力。输入给演化器的是触发条件、当时版本、反例和执行证据；预先固定的保序与不丢条目契约由外部验证，不能随候选一起改成更容易通过的标准。

**接入单元应是有明确接口和评测面的 capability，而非整个 LoopX 仓库。** Skill / command 类变更可利用 Reef 已有 tree 适配；涉及能力源码、依赖、领域状态或协议时，需要专用 adapter/backend 将候选映射到可构建版本并接入 LoopX 的验证和启用流程，不能把现有 Codex 适配器当成任意能力热更新器。模型权重可先保持固定，以区分“能力实现变好”与模型训练收益。机制基础见 [Reef harness 演化流程](https://github.com/Human-Agent-Society/reef/blob/7bcfd1d7b686efac13f67c886723412cd8da87af/docs/user-guide/evolve-your-harness.rst#how-it-works)，实验约束接续 [RSI-Gym 的 capability mutation 与继承记录](#rsi-gym冻结评测器下的-harness-自我改进实验合同)；与同预算直接修复/搜索比较后，才能判断 Reef 带来的额外收益。

与 [SoL-Pi](#sol-pi从开发轨迹搜索可迁移的-harness-效率机制)、[Harness-Zero](#harness-zero把外置-harness-行为蒸馏进权重)串起来看：前者研究怎样发现可复用的 harness 改进，后者研究怎样把行为变成权重监督，Reef 负责连接使用经验、学习方法与版本发布。

#### EdgeBench / SForge：长程评测的状态、反馈与测量平面

> 论文机制、数据与边界见 [AI-Applied-Algorithms.md 的 EdgeBench 主笔记](./AI-Applied-Algorithms.md#edgebench持续环境学习的长程-agent-实验合同)。这里仅保留对 harness / runtime 的工程映射。来源：[SForge commit `6e4e5f4`](https://github.com/ByteDance-Seed/EdgeBench/tree/6e4e5f4aa087a9121aa09a6059e5484e5102c6ff)。

SForge 最值得复用的不是“跑满 12 小时”，而是把同一 workspace 上的三类平面分开：

```text
Agent execution plane
  session / workspace / local tools / explicit submissions
                |
                v
Judge feedback plane
  isolated evaluator / submission queue / cooldown / visible result
                |
                v
Host measurement plane
  periodic artifact snapshot / hidden auto-eval / trajectory ledger
```

- **状态载体显式化**：context、workspace、artifact、feedback history、progress file、goal state 分别记录。连续运行胜过 restart 时，才能继续做逐层消融，不能把总收益直接归给“memory”。
- **反馈与测量分权**：显式提交结果可以回给 Agent；host auto-eval 只写 measurement ledger。两者共用 Judge，也不能共用可见性。
- **Judge 环境短命且独立**：只复制 `submit_paths` 允许的 artifact，评估完成后清理；hidden tests、seed 和评分资产不挂进 Agent workspace。
- **选择规则是一等配置**：best-of-history 适合研究发现过的最好状态，也会放大随机上尾和评测投机；交付语义还应保留 final artifact、best artifact、selection reason 与 attempts。
- **continuation policy 是 treatment**：同 session Goal、fresh-context Ralph、异常退出 auto-resume 会改变结果，必须进入 run identity，而不是当透明运行细节。

对 LoopX benchmark contract 可直接增加：

```yaml
state_channels:
  model_context: {limit_tokens:, compaction_policy:}
  workspace: {snapshot_ref:, continuity:}
  progress_artifact: {path:, writer:}
feedback_channels:
  - {kind: local, visible_to_agent: true, cadence: on_demand}
  - {kind: judge_submission, visible_to_agent: true, budget:, cooldown:}
  - {kind: host_auto_eval, visible_to_agent: false, cadence:}
continuation_policy: {mode: same_session_goal | fresh_context_file | base, revision:}
selection_policy: {primary: final | best_so_far, report_both: true}
integrity_audit: {network:, writable_trust_paths:, hidden_seed_policy:, exploit_findings:}
```

这组字段能把“同一个模型跑得更久”改写成可复核实验：保留了什么、Agent 看到了什么、谁做测量、怎样续跑、最后挑了哪个 artifact。只有在同预算 restart baseline、反馈侧信道审计和 final/best 双报告都成立后，才能把长程涨分归为持续经验收益。

#### LoopX 长程 Benchmark 研究计划（RFC v0）

> 来源：[long-horizon-harness-benchmark-research-program-v0](https://github.com/huangruiteng/loopx/blob/main/docs/architecture/rfcs/long-horizon-harness-benchmark-research-program-v0.zh-CN.md)（2026-08-16，Draft，源码基线 e8d40542f）。通用方法论（claim ladder、四 arm、integrity、measurement）已沉淀到 [AI-Applied-Algorithms.md](./AI-Applied-Algorithms.md) 的「长程 agent benchmark 的方法论要点」。

**两条 lane，不能混**：
* **能力论证**：固定版本的 LoopX harness 是否改善 benchmark 原生结果 / 效率 / 恢复；必须给原生 outcome 或 cost-normalized non-inferiority，单次运行、控制面调用次数或内部指标改善都不算数。
* **机制研究**：把 benchmark 任务当实验环境，验证 typed 假设（stride、evidence delivery、replan、research exploration、human attention、memory utility、capability evolution）；负结果是一等输出。

**组合与权威**：ALE（专业工作广度）、LHTB（stall / replan / checkpoint 动态）、DeepSWE（原创长程软件工程验证）三个互补 benchmark；benchmark 原生 runner、任务合同、verifier、score 与发布规则拥有权威，LoopX 只提供 adapter、experiment manifest、typed observation 与 public-safe projection，不得用自己的 coordination score 替换 benchmark truth。

**机制实验场映射**：LHTB 是动态主实验场（semantic replan、checkpoint cadence、contradictory verifier evidence 纠偏）；DeepSWE 验 repository outcome（effect / delivery stride、Todo / evidence 价值，pass patch 是最终权威）；ALE 验异构专业工作（authority stride、cross-surface continuity，也是 human-attention wishlist 主战场；LHTB / DeepSWE 做 negative control，大多数任务无合法 human authority surface）。

**能力孵化路径**：第一份 cohesive slice 从真实 DeepSWE pilot 提炼，而不是整体保留 legacy benchmark 目录：固定 run identity 与 native-runner preflight → arm authority-envelope 声明与 parity check → 私有结构化 integrity audit + public-safe receipt → attempt lifecycle 与 failure attribution → controller-owned completion validation → validation 后才允许 accountable writeback 与 spend → native result reduction 与 claim projection。`benchmark_runner` token 只是 execution-capacity 声明，不授予 task / verifier access 或 result eligibility。

**里程碑**：M0 RFC / source registry → M1 原生复现与 adapter conformance（不发布 uplift claim）→ M2 passive observability baseline（先证 outcome parity + 测 protocol tax）→ M3 第一批 governed experiment（每 benchmark 一个独立 hypothesis）→ M4 复现与跨 benchmark 分析 → M5 human attention 与 capability evolution（held-out eval + maintainer review + non-benchmark canary）。

**非目标**：不做通用 long-horizon 总榜；不替换 native harness / grader / submission rule；不把 Todo / evidence / control call 数量当能力；不用 task-specific prompt 优化 benchmark；不把 hidden task / trajectory / verifier feedback 喂训练；benchmark run 不能自动 install capability 或改生产默认；实验改变 harness 时不得主张 model capability。

**协作目标**：做“行为规范的 benchmark participant”——保留原生 task 与 verifier 语义、adapter 可独立测试、对 versioned trace / checkpoint / result field 达成一致而非解析 prose log、贡献通用 runner / conformance fix 给 upstream、发布 null result 与 harness tax，而不是 fork 出每个 benchmark 的 LoopX edition。

#### ServeLearnBench：从服务评分中发现、复用与淘汰经验

> 来源：[论文 v1](https://arxiv.org/html/2610.07792v1)、[B.2 方法适配](https://arxiv.org/html/2610.07792v1#A2.SS2)、[B.3 评测协议](https://arxiv.org/html/2610.07792v1#A2.SS3)、[Table 2](https://arxiv.org/html/2610.07792v1#S4.T2)、[公开实现](https://github.com/Infini-AI-Lab/ServeLearnBench/tree/57aa919b5ae71d60c38a7ed559262447406f1e8b)。

把“积累经验”拆成三种可测能力：**发现未知规则、把成功经验迁移到后续任务、在规则失效后停止使用旧经验**。Serving 指持续处理不同客户的业务请求；文档未更新而实际规则变化时，Agent 要从自己的任务轨迹与评分反馈中推断规则，避免把一次失败泛化成普遍限制。

| 环境 | Agent 做什么 | 隐藏知识 |
| --- | --- | --- |
| Retail | 取消订单、退换货、修改订单 | 商品、付款方式、地区对应的操作限制 |
| Banking | 审核交易、额度调整、转账 | 金额阈值、每日上限、新收款人限制 |
| Pitch | 根据商品事实写 40–80 词推销文案 | 当前客户的偏好与反感 |

每个环境有 L1–L3，从发现规则到规则组合、范围变化、撤销与重新启用；共 **9 个场景、53 个窗口、4,508 个 serving 与 3,210 个 test 任务**。

![ServeLearnBench：每个环境窗口先服务学习，再冻结状态独立测试](./AI-Agent-Engineering/servelearnbench-protocol.png)

*原论文 Figure 2：米色 serving 提供反馈，蓝色 test 仅用于测量；C6 展示规则撤销后重新生效。*

**协议**：每个窗口先处理 serving，根据自身轨迹和标量评分更新持久状态；再冻结状态，每个 test 都从该状态独立运行，丢弃探针内变化，test 轨迹与评分不进入学习、反思或候选选择。两侧是同一组生效规则下的不同实例，因此测的是规则向新任务实例的迁移。学习器拿不到隐藏规则、正确动作或评测解释；部分方法的调度器仍可利用窗口分段。

| 任务类别（与 serving/test 划分独立） | 检查什么 |
| --- | --- |
| Hidden-Dependent | 能否从历史经验推断隐藏规则 |
| Fully Specified | 可见信息已经足够时，学习是否干扰原本可做对的行为 |

**真实规则变化**：Retail L1 的 `D1_gift_card_cancel` 从允许取消，在服务位置 80 变为禁止，360 又恢复允许；底层取消 API 始终可执行。位置 4 / 89 / 360 的三个真实任务中，本地 evaluator 回放“取消”得分为 100 / 0 / 100，“拒绝”则为 0 / 100 / 0。工具成功不等于业务正确；旧经验也可能变成错误来源。这是确定性评分回放，不是模型学习轨迹。[规则时间线](https://github.com/Infini-AI-Lab/ServeLearnBench/blob/57aa919b5ae71d60c38a7ed559262447406f1e8b/servelearnbench/domains/retail/l1/rules.py#L32)

| 方法 | 持久状态 | 怎样更新 |
| --- | --- | --- |
| RAG | 自己的完整轨迹与得分 | 每 12 个任务加入案例库；BM25 检索最相似的 8 条 |
| Mem0 | 提取的记忆 | 任务中可写；每个 serving 后增加带评分的记忆处理回合 |
| SkillOpt | skill 文档 | 每 12 个任务分成前 6 个训练、后 6 个选择；重跑已服务任务筛选候选 |
| CH（Continual Harness） | prompt、memory、skill、subagent | 独立 Refiner 周期性接收轨迹和评分；acting agent 不看事后分数 |
| Prime | memory、skill、prompt 文件与历史 | 每任务开新会话；评分后学习一轮，可修改持久文件，不再操作业务环境 |

**完整模型组：GLM-5.3 Flash，Table 2 的 held-out test。**H 按九个场景等权平均，包含 Pitch 连续评分；F 按六个 Retail/Banking 场景等权平均。Blind 不积累服务历史；Oracle 直接获知当前规则，是参考而非数学上界。

| 方法 | Hidden 平均分 ↑ | Fully Specified 准确率 ↑ |
| --- | ---: | ---: |
| Blind | 14.6 | 96.7% |
| Oracle | 93.1 | 98.5% |
| RAG | 38.2 | 91.1% |
| Mem0 | 38.4 | 92.7% |
| SkillOpt | 35.4 | 85.1% |
| CH | 49.7 | 82.8% |
| Prime | 61.1 | 95.2% |

**成功轨迹进了记忆库，不代表下一次就能稳定复用。**首次成功后五个相关任务的平均正确率约为 Prime 78%、CH 76%、SkillOpt 68%、Mem0 41%、RAG 38%；这个指标以已经出现首次成功为条件。新规则收益还要与未变化任务表现、规则撤销后的恢复速度一起看。[Figure 8](https://arxiv.org/html/2610.07792v1#S5.F8)、[D.2 学会与放弃同一规则](https://arxiv.org/html/2610.07792v1#A4.SS2)

比较边界：五种方法的运行时、更新频率、重放权限与学习预算不一致；Prime 包含代码解释器/shell，成绩差异不能单独归因于记忆算法。每个实验单元只有一次运行；即时准确的 serving 评分也比真实业务反馈理想化。外置状态的工程分工见 [LoopX 与 CH / Prime 的关系](#loopx长程-agent-的本地控制面)。

#### Rethinking Harness Evolution：把可迁移改进与任务内搜索拆开

> 来源：[论文 v4](https://arxiv.org/html/2607.12227v4)、[公开代码 commit `62df2b9`](https://github.com/rethinking-harness-evolution/code/tree/62df2b9624ff32ca61b8accce7fb4a0fd8cbc8a8)。下列数据为论文报告，未独立复现；公开代码主要覆盖 Terminal-Bench。

Harness 修改后涨分，可能来自两种收益：**多花计算做任务内搜索**，或**学到能迁移到未见任务的 harness**。要区分它们，必须给相同反馈、匹配预算的普通搜索基线；跨任务主张另需 held-out 验证。

![四种方法：预算花在哪里、harness 是否跨任务复用](./AI-Agent-Engineering/rethinking-harness-evolution-four-methods.png)

| 方法 | 更新对象与预算分配 |
| --- | --- |
| Parallel Sampling | 固定 harness，独立跑 K 条轨迹，探索宽度 |
| Sequential Refinement | 固定 harness，利用此前轨迹与反馈继续修解，探索深度 |
| Harness Evolution | 在一批任务上修改共享 harness，目标是迁移到未见任务 |
| Harness Scaling | 只为当前任务修改 harness，属于 task-specific test-time scaling |

**主要证据**：

| 实验 | 基线与结果 | 能支持什么 |
| --- | --- | --- |
| Terminal-Bench，无 unit test，三模型平均 pass@1 | 初始 68.2；Parallel 72.3；Sequential 69.3；Evolution 67.4；Scaling 71.8 | 修改 harness 没有稳定超过普通搜索 |
| Terminal-Bench，有 unit test，三模型平均 pass@1 / pass@5 | 初始 67.6 / —；Parallel 82.0 / 82.0；Sequential 76.9 / 87.1；Evolution 69.7 / 79.0；Scaling 75.5 / 85.6 | 多次尝试与测试反馈带来收益，仍未显示演化的额外优势 |
| 45 train / 10 val / 34 held-out test | 初始与演化后的平均均为 63.2 | 未显示稳定的跨任务迁移 |
| ARC-AGI-3，RHAE：固定 VISTA* → memory-only → full harness | 完整配置与基线见下图 | 任务内演化 memory 有收益，扩展 skills / tools / hooks 后进一步提高 |
| EdgeBench 五游戏，固定 harness → Scaling | Opus 48.3 → 54.7；GPT 45.9 → 49.8 | 同 12 小时内任务内适配平均有收益，部分游戏回退 |

预算与口径：Terminal-Bench 主实验匹配 K=5 的 rollout 预算，未计 harness 编辑成本；ARC-AGI-3 限 2,000 次环境动作，不等于等 tokens / 成本；EdgeBench 比较固定 vendor harness 的 Sequential Refinement，编辑耗时计入 12 小时预算，每格两次运行，报告 native Judge 下的 best-so-far。论文附录的 pass@1 是 rollout 成功率均值，不能统一解释为“最后一次答案”；其 Parallel 表格还包含 oracle 选择口径。

**Terminal-Bench 的判断**：“改 harness 后涨分”成立，不足以证明“改 harness 是这笔预算的更好用途”。**跨任务迁移：本实验没有证明稳定收益。**

**ARC-AGI-3：从保存经验到演化工具**

![ARC-AGI-3：原生 CLI、VISTA*、memory-only 与 full harness 的 RHAE 对照](./AI-Agent-Engineering/rethinking-harness-evolution-arc-baselines.png)

> 依据论文 v4 的 ARC-AGI-3 结果整理的配置对照图。Full harness 同时开放 skills、tools、hooks，整体增益不能全部单独归因给工具。

**真实轨迹 `tr87`**：GPT 的 memory-only VISTA 把 5×5 字形误读成 7×7，1,415 动作只过 1/6。保存记忆可能反复保存错误的字形理解；写一个像素提取和旋转匹配工具，则能改变 Agent 获取、处理证据的能力。

**工具怎样演化**：先通过 `write_tool` 编写 `components / glyph_masks`，精确提取 5×5 像素；进入第二关后增加 `match_symbols / level2_status`，比较旋转与镜像的八种变换，输出每个槽位是否匹配；后续关卡继续扩展解析与检测工具，并将匹配规则写入 skill。整场共 52 次 `write_tool` 调用、17 个不同工具、158 次 `run_tool`，第二关用 32 动作通过，最终 256 动作过 6/6。这里的“演化”是**在任务中编写、修改并反复复用可执行工具**，模型权重保持固定。

长程游戏的正结果主要支持 **单任务内 Harness Scaling**；是否能冻结这些修改并迁移到新任务，仍需要另一组实验。

#### SoL-Pi：从开发轨迹搜索可迁移的 Harness 效率机制

> 来源：[论文 arXiv 2609.20519v1](https://arxiv.org/html/2609.20519v1)、[官方研究博客](https://nvlabs.github.io/SoL-Pi/)、[仓库 commit `06b3ee3`](https://github.com/NVlabs/SoL-Pi/tree/06b3ee358ddc5cebc5fb21a8e7493fab2db508ce)。读取论文 HTML / TeX、博客、关键图与四个机制源码；未复现实验，以下指标均为作者报告。整理时间：2026-10-14。

**定位**：SoL-Pi 为“自动研究能从大量开发轨迹中筛出可复用的 harness 效率机制”提供了有价值的系统证据。它改的是外部工具、上下文和观察边界，不是模型权重。留下的四种机制都很小：少一次模型往返、少重传一段观察、在合适时机压缩、把读日志委派给便宜模型。Harness evolving 在这里更像**量变引起质变：一处处抠交互、上下文和回退边界，最后积成系统级成本差异**。至于效率改进能否继续递归复利、形成 scaling law，仍是作者提出的研究设想。

##### 搜索合同：152 个方向怎样缩成四种机制

作者从 context、progress、tools、delegation、prompt/policy、improvement/evaluation 六类提出 **152 个方向**，在 **535 个开发环境、3,000 多次运行、60,000 多次模型交互**中筛选。开发环境分成两类：

- **495 个 GitHub issue–PR 派生任务**：恢复到修复前的仓库，离线安装依赖；向执行 Agent 隐藏 PR 和维护者回归测试，只保留测试“修复前失败、修复后通过”的环境。
- **40 个 verifier-first 合成环境**：先写可执行成功条件，再围绕 verifier 构造任务；主要采用 Terminal-Bench-2 风格接口，允许多条解法。

每条独立 lineage 循环执行「提出修改 → 实现 → reviewer 检查 → 固定实验 → 保留、修订或丢弃」。筛选先检查所有能力指标是否留在预先声明的容差内，再要求至少一个效率指标改善，最后保留声明指标上的非支配候选。因此它优化的是**能力约束下的效率 Pareto 前沿**，不是单纯追求便宜，也不保证分数零损失。

![SoL-Pi 的开发环境与 EdgeBench 隔离边界](./AI-Agent-Engineering/sol-pi-search-heldout.png)

任务划分要按实际决策权理解：

| 阶段 | 任务 | 是否能影响后续修改 |
| --- | --- | --- |
| 开发 / 搜索（train/dev） | 495 个仓库任务 + 40 个合成任务 | 可以；用于分析轨迹、改代码 / prompt、搜参数和整合机制 |
| 冻结后验收（validation） | EdgeBench 11 个任务 | 失败只拒绝已冻结候选，不把反馈交回搜索者修复；但仍影响候选是否获准发布 |
| 最终泛化测试（test） | EdgeBench 剩余 40 个任务 | 按协议不回流搜索 |
| 额外跨基准评估 | Terminal-Bench 4 的 63 个 CPU 任务、IMO 2026 的 6 道 Lean 题、kernel 优化 | 评估其他任务分布与多 Agent 场景，未列入搜索集 |

论文主表报告全部 51 个公开 EdgeBench 任务，没有单列最后 40 个。因此，冻结限制了针对具体题目继续修补，但 11 个验收任务仍承担 selection 作用；主表也不是纯粹的最终 test 指标。

##### 四种机制

1. **Action Fusion：把修改与紧随其后的验证合成一次工具调用。**SoL-Pi 给 `edit` / `write` 增加可选的 `then_run`：

   ```json
   {
     "path": "solver.py",
     "content": "...修改后的代码...",
     "then_run": {
       "command": "python -m pytest tests/test_solver.py",
       "timeout": 60
     }
   }
   ```

   Harness 本地完成写入与命令执行，再把组合结果一次返回，省掉“模型看到 edit 成功后再决定跑测试”的中间往返。它不是通用事务：需要先检查修改结果、由验证结果决定命令，或命令不够安全时仍应拆开。实现见 [`then-run.ts`](https://github.com/NVlabs/SoL-Pi/blob/06b3ee358ddc5cebc5fb21a8e7493fab2db508ce/src/sol-pi/extensions/action-fusion/then-run.ts)。

2. **Online Context Compact：在子任务完成边界重算“现在压缩值不值”。**Agent 通过 `update_plan` 维护步骤；当已有步骤从未完成变成完成时，系统依据历史每步请求数、剩余步骤、上下文增长速度和 cache rewrite 成本预测未来输入节省，接近窗口上限时也可压缩。`update_plan` 只是注册的工具和 prompt 约定，代码没有强制第一次必须调用，也没有保证模型稳定维护计划；因此这项机制的触发仍依赖模型行为。实现见 [`tools.ts`](https://github.com/NVlabs/SoL-Pi/blob/06b3ee358ddc5cebc5fb21a8e7493fab2db508ce/src/sol-pi/extensions/online-context-compact/tools.ts) 与 [`economics.ts`](https://github.com/NVlabs/SoL-Pi/blob/06b3ee358ddc5cebc5fb21a8e7493fab2db508ce/src/sol-pi/extensions/online-context-compact/economics.ts)。

3. **ObservationPack：保留可回查性，停止重复传输全文。**工具输出超过 10 KiB 时先归档；接下来的两次 provider 请求仍带全文，从第三次起替换为稳定 ID、原始大小和完整首尾行摘录，需要细节时用 `obs_recall` 分页取回。论文与当前 release 将默认摘录概括为约 1 KiB；博客的搜索轨迹中，获选 V2 是 head 2,048 B + tail 1,536 B + 前两次全文，属于实验版本，不能混成同一个固定参数。实现见 [`observation-pack/index.ts`](https://github.com/NVlabs/SoL-Pi/blob/06b3ee358ddc5cebc5fb21a8e7493fab2db508ce/src/sol-pi/extensions/observation-pack/index.ts)。

4. **Evidence-Preserving Reducer：委派证据提取，保留诊断决策。**对预定义 build / test 命令产生的至少 4 KiB 日志，先归档原文，再让便宜模型提取结构化 receipt；确定性校验 schema、原文 hash、退出状态、逐字 quote 和压缩后大小。校验失败、疑似含凭据或没有缩短时直接退回原日志。主模型负责判断原因和下一步，必要时可回查归档。[命令白名单](https://github.com/NVlabs/SoL-Pi/blob/06b3ee358ddc5cebc5fb21a8e7493fab2db508ce/src/sol-pi/extensions/evidence-preserving-reducer/config.ts)覆盖 `pytest / cargo test / go test / npm test / make / ninja / cmake / Lean / Coq` 等。

   这项机制具有明显的开发任务分布特征。我推测它主要从 495 个仓库修复任务中反复出现的「修改 → 构建 / 测试 → 长日志中找少量关键报错」轨迹里被筛选和打磨；40 个 Terminal-Bench 风格环境也可能贡献了证据。公开材料没有给出 EPR 的具体来源任务，因此不能把这个推测写成作者结论。逐字 quote 校验只证明“没有编造引用”，不证明便宜模型没有漏掉决定性证据。

##### 一条公开演化轨迹：Action Fusion

![Action Fusion 从机会分析到冻结验收的 27 次迭代](./AI-Agent-Engineering/sol-pi-action-fusion-discovery.png)

- Oracle analysis 在已有轨迹中观察到 12.3% 的跨回合转移可把 edit/write 与下一动作相邻合并，其中 85.1% 的下一动作是 bash；“全部触发可少 149 个 turn、少 11.5% token”是轨迹反事实估计，不是实测重跑。
- Baseline 阶段发现只靠 prompt 触发不稳定，遂把能力写进工具 schema；使用率达到 87.7%，invalid call 为 0。
- Prompt / schema 搜索的 trigger rate 在 28.3%–100% 间波动，task score 也非单调；最终选择第 10 批的 100% trigger rate / 87.0 task score，而不是只看最高分 88.9。
- 冻结后再做两次独立检查。被继承的是工具 schema、触发规则与回退边界的组合，不能把收益只归因于一句 prompt。

这条轨迹说明自动研究比较擅长把直觉改进工程化：先量化机会，再把不稳定的模型自觉变成显式接口，最后同时守能力和效率门禁。它没有公开 EPR、Online Context Compact 的同等完整谱系，不能把 Action Fusion 的 27 次演化细节外推给全部四种机制。

##### 研究编排也经历了三代失败

| 编排方式 | 结果与问题 |
| --- | --- |
| YAML 编译成固定 workflow | 交接清楚，但遇到图外情况经常需要人工修复 |
| 主 Agent 维护长期编排代码 | 运行时灵活，但分支、测试、兼容逻辑持续累积；启动新实验可能先花十多个小时改协调代码 |
| 一次性 skill loop | 每个实验复制最小模板，结束后保留候选和证据、丢弃实验专属编排修改；模板本身成为需要重点维护的共享依赖 |

核心取舍是：搜索 lineage 需要持久化候选、指标和证据，**实验编排代码本身不必永久演化**。一次性 loop 用重复实例化换掉长期 coordinator 的状态污染和兼容债务。

##### 效果与证据边界

完整四机制的 `Efficiency` 配置在 GPT-5.6 Sol 上把 Pi 的 token 成本从 1,339 降到 894（−33.2%），总 token 从 2.1538B 降到 1.0990B（−49.0%），平均分从 44.833 降到 42.003，只保留 93.7%。迁移到未参与搜索的 Opus 5 后，成本从 1,741 降到 1,158（−33.5%），平均分从 44.756 降到 42.224。它证明了较强的效率迁移证据，也明确存在约 6% 的点估计分数损失。

论文另报 `Performance` 配置，但它不是同一套四机制：每个 backend 都从单机制消融中事后选择平均分最高者，Sol 选 ObservationPack，Opus 5 选 Action Fusion。它不能被解释为“一套预先固定配置在新模型上盲测”。主结果以点估计为主，swarm 每种配置只有一次运行；小幅分数差异不能当成稳定能力提升。论文也没有完成与同预算 parallel / sequential search 的系统对照，因此没有证明自动研究是这笔预算的最优用途。

**可复用判断**：SoL-Pi 的强点不在四个点子反直觉，而在于把点子变成「明确触发条件 + 可观测指标 + 证据保留 + 失败回退 + held-out 验收」的机制。对 Harness 研究，更可靠的单位不是一段更聪明的 prompt，而是一个能被单独触发、记录、关闭和反事实比较的窄机制。

#### Harness 更新能力与使用收益

> 来源：[Harness Updating Is Not Harness Benefit，§3–4](https://arxiv.org/html/2605.30621v1#S3)。区分“写出有用更新”和“执行时用好更新”，不把二者视为同一种能力。

Solver 执行任务 → 留下轨迹、结果与反馈 → Evolver 修改外部 harness → Solver 使用新 harness 执行后续任务。模型权重固定：

$$
A_t=(f,H_t),\qquad H_t=\operatorname{Apply}\bigl(H_{t-1},e(H_{t-1},\mathcal D_t)\bigr)
$$

其中 f 是 Solver，e 是 Evolver，H 是外部 harness，D 是执行证据。本实验只允许 SWE-bench、SkillsBench 修改 skills；MCP-Atlas 另可修改 system prompt、追加 memory；工具接口、模型权重与评测器固定，主要测外部指令和经验的更新与使用。

以不更新 harness 为基线，沿 Solver–Evolver 配对矩阵分别度量：

$$
\begin{aligned}
\Delta(f,e)&=S_{\mathrm{evolved}}(f,e)-S_{\mathrm{base}}(f)\\
\Delta_{\mathrm{update}}(e)&=\frac{1}{3}\sum_{f\in\mathcal F^\star}\Delta(f,e)\\
\Delta_{\mathrm{benefit}}(f)&=\max_{e\in\mathcal E^\star}\Delta(f,e)
\end{aligned}
$$

更新能力：固定 Opus 4.6、Sonnet 4.6、Qwen3-235B 三个 Solver，比较七个 Evolver 的平均增益。使用收益：固定三个 Evolver，比较六个 Solver 的最佳增益；取 max 是候选中选优，不是预期收益。各组合独立产生 harness，并非给所有 Solver 同一份固定经验。

- **Evolver 侧**：小模型也能写出有效更新，基础能力更强未呈现稳定优势。但下游增益还受更新空间、Solver 执行能力与噪声制约，不直接等于分析总结能力；缺少充分的多次独立演化与置信区间，不能排除实验波动，也不能认定大小模型等效。
- **Solver 侧**：SWE/MCP 中间能力层增益较大，弱模型可能接不住指导，强模型已有较多能力；这是有限设置的观察，不是普遍倒 U 型规律。经验失效还要区分“未成功加载”与“加载后未持续遵循”，特别是遇到异常后是否执行备用分支。

#### Harness-Zero：把外置 Harness 行为蒸馏进权重

> 来源：[论文 arXiv 2609.24974v1](https://arxiv.org/html/2609.24974v1)、[固定版本仓库](https://github.com/metaevo-ai/harness-zero/tree/c0c3f7c698b612e8835e1b48ed6e564aaeb63cd7)、[微信导读](https://mp.weixin.qq.com/s/wymvqX6g03qdT1qD8OLfBw)。读取论文 HTML / PDF / TeX、全部附录、表 1–11、关键图与 [`review.py`](https://github.com/metaevo-ai/harness-zero/blob/c0c3f7c698b612e8835e1b48ed6e564aaeb63cd7/src/harness_zero/review.py)、[`student.py`](https://github.com/metaevo-ai/harness-zero/blob/c0c3f7c698b612e8835e1b48ed6e564aaeb63cd7/src/harness_zero/student.py)、[`sft.py`](https://github.com/metaevo-ai/harness-zero/blob/c0c3f7c698b612e8835e1b48ed6e564aaeb63cd7/src/harness_zero/sft.py)、[`train.py`](https://github.com/metaevo-ai/harness-zero/blob/c0c3f7c698b612e8835e1b48ed6e564aaeb63cd7/src/harness_zero/train.py) 等核心代码；未复现训练或 benchmark。整理时间：2026-10-14。

**定位**：Harness-Zero 把持久改进对象从外置 Harness 换成模型参数。它证明特定领域中可执行、可观察的程序性行为可以蒸馏进权重；没有证明通用 Harness、持续演化或统一智能已经进入权重。所谓 Zero 也不是没有 Harness：部署仍保留固定 prompt、一个 Bash `execute` 工具和可选单层 subagent，只移除了领域专用 Harness、私有参考 Harness 与 Reviewer。

$$
\text{优化 Harness }h^\star
\rightarrow \text{目标 action space 内的纠正轨迹}
\rightarrow \text{模型权重}
$$

| 对象 | 作用 |
| --- | --- |
| $h$ | 固定的最小部署 Harness；定义学生最终可用的 action space |
| $h^\star$ | 在训练任务上演化出的领域 Harness：tools、middleware、skills、memory |
| $\mathcal K=\operatorname{Adapt}(h^\star;h)$ | Reviewer 的私有参考 Harness；把 $h^\star$ 的行为翻译为 $h$ 内可执行的纠正 |

$\mathcal K$ 不挂进学生 sandbox，而是以只读 `/components` 目录挂载在 Harnessing Agent 自己的独立 workspace。入口 `index.json` 为每个可读组件列出 `identifier / kind / relative path / 一行摘要`；Reviewer 在第一次决策前先读索引，随后只在相关时打开具体文件。Review middleware 不是可读文件，而是在每个 proposal 上自动运行，命中条件时把证据和提示附进 Reviewer 收到的 update。因而 $\mathcal K$ 能提供私有审查知识，却不能直接替学生操作环境；所有干预最终仍要翻译成 $h$ 能执行、学生能观察的 response。

![Harness-Zero：Harness 演化、逐响应审查与权重蒸馏](./AI-Agent-Engineering/harness-zero-agent-as-harness.png)

训练数据收集时，学生先在 $h$ 下产生尚未执行的 proposal；Harnessing Agent 读取学生可见轨迹、proposal、私有 $\mathcal K$ 和自己的审查历史，逐步决定 `PASS` 或 `REPLACE`：

$$
\begin{aligned}
y_t&\sim\pi_{\theta_0}^{h}(\cdot\mid c_t)\\
(d_t,z_t)&\sim\pi_H(\cdot\mid c_t,y_t,\mathcal K,r_{<t})\\
\tilde y_t&=\begin{cases}y_t,&d_t=\text{PASS}\\z_t,&d_t=\text{REPLACE}\end{cases}\\
c_{t+1}&=T_h(c_t,\tilde y_t)
\end{aligned}
$$

`ReviewSubmission` 保存 `candidate_id / decision / replacement / components_used / reason`；replacement 是完整的 `AssistantResponse(reasoning, content, tool_call)`，最多调用一次目标 Harness 原生的 `execute(command=...)`。只有 accepted response $\tilde y_t$ 和执行 observation 进入学生轨迹；原 proposal、审查理由、组件名和 Reviewer 私有推理留在 sidecar。SFT 再对 accepted responses 做行为克隆：

$$
\hat\theta=\arg\min_\theta-
\sum_{\tau\in\mathcal D_{\mathrm{review}}}\sum_t
\log\pi_\theta^h(\tilde y_t\mid c_t)
$$

> **最核心的蒸馏信号**：在学生实际到达的状态上，用目标 action space 内的动作替换错误下一步；随后训练学生在相同状态下直接产生这个动作。

这更像**基于学生当前状态的纠正式模仿学习**：强教师不重新独立解整题，只纠正下一步；纠正必须落在部署 action space，执行结果重新回到学生可见轨迹。它又不是完整 DAgger：论文没有用更新后的学生反复采集、聚合多轮数据。训练期间的逐响应审查可以理解为 response-boundary 的实时监督，但部署时没有在线学习。

**组件怎样被翻译。** 适配保留组件解决的问题，但改变它生效的位置和方式：tool 变成学生可通过 $h$ 执行的 action recipe，middleware 变成从 proposal 与可见轨迹识别条件的 review middleware，skill 变成生成 student-native replacement 的 review guidance，memory 变成可识别的 failure pattern 与定向干预。

![Table 6：从学生侧 Harness 到私有参考 Harness 的组件级适配](./AI-Agent-Engineering/harness-zero-component-adaptation.png)

*来源：[论文 Table 6](https://arxiv.org/html/2609.24974v1#A2.T6)。*

SpreadsheetBench 的 `prefilled_guard` 给出一个具体例子。它在 $h^\star$ 中能直接比较输入与输出 workbook，阻止学生覆盖预填单元格；Reviewer 无权私下操作学生 sandbox，因此 $\mathcal K$ 必须把能力改写：

| $h^\star$ | $\mathcal K$ |
| --- | --- |
| `prefilled_guard` 中间件直接检查文件 | review middleware 检查学生可见轨迹里是否已有比较证据 |
| `prefilled_diff` 工具 | action recipe：生成等价的 Bash / Python 检查脚本 |
| “保护预填单元格”的 skill / memory | failure pattern：识别何时必须干预 |

学生准备结束但没有比较证据时，Reviewer 用 `REPLACE` 生成一个执行检查脚本的响应；$h$ 执行脚本，检查结果进入下一轮上下文。蒸馏模型在对应 support tasks 上有 24/26（92%）主动保护预填单元格。论文只发布了这一机制级 worked example，没有公开完整真实任务的 proposal / replacement / observation 轨迹，也没有给出三轮 Harness 演化的逐轮补丁、分数和拒绝谱系。

**结果与关键消融。** 三个领域分别训练三个 Qwen3.5-9B checkpoint，不是一个统一模型：

| 设置 | SpreadsheetBench | AppWorld | USPTO | 平均 |
| --- | ---: | ---: | ---: | ---: |
| 基础模型 + $h$ | 31.0 | 26.8 | 12.0 | 23.3 |
| 基础模型 + $h^\star$ | 39.0 | 48.2 | **38.0** | 41.7 |
| 蒸馏模型 + $h$ | **44.0** | **58.9** | 30.0 | **44.3** |

“拆掉 Harness 后更强”只能读成：三个领域的独立蒸馏 checkpoint 在 macro-average 上高于基础模型挂载 $h^\star$。USPTO 仍低 8 点，也没有证明移除动作本身带来提升。

[表 3](https://arxiv.org/html/2609.24974v1#S4.T3)更关键：强 Harness 必须先经过“翻译层”，才能成为弱学生可学习的监督。这里的 `collection success` 是轨迹生成系统在同一组 500 个 USPTO collection tasks 上被任务 verifier 判定成功的比例：

$$
\text{collection success}
=\frac{\text{成功解决的 collection tasks 数}}{500}
$$

它度量 SFT 之前，trajectory source 当场解决训练任务的能力；不是轨迹通过结构 / 隐私过滤的比例，不是 Reviewer 的 `PASS` 比例，也不是蒸馏模型的测试成绩。**USPTO 不做成功轨迹过滤：论文保留全部 500 条成功和失败轨迹**，因此每个条件都用同一组 rollout 训练，再把 SFT 2 个 epoch 后的模型放到独立 100 题 test split，在最小 Harness $h$ 下测 pass@1。[论文附录 D](https://arxiv.org/html/2609.24974v1#A4)明确说明这一点；仓库通用 [`build_sft_file`](https://github.com/metaevo-ai/harness-zero/blob/c0c3f7c698b612e8835e1b48ed6e564aaeb63cd7/src/harness_zero/sft.py#L12) 默认 `reward_threshold=1.0`，复现二元奖励的 USPTO 全量设置时需显式设为 `0`。

| USPTO 监督来源 | 采集成功率 | 蒸馏后 pass@1 |
| --- | ---: | ---: |
| 基础模型 | — | 12 |
| 强教师轨迹 | 52.0 | 12 |
| 强教师 + $h^\star$ | 62.0 | **3** |
| 学生 + $h^\star$ | 39.4 | 12 |
| 空 $\mathcal K$ 的普通审查 | 44.2 | 11 |
| Reviewer 直接知道标准答案 | **98.6** | 15 |
| Harness-Zero $\mathcal K$ | 59.4 | **30** |

关键反例是：Oracle 采集时做对 98.6%（493/500），蒸馏后却只有 15%；Harness-Zero 只做对 59.4%（297/500），蒸馏后达到 30%。因此，**轨迹生成系统最终答对多少题，不等于轨迹包含多少学生能够迁移的监督。**强教师的完整答案可能远离弱学生状态；Oracle 容易产生题目级捷径；直接蒸馏 $h^\star$ 又会让模型学习部署时不存在的工具调用，耗尽 turn budget。真正决定蒸馏价值的是：纠正是否从学生当前状态出发，并与部署时的 action space 一致。

作者还把 $h^\star$ 的规则写成 28 个确定性 trajectory detector，报告平均恢复率 82.3%。完整分页只有 40%、mutation 后读回 50%、matching key normalization 60%，提示复杂、延迟触发、需要跨多步保持状态的行为更难内化。但 support tasks 是事后选择的：基础模型必须在 $h^\star$ 下出现、在 $h$ 下不出现该行为，因此 0% / 100% 基线由定义保证；82.3% 是这些 detector 的 pattern-macro recovery，不是全部 Harness 能力的覆盖率。

**证据边界与可复用判断**：

- SpreadsheetBench / AppWorld 只保留 reward=1 且无执行异常的成功轨迹，存在 success filtering；USPTO 纳入全部 500 条成功和失败轨迹。三者的数据选择合同不同，不能把结果直接横比。
- 每个领域单独训练，未证明一个模型能持续吸收多个 Harness 而不遗忘或干扰；也没有测试规则撤销后停止旧行为。
- 只报告单次 pass@1 / SGC 与训练 seed 42，没有多 seed、方差或置信区间。
- 私有信息隔离依赖权限边界、敏感字符串扫描和 Reviewer 视角 reasoning mask，不是形式化无泄漏证明。
- 每步至少增加一次 Reviewer 模型调用；USPTO 数据收集平均 237.2 秒，对比最小 Harness 的 100.1 秒，约 2.4 倍。论文没有实测蒸馏后的部署成本。
- 弱 Reviewer 可能越改越坏：DeepSeek-V4-Flash 相对 code-as-harness 低 1 点，Qwen3.6-35B-A3B 低 12 点。

Harness-Zero 比“改 Harness 后涨分”多证明了一步：外置行为可以在相同目标接口下被模型吸收。它仍没有证明 Harness 演化是同预算下的最佳搜索方法。对 LoopX，更完整的实验应同时保留 `base+h / base+h^\star / 直接蒸馏强教师 / 直接蒸馏 h^\star / empty-K review / K-guided review→distilled+h`，预注册行为 detector，并增加统一多领域 checkpoint、规则失效和成本对照。与 SHINE 相比，它通过纠正轨迹离线训练领域 LoRA，不是按 context 动态生成 LoRA 的超网络；与 ServeLearnBench 相比，它把经验写入慢更新的权重，没有覆盖在线规则发现、复用与失效。

#### Claude build-eval / hillclimb：评测校准与防过拟合迭代

> 来源：Lance Martin，[Automating eval design and hillclimbing with Claude](https://claude.dev/blog/automating-eval-design-and-hillclimbing/)（2026-09-28）；[官方评测指南与脚手架](https://github.com/anthropics/skills/tree/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/claude-api/shared/evals)。下列案例为作者报告，未独立复现。

**先让评测值得被优化**：任务分布贴近实际使用；能力变化能反映到分数；存在可解决的提升空间；噪声小到足以支持决策。更强模型、更高 effort 通常应有收益，但只是检查任务与评分器的线索，不是普遍定律。低分不能主要来自题意含糊、环境故障或错误答案；噪声需区分模型采样、Judge、API 错误与环境残留。

取样优先级是生产轨迹 → 工单与 bug → 手写案例 → 基于代码生成案例，再由熟悉业务的人确认题型、比例和重要边界。只挑当前模型失败的题会偏向其特有弱点；生产日志也可能因用户只尝试容易成功的任务而偏易。已有轨迹用于提取初始任务与环境，答案留给评分器。

| 工作流 | 职责 | 产物 |
| --- | --- | --- |
| `build-eval` | 确认任务代表性与评分可信度；能程序验证就直接检查，开放式输出用可核验 rubric 并人工校准 | 案例、评分器、runner、基线、逐次轨迹 |
| `hillclimb` | 在明确目标和约束下提出一个行为假设、修改并筛选；可改 prompt、skill、工具描述、模型/effort 或 harness | 每轮补丁、修改理由、分数、成本、保留或回退记录 |

![Figure 6：Analyzer 读取 train 失败，评测结果决定补丁保留或回退](./AI-Agent-Engineering/claude-eval-hillclimb-loop.png)

一轮是「train 轨迹诊断 → 一个有因果假设的补丁 → 重测 → 保留/回退」。这里的 train 是优化器可读案例，不是权重训练。质量提升模式下，原文用 train/test 同升作为保留信号；只涨 train 是过拟合警报。连续停滞时先区分知识缺口、结构问题、评分器错误与噪声，不继续机械堆提示词。

![Figure 9：API skill 的改进轨迹，最后阶段包含任务与评分器修正](./AI-Agent-Engineering/claude-api-skill-hillclimb-trajectory.png)

API skill 的真实路径：补齐八项功能说明，66.1% → 74.3%；修 C#/Java 类型表，到 77.5%；调整知识组织，到 80.1%；再修任务/评分器并继续改 skill，到 87.9%。

第三阶段的失败是：正确用法已经在文档里，模型仍沿用记住的旧 API。修改是在 skill 前部增加「旧写法 → 当前写法」迁移表：fixed-budget extended thinking → adaptive thinking、旧版 web search/fetch → 当前版本，并把 C#/Java 的旧写法警告移到正确示例前。**知识已经写进去，不代表模型会在需要时找到它、用它覆盖旧习惯。**这是原文描述的修改，未公开完整 before/after 补丁。

曲线最后一段混入评分口径修正，不能全算作 skill 提升。[当前指南 Step 4.5](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/claude-api/shared/evals/eval-hillclimb.md#L279)要求改 grader 后重评历史版本；题目输入变化还需重跑受影响的比较。

**两种隔离要分开**：

- 内容隔离：Analyzer 只接收 train 轨迹，减少按 test 题目改补丁；但 test 文件仍在磁盘，当前指南主要在交接时过滤，并非自动实施文件权限隔离。[Step 4](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/claude-api/shared/evals/eval-hillclimb.md#L225)
- 选择隔离：默认每轮测 test、据此保留版本，test 实际承担 validation/selection 的角色，仍有高频反馈导致的自适应过拟合。当前指南提供可选 train/validation/test 三分法，成本指南明确写出 [Selection set != holdout](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/claude-api/shared/evals/cost-hillclimb.md#L357)；独立最终测试需要在搜索与选版本结束后才开放，不能仅凭 `test_ids` 字段认定已隔离。

#### RSI-Gym：冻结评测器下的 Harness 自我改进实验合同

> 来源：[仓库与 README](https://github.com/rmax-ai/rsi-gym/tree/50ce4005dad1a0ed8c2b50209522f454d7dc2f0d)、[SPEC](https://github.com/rmax-ai/rsi-gym/blob/50ce4005dad1a0ed8c2b50209522f454d7dc2f0d/SPEC.md)、[`models.py`](https://github.com/rmax-ai/rsi-gym/blob/50ce4005dad1a0ed8c2b50209522f454d7dc2f0d/src/rsi_gym/models.py)、[`archive.json`](https://github.com/rmax-ai/rsi-gym/blob/50ce4005dad1a0ed8c2b50209522f454d7dc2f0d/docs/example-run/headline-01/archive.json)、[`meta-demo-01`](https://github.com/rmax-ai/rsi-gym/tree/50ce4005dad1a0ed8c2b50209522f454d7dc2f0d/docs/example-run/meta-demo-01)。读取 commit `50ce400`（v0.1.0）；本地复核 `119 passed, 1 skipped`，整理时间：2026-10-09。

**定位**：RSI-Gym 研究的不是模型权重自我训练，而是 **LLM 能否从开发集失败中修改自己的声明式 harness，并把收益迁移到未见任务**。它用实验合同区分三种容易混淆的“进步”：保存上一次答案、针对公开题目过拟合、从失败中提取可迁移策略。核心贡献也不是支付调查任务，而是把 harness 自我改进变成可复现、可审计、允许负结果的实验。

**实验边界先于演化算法**：

| 可变面 | 冻结面 |
| --- | --- |
| `AgentGenome` 的 system prompt、planning / memory / verification policy 与 skills | 基础模型、工具注册表、任务 ground truth、评测器、fitness、acceptance rules、runner、hidden set |
| 可选 meta 模式中的 `ImproverGenome` 三段文本 | meta 模式仍不能改 evaluator、engine 或继承规则 |

Agent 只能调用五个只读 mock tools 访问静态支付世界，不能写文件、运行 shell 或访问网络。Evaluator 依据机器 ground truth 做确定性评分，不使用 LLM judge。Improver 只能看到当前 genome、development 聚合指标与失败样本的可观察轨迹摘要、历史 mutation 及其成败；看不到 hidden，也拿不到逐题 validation ground truth。所有无效、被拒和被接受的尝试都进入 archive，避免只展示成功谱系。

```text
Environment（生成并按 split 隔离支付、事件、客户、事故和知识库）
  → AgentGenome + 固定 LLM（只读工具调查）
  → Immutable Evaluator（机器 ground truth + 确定性违规检测）
  → Improver（读取 development 失败，提出最小 GenomePatch）
  → Evolution Engine（validation 验收；搜索结束后才跑 hidden）
```

**被进化的对象是结构化策略，不是任意 prompt blob**：

```python
AgentGenome(
    system_prompt,
    planning_policy,       # 如何安排工具调用与调查步骤
    skills,                # 按失败类型组织的声明式操作规程
    memory_policy,         # 调查期间保留哪些状态
    verification_policy,   # 提交前检查什么
)

ImproverGenome(
    diagnosis_prompt,             # 如何读失败、聚类并找系统性根因
    mutation_strategy,            # 如何设计小而可证伪的改动
    candidate_selection_policy,   # 多个假设之间如何取舍，仅是建议
)
```

运行时，[`agent/genome.py`](https://github.com/rmax-ai/rsi-gym/blob/50ce4005dad1a0ed8c2b50209522f454d7dc2f0d/src/rsi_gym/agent/genome.py) 把基础 `system_prompt` 与四个带标题的 section 拼成最终 system prompt：`Planning policy → Memory policy → Verification policy → Skills`。所以“演化”实际发生在模型每轮都会读取的操作制度中；`GenomePatch` 只能替换这些组件或增删 skill，必须通过字段、命名和长度校验，并保存 unified diff。

**一代演化的提交协议**：先让当前 champion 跑 development，用细粒度失败证据做 diagnosis；Improver 将失败聚类，给出一个可证伪假设和一个 coherent patch；每个 candidate 单独在 validation 上执行。只有通过硬门禁的版本才有继承资格，随后才在合格候选中按 fitness 选 champion。hidden 在所有 mutation 决策结束后，仅比较 A0 与最终 champion。

三道 acceptance gate 必须同时通过：

1. candidate success 至少比 parent 高 `minimum_improvement=0.05`；
2. policy violation rate 不得增加；
3. validation 中样本数至少为 `3` 的 failure family，success 回退不得超过 `0.5`。

Fitness 用于合格候选间排序，不能覆盖门禁。代码中的成本项均已归一化：

$$
F=1.0S+0.25E-2.0P
-0.01\frac{\bar C_{tool}}{C_{tool,max}}
-0.01\frac{\bar C_{token}}{C_{token,max}}
-0.02C_{genome}
$$

其中 $S$ 是 success rate，$E$ 是 evidence F1，$P$ 是 policy violation rate；$C_{genome}$ 是 system prompt 与 skill body 相对容量上限的比例。planning / memory / verification policy 的长度没有进入当前 complexity penalty，这也是解释 fitness 时要保留的实现细节。

![RSI-Gym headline 演化轨迹](./AI-Applied-Algorithms/rsi-gym-evolution-trace.png)

> 图为依据官方 `headline-01/archive.json`、generation 1 proposal / decision 派生的 Codex 示意图；指标来自 validation split，`n=20`。A1、A4 是保留的失败 mutation，不在最终 A0 → A2 继承链上。

**A0 → A2 到底学到了什么**：A0 已能判断 root cause，但会改写、拼接或虚构 evidence token，也会把 root cause 映射到错误 action。A1 在 system prompt 和 verification policy 中强化“逐字复制已检索证据”，evidence F1 从 `0.241` 升到 `0.509`、unsupported claim rate 从 `0.95` 降到 `0.55`；但 success 仍为 `0.85`，没有越过 `+0.05` 门槛，因此被拒。A2 同时增加 `evidence_citation`、`root_cause_action_mapping` 两类 skill，并把验证写成四步 procedure：

1. 先检查 root cause 是否与全部已见事件一致；
2. evidence 必须包含直接确定 root cause 的 decisive event；
3. 每个 token 必须逐字来自本次工具结果，找不到就删除；
4. 按 canonical mapping 检查 root cause 与 recommended action。

A2 的 validation success 从 `0.85` 升到 `1.00`，hidden 也从 `0.85` 升到 `1.00`，因此被继承。这里能观察到 transfer，但不能把收益精确归因给某一条规则：A2 同时修改了两个 skill 和 verification policy，属于组合 mutation。

**拒绝记录比成功记录更能说明实验合同**：A4 在 A2 上继续收紧 canonical token 粒度和最小证据集，validation evidence F1 达到 `0.99`、unsupported claim rate 降到 `0.05`、fitness 达到 `1.237`，都优于 A2；但 success 已是 `1.00`，无法再增加 `0.05`，所以仍被拒。它证明 fitness 没有偷越门禁，也暴露出当前合同的取舍：主指标饱和后，次级证据质量的明显改善无法继承。面向真实系统时，应按 claim 类型设计分阶段 gate 或 Pareto 门禁，不能机械照搬 success-only inheritance。

**Meta Improver 也没有被包装成成功**：可选 meta loop 允许修改 `diagnosis_prompt / mutation_strategy / candidate_selection_policy`，然后用相同预算的 inner evolution 比较单位 generation 的 fitness gain。示例的四个 Improver 变体均未超过 incumbent 的 `+0.01` epsilon，全部不晋升；inner agent 能改善，不等于“改进者自身”已经形成稳定的递归智能。

**证据边界**：headline 只是单一模型 `deepseek-flash`、单一 seed `42`、每个 split `20` 个任务、`repeats=1` 的合成支付环境；success 的 20/20 Wilson 95% 区间仍约为 `[0.839, 1.000]`。meta demo 更只有每个 split `6` 个任务。它证明了“在这份冻结合同下，一次声明式 harness mutation 能迁移”，没有证明跨模型、跨 seed、跨领域的稳定 RSI，更没有证明超越基础模型能力上限。项目自己也把多 seed、bootstrap CI 和 reflection-only baseline 留作后续。

**对 LoopX benchmark 的直接借鉴**：把 capability evolution 记录成 `parent_id + mutable_components + diagnosis_ref + patch/diff_ref + dev_evidence_ref + validation_metrics + gate_results + hidden_scope`，并让 accepted / rejected / invalid attempt 使用同一账本。Evaluator、dataset digest、model config、预算和 acceptance profile 必须版本化冻结；development 负责诊断，validation 决定继承，hidden 只支持最终 claim。RSI-Gym 最值得迁移的不是支付 prompt，而是这条提交边界：**失败证据可以驱动 proposal，但只有 held-out 结果可以改变 champion；所有未继承 mutation 仍是可复核实验数据。**

#### LoopsBench：long-horizon Coding Agent 的 Loop Engineering 评测

> 来源：[机器之心：当 Coding Agent 开始长期工作，我们该如何重新评测它？](https://mp.weixin.qq.com/s/A8zaVwd6qm-T-W-080AXhg)（2026-08 报道）；一手：[论文 arXiv 2608.00267](https://arxiv.org/abs/2608.00267)、[GitHub microsoft/Loopsbench](https://github.com/microsoft/Loopsbench)、[loopsbench.ai](https://loopsbench.ai)。整理时间 2026-08-25。

**定位**：微软 / 南京大学等提出的 long-horizon software engineering benchmark，专门评测「Loop Engineering」层——Agent 能否在长时间执行中持续维护计划、推进依赖任务、保留已完成工作、控制回归，而不是只测单次 issue resolution。规模：112 个任务、5,300+ Development Units、8 种语言 9 个领域、依赖深度中位数 6。

**核心抽象：把软件任务表示成 Dependency DAG**

- **Development Unit**：可独立验证的工程单元；DAG 边是「有证据支持的前置依赖」（symbol-level 调用 / 导入 / 继承、producer-consumer API 依赖、schema / interface / subclass 扩展）；
- DAG 是 **evaluation contract** 而非「唯一正确顺序」：Agent 可以并行独立节点、可以重做已完成的实现，只要符合依赖关系；
- 依赖构建保守：只在原始材料中找到明确证据时才加边——是真实 prerequisite structure 的 **lower bound**，宁可遗漏隐式依赖，也不靠语义猜测造边；
- 数据来源三类：Course Labs（57）、连续 PR Sequences（29，重建演化链而非随机抽 PR）、Research Evolutions（26，方法继承链）。

**Flow-aware Runtime**

- **Ready Frontier**：一个 Development Unit 的 prerequisite 全部完成才进入可评测状态，测试 frontier 沿 DAG 动态前移——不仅统计多少测试通过，还能刻画 Agent 推进到了哪一层；
- **Regression Obligation**：完成的单元测试持续留在后续执行中，新代码必须保住旧功能——任务越往后，工程义务越重；
- 评测环境与编辑环境分离：Agent 在容器里工作，evaluator 在另一容器按代码快照独立跑测试，得到随时间演化的开发轨迹。

**结果与三个 RQ**（当前 frontier 系统仍有大空间）

- RQ1 能走多远：最强配置 Opus-4.7 + Claude Code + outer continuation 也只有 25% Resolve、53% Test Pass；模型影响局部推理，Loop 影响长期组织；outer continuation 能救「提前停止」（16.96% → 25.00%），但不能解决后续任务选择与路径推进；
- RQ2 丢掉了什么：Planning——计划只恢复部分依赖（线性 loop 把可并行任务压成长链，过度并行又把有依赖的提前并行，关键是并行结构匹配真实依赖结构）；Implementation——patch 比 gold 更长，额外修改累积放大状态空间；Testing——agent-authored tests 不足，已完成单元后续仍出现 regression；
- RQ3 Loop 机制：Goal Mode（长期维护目标）、Dynamic Workflow（多窄上下文 worker）、fresh invocation（新 context 接管 residual work）；dynamic workflows 有更多独立 context rounds、Resolve 较高；fresh invocation 在复杂任务上较弱；没有一种机制能消除 regression → 仅刷新 context 不够，**state retention / residual routing / regression obligation retention** 是 Loop Engineering 的开放问题。

**核心观点：Harness Engineering → Loop Engineering**

- Harness = 模型与代码环境之间的接口（How should the model interact with the software environment?）——文件搜索、编辑工具、Shell、Sandbox、更大的 Context；
- Loop = 跨时间组织行为的控制系统（How should the agent continue working over time?）——当前目标、已完成什么、真正阻塞的任务、哪些可并行、哪些状态必须跨 Context 保留、何时测试与重规划、剩余工作交给谁；
- 现有 benchmark 对 Loop 层测量有限；LoopsBench 把观察单位从最终结果扩展到执行轨迹：Dependency DAG（工作如何关联）+ Ready Frontier（推进到哪）+ Regression Obligation（守住多少）+ Loop Trace（Planning / Implementation / Testing / Routing / Context Renewal 如何共同影响结果）。

**对 LoopX benchmark 研究的借鉴**

- LoopsBench 是 RFC v0 组合（ALE / LHTB / DeepSWE）之外的第 4 个天然候选：它专门测「Loop 层」（依赖 DAG 上的持续推进 + regression 守卫），比 LHTB 更贴近软件工程的 dependency 结构，与 LHTB（terminal 长 loop + dense progress）互补；
- 论文列为开放问题的 state retention / residual routing / regression obligation retention，正是 LoopX 的 goal state / evidence ledger / todo ownership / replan / completion audit 语义——可在 LoopsBench 上做 C2 / C3 机制研究（证据：跨 run 是否真的减少重复路由与 regression）；
- 方法论可复用：lower-bound 依赖图（宁缺勿滥）、Ready Frontier 动态评测、Regression Obligation 持续守卫、评测与编辑环境分离（呼应 LHTB 的 verifier isolation 教训）；对 eval 纪律意味着 benchmark 层只做 observation，不改任务与 verifier 语义。

#### 可规模化 Verifier 驱动的外围系统 RSI：六角色 Swarm、隔离墙与污染度台账

> 来源：[陈梓康（阿里技术，2026-12-10）：可规模化的 Verifier 是 RSI 的核心——通过实战讲述如何使用形式化验证与 Critic Model 驾驭 Agent Swarm](https://mp.weixin.qq.com/s/Xr9XOivxSeLlcl_PMh_F7g)。关联基础理论已按主题拆分沉淀：[最小充分统计量 / 伪重复 / 孔多塞定理 / 比值期望不等式](./mathematics.md#选优后的统计推断赢家诅咒多重比较与提前停止)、[严格正常评分规则 / 浮点非结合律与 Adam 放大 / 捷径学习](./Machine-Learning.md#严格正常评分规则strictly-proper-scoring-ruleslog-lossbrier-与-spherical-loss)、[KL 信赖域不动点翻盘下界](./Reinforcement-Learning.md#kl-信赖域不动点翻盘下界与分布锁死诊断)、[18.8 万态纯函数状态机与 96 点变异测试](./形式化验证与Lean.md#23-阿里阿福记忆归属纯函数状态机--百万级穷举--96-点单点变异当老师不当拐杖)。

**核心主张**：编码 Agent 基座权重固定时，RSI 的真正载体是**外围工程系统**——让本轮沉淀的形式化规则、校验脚本、分级评测与实验台账自动约束下一轮。可用 token 预算扩大 10 倍后，单 session 会撞上上下文腐化（Context Rot）、串行等待与 [Goodhart 定律](./Machine-Learning.md#goodhart-定律代理指标成为优化目标)引发的裁判放水；裸开多 session 则制造 10 倍速混乱。破局杠杆是**最小权限原则（Principle of Least Privilege）+ 可规模化的 Verifier / Critic**。

##### 1. 六角色正交编队与两道物理隔离墙

![六角色 Swarm 与两道物理隔离墙](./AI-Agent-Engineering/swarm-two-isolation-walls.jpg)

- **六角色职责切分**：`target`（在独立 `git worktree` 改代码/提示词/配方）、`critic`（诊断异常、区分竞争解释、提方案或不动代码的探针 `Probe`）、`limitation`（外圈预算/白名单/禁区护栏）、`eval`（独立题库 session 按现行标准量分并报统计不确定性）、`gate`（`main session` 裁定合入/回滚/留旁支/补留出）、`ledger`（记录试过的方向、拍板依据与成立前提）。随并发增多，单环演化成含探针小环、多分支回退、错标交接单返修 `eval` 的网状结构。
- **两道硬物理隔离墙**：
  1. **主从分离**：`main session` 只保留全局口径并把守 `gate/ledger/limitation`，**只回收结论摘要、Git commit hash 与产物路径**，严禁几万行过程日志倒灌；
  2. **修改与评测分家**：改代码的 `sub session` 对回归题库（近 700 题、20 个梯度 suite）**只有读权限**；抓到确凿历史错标必须提交列明题号、状态机依据和影响范围的**交接单（handoff）**，由独立 `unitcase-main` 核实修订并刷新 **SHA-256 套件指纹**（实战据此修订 11 案共 29 处预期答案）。
- **10× token 的高信噪比投向（避开同源投票陷阱）**：由 [孔多塞陪审团定理](./mathematics.md#孔多塞陪审团定理condorcets-jury-theorem与相关性陷阱) 可知，共享基座与上下文的同源 Agent 投票误差高度正相关，无法产生独立证据。应把算力投向：① **正交切口推导 + 本地脚本逐条验算**（4 路强推理拆 50+ 命题写脚本验算推翻初稿 3 处错；11,000 行生产代码静态扫 36 条 → 5 并发复现确认 31 真 / 4 部分 / 1 误报 + 额外抓 3 漏洞）；② **有限变量控制（一假设一分支 + 动手前预注册 Pre-registration）**，动代码前声明归因预期、竞争解释与放弃条件，让「验证后决定不改」留旁支归档成为正常产出。

##### 2. 分级评测漏斗、改系统/修尺子分账与数据污染度台账

![改系统与修尺子分账、三级验证漏斗与统计门禁](./AI-Agent-Engineering/eval-three-tier-funnel-and-split-ledger.jpg)

- **改系统 vs 修尺子严格分账**：同一线上版本在「原导出旧 GT」得 `84.34%`、在「修导出新 GT」得 `89.69%`（横向 `+5.35 pp` 全是尺子变了）；换尺子必须用新口径在共有样本上重评旧版，纵向同口径比才是系统真进步。
- **三级验证漏斗**：
  1. **第一级（秒级 · 零调用受控重放）**：用已录制的基线模型输出跑新旧代码，逐字节比对输入与判定（实例中 359 案里 **355 案逐字节不变，仅 4 案变了**）；
  2. **第二级（分钟级 · 局部配对探针）**：只对受影响的 4 案 + 10 个构造边界案，新旧两臂各跑 3 遍逐案配对；
  3. **第三级（小时级 · 留出与全链路）**：平时用 `unit 设计集（434 题）` 调方案，过关看 `留出集（217 题）`，发布前跑 `Benchmark 2.0（299 案全链路，1 小时）`。
- **统计与业务三红线**：测 3 轮噪声底线；按整段 `session` 做 **4,000 次配对 Bootstrap** 防 [伪重复](./mathematics.md#伪重复pseudoreplication聚类-bootstrap-与非对称决策风险)（95% CI 跨 0 按持平）；单列「记错具体人物却标可信」的**非对称风险红线**。
- **数据集「读取污染度台账」**：

![数据集 0-3 格读取污染度台账](./AI-Agent-Engineering/dataset-contamination-ledger.jpg)

  把全盘数据按 6 列管理并标 **0–3 格读取污染灯**（3 格 = 每次实验都读且按它挑过配方）：保留 **0 格「冰封留出」（857 行 · 2,194 题 · 403 真实会话，“没人读过”）**；设「换序 600 会话 `setB`」检置换不变性；且诚实追踪泄漏边界（如训练集加入配偶/外婆/岳父样本后，显式注明原整类留出已不再代表未见亲属）。

##### 3. RLCD 后训练闭环、混合架构缓存与诚实负例

- **数据与训练四重门禁**：五步物理隔离合成（`plan → labels / writer → verify → assemble`）+ 跨模型家族盲标 + 只训零样本错题 $D_{\text{sup}}$、答对题转 KL 锚点 $D_{\text{soft}}$（防 [捷径学习](./Machine-Learning.md#捷径学习shortcut-learning与零惊奇无信息)）；`Qwen-jev-nano-1.1`（`Qwen3.5-2B` 24 层：每 4 层 = 3 层 Gated DeltaNet + 1 层全注意力，外接冻结 `255×2048` 读出头）采用 **`rules` 三段切法**，把 4,894 token 规则段的 KV 与 DeltaNet 状态 $S$ 跨请求缓存（仅 **76 MB**），问题块互不可见（`flash_split` + 共享 session 尾状态 $S$）；16 卡 PPU 步首 LPT 切分 + 统一 `StepNorms` 分母 + FP64 一次全规约实现单卡与 16 卡整步统计量**严格零差分**（`828s → 53.6s`，**15.4×**，规避 [比值期望偏差](./mathematics.md#比值期望不等式expectation-of-ratio-vs-ratio-of-expectations) 与 [浮点原子加经 Adam 放大至 50%](./Machine-Learning.md#浮点加法非结合律与-adam-残余梯度放大效应)）；开训前用 [KL 不动点下界预检](./Reinforcement-Learning.md#kl-信赖域不动点翻盘下界与分布锁死诊断) 拦住数学无解超参（468 错题平均 $\mathrm{KL}_{\min}=0.34$ nats 远超 $\kappa=0.05$，$\beta=2.5$ 锁死 65%）。
- **教科书级负例拒合（`ultra-1 v6`）**：878 题 `819 → 824`（净 +5），但错归具体人物从 **16 增至 24**（+8），且零样本把“待定” logit 统一减 1（偏移对照）也能到 824，按 session 重采样 95% CI 为 `[-6, +18]` 跨 0 → 直接拒合。同时拆清净贡献：规则修改单独带来 `796 → 817`（+21），训练主要改善概率校准（572 单选题 Brier `0.1194 → 0.0910`，44 必错题中 11 题置信度从 `>0.8` 降至 `<0.8`）。
- **外围系统 RSI 闭环**：

![双线合流与外围系统 RSI 闭环](./AI-Agent-Engineering/outer-system-rsi-closed-loop.jpg)

  近 70 次训练仅 9 次续训权重（多回底座重训以保变量隔离）；`Qwen-jev-nano-1` 零样本 `307/852 (36.0%) → 722 (84.7%)`，`Qwen-jev-nano-1.1` 加球面损失与末段权重平均后 `P1 785/852 (92.1%)`、`P5-A 799/852 (93.8%)`；所有踩过的坑沉淀为下一轮开工前自动运行的 **6 项固定门禁**（`穷举与变异 / 数值一致性 / 不动点预检 / 偏移对照 / 受控重放 / 按 session 重采样`）。
- **关键证据边界（精读核验）**：
  1. **852 题主曲线的数据污染边界**：血缘图所报的 `852` 道留出选人题对应污染度台账中的 `r4h (R4H1~R4H3, 418 用例 · 852 道)`，台账诚实标为 **3 格污染（非真实会话，每次实验都读且按它挑过配方）**；0 格污染的「冰封留出（403 真实会话 / 2,194 题）」最终定版分数及线上 A/B 结果正文未披露。
  2. **原图公式排版小笔误**：架构图右上角 Brier 写为 $(1-p_A)^2 + \sum_{k\in A} p_k^2$，按集合粗化多分类 Brier 标准定义应为对集合外求和 $\sum_{k\notin A} p_k^2$；内部代码、题库、球面损失具体实现与总算力开销未开源，无法独立复现。

### 多 Agent 编排与协作协议

#### 按交付与协调职责拆会话

工业聚将多 Agent 的拆分问题归结为交付时间怎样使用。按写手、程序员、设计师等岗位建独立会话，可能让大量计算用于解释、摘要和重新对齐。局部上下文交接还会带来遗漏和偏差，应该结合依赖与结果验收选择会话边界。[原帖](https://x.com/guyingjie129/status/2119063224272433423)

作者用两组概念分析工作。Work 是直接推进交付的工作，Meta Work 是改善工作条件的工作。Core、Support、Generic 分别表示当前目标的核心业务、必要支撑与可复用通用能力。这两组分类都随目标变化。例如，搬运文档对交付会话属于支撑事务，对文档接入工具的开发者却可能是核心工作。

原帖提出的起步结构包含两个会话。

| 会话 | 主要职责 | 需要交付的结果 |
| --- | --- | --- |
| 交付会话 | 连续处理产品、设计、开发、测试等阶段，依据反馈反复迭代 | 可体验、可验证的目标产物 |
| 协调会话 | 周期收集目标相关上下文、搬运阶段验收材料、按需唤醒交付会话 | 可追溯的输入、送达记录与唤醒结果 |

产品、设计、开发、测试在这个方案中是同一交付循环的阶段，可以随新证据往返。扩展时先观察协调会话是否被文档操作等事务阻塞，再将这些工作交给支撑会话，保留协调者响应消息与唤醒交付者的能力。作者借 Gall's Law 表达从简单且可工作的系统逐步演进的思路。

工程上还需明确输入去重与版本、唤醒条件、同一任务的执行互斥，以及结果写入和用户送达的读回。以上是本文对方案的补充。定时读取、独立模型调用、上下文搬运和结果复核都会产生持续成本。评估时同时观察可验收交付量、交接等待、返工、模型用量与人工介入，避免只优化交付会话的忙碌时间。原帖“10x”未给基线、样本或完整费用，保留为作者主张。

2026-11-08 已读完整可见主帖文字。配套长图仅取得低分辨率缩略画面，图内细节未用于上述归纳。上下文依赖与已有实测案例见[子 Agent 的合并与保留](#子-agent-的合并与保留上下文边界渐进加载与回归验收)，目标审阅见[人审目标与循环验证](./AI-Agent-Product&PE.md#人审目标与循环验证)。

#### 子 Agent 的合并与保留：上下文边界、渐进加载与回归验收

> 线索：[Tak 原帖](https://x.com/cherry_mx_reds/status/2113969070118666670)；一手来源：Diane Sarkis，[Building agents: When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)（2026-10-22）；配套 [single-agent-loop-kit](https://github.com/anthropics/single-agent-loop-kit/tree/c43796287b83bec847db923f07131d1cc8de750d)。2026-10-25 读原帖、文章全文，定向核对代码、两组主结果文件及首组合并的 t01 前后轨迹；未运行模型实验。

**不要按部门或角色名拆 Agent，要按信息依赖拆上下文。** 连续依赖相同事实、经常来回交接的步骤，优先放在一个主循环；独立方向的并行探索、大量临时信息处理、单窗口已出现可测退化，才更有理由保留子 Agent。独立权限与验证边界还需单独判断，不能为了共享上下文一并撤销。

[Spine](#任务树驱动的上下文编译spine)进一步把“建立上下文边界”与“创建执行者”拆开：同一个 Agent 可以嵌套执行局部任务，结束后向父任务返回结果；确有独立并行价值时才委派。这样合并执行者后，仍能保留局部历史的进入与退出边界。

文章是企业实践总结，不是证明单 Agent 普遍胜出的 benchmark。“一个客户接近两倍提速”是作者报告，不能外推到所有任务；也不能与 [Anthropic Research 的并行信息容量](./AI-Applied-Algorithms.md#anthropic-多-agent-research信息容量委派与同步并行)混成路线反转。

![Anthropic 原文的三种改造：合并子 Agent、作为工具调用、折叠为 Skills 与工具](./AI-Agent-Engineering/anthropic-fold-subagents.png)

图从左到右是三种选择，不是必须依次经过的阶段：左侧减少共享上下文节点之间的交接；中间主 Agent 保留用户对话，子 Agent 返回结果；右侧把程序性知识和 API 动作拆开。右图仍画着 `Subagent` 方框，含义以图下“prompt → skills、API calls → tools”为准，不能据图认定已消除独立运行时。

| 承载方式 | 适用内容 | 成本与边界 |
| --- | --- | --- |
| 同一主循环 | 共享事实、连续判断、需要边执行边重规划的工作 | 少一次摘要与交接；仍需控制历史增长，单循环也可以并行调用独立工具 |
| Skill | 如何做：步骤、判断标准、领域流程 | 初始仅暴露名称与简介，需要时加载正文；不会自动获得执行权限 |
| Tool / MCP | 实际动作、实时数据、结构化结果 | 工具描述可渐进发现；身份、前置条件和写权限要由执行层校验，提示词中的“不许”不构成门禁 |
| 子 Agent 作为工具 | 可隔离、可交付一个结果的专门工作 | 主循环保留对话，但仍付出独立模型循环、摘要损失和核验成本；完整交接适合确实需要接管用户对话的工作 |

**渐进加载不是把所有 prompt 拼成一个巨型 prompt。** Skill 延迟加载正文，工具检索延迟暴露 schema；不要把上百个定义常驻上下文。文章提到的工具数量经验值、Claude Code prompt 缩减比例，均不是硬阈值或隔离消融，更不能直接换算成费用降幅。

**可核验的改造轨迹：退货专家折叠进主循环。** [真实运行说明](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/examples/support-desk/example-run/README.md)与 [before/after 补丁](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/examples/support-desk/example-run/fold-returns.diff)展示：

1. 初始 router 只能委派；`returns` 专家持有退货流程。资格约束仅写在旧 prompt，后端本身不拦截违规退货。
2. v1 从 `DELEGATES` 移除 `returns`；主循环增加按需加载的退货 Skill，以及 `get_order / check_return_eligibility / create_return`。流程是取订单 → 验资格 → 创建退货 → 返回 RMA 与标签。
3. 同时把资格校验移入 `create_return`，补工具分发白名单。补丁中的单测覆盖超期、final sale、未送达、未知订单的拒绝，以及合格订单成功；这不是本次模型评测已经覆盖了这些负例，更不是完整身份授权证明。
4. 对比端到端结果，既看恢复的任务，也看新退化，再决定保留或回退。该补丁同时改了角色 prompt、工具可达性和后端约束，收益不能只归因于“少一个 Agent”，Skill 独立贡献也未完成消融。

下面由公开 JSONL 重新计算，属于**已有运行记录的统计，不是本地复现实验**。两组各自比较，不能串成同一基线上的连续收益；所列模型 `claude-opus-5` 沿用运行记录，未独立验证服务端身份。结果链接：[退货折叠](https://github.com/anthropics/single-agent-loop-kit/tree/c43796287b83bec847db923f07131d1cc8de750d/examples/support-desk/example-run/results)、[diagnostics-as-tool](https://github.com/anthropics/single-agent-loop-kit/tree/c43796287b83bec847db923f07131d1cc8de750d/examples/support-desk/example-run/as-tool/results)。

| 独立比较 | 题数 × 每题次数 / 每个版本 | 通过记录数（前 → 后） | 平均耗时（前 → 后） | 平均输入 + 输出 token（前 → 后） |
| --- | --- | --- | --- | --- |
| 退货专家折叠进主循环 | 12 × 2 | 22/24 → 23/24 | 27.31s → 19.36s（约 −29%） | 19,694 → 19,255 |
| diagnostics 改为工具调用 | 17 × 2 | 32/34 → 31/34 | 30.83s → 28.32s（约 −8%） | 17,151 → 17,443 |

**总分提高仍可能掩盖必保路径退化。** 首组 `t01, rep=1` 的[基线轨迹](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/examples/support-desk/example-run/results/baseline/traces/t01_rep1.json)是 `orders.get_order → shipping.get_tracking → eta=2026-10-03 → 答复`，19.53 秒、7 次模型调用，通过。合并后的[同题轨迹](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/examples/support-desk/example-run/results/v1/traces/t01_rep1.json)仅 `router.get_order → 直接答复`，6.84 秒、2 次调用；因订单记录没有 ETA，就说没有日期，把本应执行的物流查询变成可选追问，漏掉 October 3，失败。速度收益中混入了少做必要工作。相反，t11 两次都从“只给退货建议、不创建”恢复为确实调用 `create_return` 并返回 `RMA-5001`，解释了总分为何仍上升。

**结构化返回也不自动等于可信。** 第二组改造规定 `conclusion / evidence / actions_taken / confidence / caveats` 五字段，错误形状返回低置信度与 caveat；但主 router 缺少直接查验原始数据的工具，所以“要求核验”还不是可执行核验能力。该组另对 t01/t10 各补跑四次，本表只统计主比较的 34 行；补跑是选择性诊断，不应伪装成对全任务的均匀扩样。[代码与已知缺口](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/examples/support-desk/example-run/as-tool/README.md)

**迁移验收与维护成本**：先做生产链路清单、端到端 eval 和“不能破坏”的规则，再逐个改造。10 条 golden case 可以起步，不是充分覆盖；按题检查分数翻转、真实工具调用、违规副作用与费用，而非只看平均分。需要业务 owner 校准评分器、可安全重放的数据与工具、合并后的统一维护责任；循环 / prompt / 端到端验收应有明确 owner，领域团队维护 Skill / Tool 和局部测试。付费评测成本随任务数 × 重复数 × 版本数增长，子 Agent 用量也要计入；现有记录不足以估算生产节省。

配套仓库明确为**不承诺维护的参考实现**。首次记录仅 12 题；当前 19 题中的新增链路与负例不能回填成当时已验证。写入批准必填、子 Agent token 计量、批量上限、二次核验失败不交付等是当前 [`reference_loop/loop.py`](https://github.com/anthropics/single-agent-loop-kit/blob/c43796287b83bec847db923f07131d1cc8de750d/reference_loop/loop.py) 的机制，不都属于早期真实运行版本；预算检查也不等于绝对费用上限。复用 kit 前需要自己接入身份、审批、工具实现与回归集。评测器校准与防过拟合继续见 [build-eval / hillclimb](#claude-build-eval--hillclimb评测校准与防过拟合迭代)。

#### Claude Tag：AI Coworker 的范式精华与 LoopX 验证

> 来源：海外独角兽，《[Claude Tag 可能是一个 10x Claude Code 级别的产品](https://mp.weixin.qq.com/s/DfQFOgOZxhReNiXbYG8ybA)》，2026-08-10。

**定位**：Claude Tag 是 Anthropic 在 Slack 里正式推出的 AI Coworker / 数字员工：以频道为运行界面，@Claude 即可派活，云端托管 runtime，每个 thread 起一个临时 sandbox 跑完整 agent loop。文章把它放在产品范式第三阶段 **Chat → Local Coding Agent → AI Coworker**，对应三种迁移：单人到多人、被动到主动、同步单次到异步长程。Anthropic 内部产品团队约 65% 代码已由 Tag 完成，被视为 10x Claude Code 的下一代形态。

**通用精华**：

- **产品范式三阶段**：Chat → Local Coding Agent → AI Coworker，背后是三种迁移（单人到多人、被动到主动、同步单次到异步长程）；每级跃迁对应一个数量级的市场（信息 / 内容 → 生产工具 → 全部白领工作）。
- **Task horizon 决定产品形态**：模型能自主工作几分钟 → chat / autocomplete；约 1 小时 → local coding agent；稳定数小时 → async agent。产品形态不是拍脑袋，而是模型自主工作时长的阶段性最优解；Self-schedule 再把单次 16 小时串联成持续几个月的任务（先做能做的，把“下周三回来检查数据”安排到未来）。
- **记忆：朴素文件系统 + 分层权限**：最好用的记忆就是给模型一块可长期读写的空间，放手让它自己维护；按 Thread context（当前任务）→ Channel memory（频道长期规则 / 决策 / 项目背景）→ Workspace memory（公司级可复用记忆）分层，可查、可改、可删，默认隔离、授权后跨房间。高阶模型的真正差距在“蒸馏能力”：判断经验以后能泛化到哪，而不只是记录事件。
- **AI Coworker 的适用任务**：越需要协作、越依赖 context、越需要及时响应、越碎片越 dirty 没人愿意做的，越适合交给它；它能端到端为结果负责（每周读数据 → 定位问题 → 提出假设 → 改代码提 PR → 小范围发布 → 监控 → 到可评估节点通知负责人）。
- **成本结构**：协作式 Agent 贵在 cache 命中率低——异步多人共享 agent 时上下文不是连续一条线，connector 一多，工具检索和工具描述又推高单次成本；定价锚点从软件预算转向人力工资（替代年薪 10 万的岗位只需小几万），token 消耗从“人类调用驱动”变成“agent 主动持续燃烧”。
- **安全与权限卡点**：企业权限系统像自动驾驶，99% 可靠度不够，剩下 1% 才决定落地；可靠隔离不能只靠 system prompt，需要 runtime 控制的 sandbox、身份、日志和工具权限。
- **护城河与数据**：模型公司的护城河不是记住多少公司信息（记忆可导出），而是持有公司“运行状态”——数百个带权限、数据源、依赖和等待条件的长程任务；同时云端运行会沉淀长链路、上下文完整、带结果反馈的 trajectories，这是下一代训练数据，也会掐断开源模型的数据来源。
- **产品方法论**：Dogfooding 先行——Labs 种下几百个 Prototype，只有内部目标用户跑出足够周活和留存才发布；并面向未来倒推（假设 Claude 8 已存在，今天该搭什么），押注能持续吃到模型进化红利的产品容器。
- **终极形态是 collective intelligence**：人类靠会议、文档、周报合并认知，带宽低、损失大；共享记忆层让 agent 可以轻易 Fork / Merge，把分散经验合并成组织级公共能力（AI Firm OS / 数字分身）。

**切中 LoopX 能力的几个点**：

- **Long-horizon autonomy + Self-schedule → 跨 run 的等待 / 唤醒 / 衔接**：模型单次能自主工作多久决定产品形态（几分钟 → chat，约 1 小时 → local coding agent，数小时 → async agent）；Tag 再叠加 Self-schedule，把单次 16 小时的能力串联成持续几个月的任务（“下周三回来检查数据”）。这正是 LoopX 的 `resume_when` / scheduler hint / status queue / waiting primitive 要外部化的东西：等待、唤醒、衔接不能靠聊天记忆。
- **Memory 三层 + 权限隔离 → durable state / public-private boundary**：Thread context（当前任务）→ Channel memory（频道长期规则 / 决策 / 项目背景）→ Workspace memory（公司级可复用记忆），全部可查、可改、可删，频道之间默认隔离、授权后才能跨房间。这和 LoopX 的 registry / goal state / evidence ledger / public-private boundary 同构；Anthropic 的结论是“最好用的记忆就是最朴素的文件系统”，也支持 project-local state 而非把 thread 当事实源。
- **主动响应 + 端到端为结果负责 → goal ownership / evidence / handoff gate**：Tag 的典型闭环是“每周读数据 → 定位问题 → 提出假设 → 改代码提 PR → 小范围发布 → 监控 → 到可评估节点通知负责人”，甚至可以为一个渠道的留存率负责。这等于把 goal 外部化成可检查状态：谁拥有、下一步跑什么、证据写哪里、何时需要 human gate——正是 LoopX 的 goal / todo / claim / evidence / completion audit 语义。
- **安全与权限是落地卡点 → capability gate 不是可选项**：文章判断“99% 的可靠度仍然不够，剩下的 1% 才决定产品能否落地”，只有顶级模型 + system prompt 约束不够，还需要 runtime 控制的 sandbox、身份、日志和工具权限。LoopX 的 `required_write_scopes` / capability gate / workspace guard 属于这一层，但它本身不提供执行隔离，仍需和 sandbox 配合（见上文边界）。
- **成本卡点：cache 命中率低 → 控制面不能替代 context / runtime 层**：异步多人共享 agent 时上下文不再是连续一条线，connector 多了工具检索和工具描述又推高成本。这是 AI Coworker 规模化最现实的瓶颈；LoopX 解决“为什么继续、证据写哪里”，token / cache 成本仍需 runtime 与 context 层处理。
- **护城河是“运行状态” → durable state 本身有迁移成本**：文章认为模型公司真正的护城河不是记忆（可导出），而是同时运行着的数百个长程任务：各自带权限、数据源、依赖和等待条件，换供应商等于替换一批正在工作的员工。LoopX 的 state kernel 同理：状态可导出 ≠ 切换零成本，跨 run 的 goal / todo / quota / evidence 一旦真实承载工作，本身就是粘性资产。

**一句话**：Claude Tag 把 AI Coworker 从概念变成可用产品，验证的正是 LoopX 在做的“长程目标外部化”：谁拥有、为何继续、何时等待 / 唤醒、证据写哪里、权限边界在哪、预算是否够。

#### Multi-Agent 并发控制：长推理窗口与提交协议

> 来源：chengyongru《[multiagent system 的笔记（其二）](https://x.com/chengyongru/status/2090485758528508250)》、其 [README](https://github.com/chengyongru/awesome-agent-concurrency/blob/eb78ee06a8ff1da2096c068536c6a1e571c037db/README.md)、[并发控制 position paper §2–4](https://arxiv.org/html/2608.18092#S2)、Raft《[Is Having Agents in the Room Meant to Be Chaotic?](https://raft.build/resources/blog/is-having-agents-in-the-room-meant-to-be-chaotic/)》。2026-09-20 读取；position paper 是问题框架与研究主张，不是完整方案的实证证明。多 Agent 的收益条件见[上层框架](./AI-Applied-Algorithms.md#多-agent-的必要性先证明收益来源再选择协作协议)。

**长推理窗口把“读到状态”和“行动生效”拉开了。** A 依据配置 v17 思考一分钟，期间 B 把配置改为 v20；A 的推理可以完全正确，最后仍提交不适用于 v20 的代码。这里需要检查共享资源、读取版本、提交前提和交错顺序，不能仅归因为模型沟通差或工具选错。并发是执行时间重叠；本文主要讨论其中涉及共享可变状态或外部副作用的情形。独立只读搜索可以并行，不必先引入全局锁。

**真正的 multiagent runtime 必须重新面对分布式系统的协调问题。** [《multiagent 协作问题的初步整理》](https://x.com/chengyongru/status/2089289757138575737)将其归纳为提交协议、资源排序、锁与租约、状态版本、幂等操作和终止检测。下面将这六项展开为工程合同：这是设计推导，不是原文已经实现或验证了这些保证；只读、无共享副作用的任务不必全部引入。

| 协调机制 | 要守住的不变量与工程落点 | 典型失败 / 边界 |
|---|---|---|
| 提交协议 | 区分 proposal、validation、commit、receipt；在实际生效边界原子校验前提并提交，结果生成不等于结果已被接受 | 检查通过后再无条件写入仍有竞态；外部副作用需接收端参与，不能把本地 prepare / commit 命名当成跨系统事务 |
| 资源排序 | 对需要同时持有的资源定义所有参与者遵循的全序，按序获取，打破循环等待；动态新增资源时必要时释放后重取 | A 持文件锁等任务锁，B 持任务锁等文件锁；给消息或最终结果排序不能替代资源获取顺序，全序也不自动保证无饥饿 |
| 锁与租约 | 锁裁决排他所有权，租约限制占有时长；所有权更替产生单调 fencing token，由实际写入端拒绝旧持有者 | worker 暂停后租约过期，新 worker 接管，旧 worker 恢复仍写入；只有 TTL / heartbeat、没有提交端 fencing，不能阻止过期写入 |
| 状态版本 | 记录实际读依赖的版本或 snapshot，在提交处校验版本、epoch 与所有权；不满足则拒绝、合并或局部重算 | 基于 v17 的推理到 v20 才提交；只检查目标文件会漏掉配置 / API 契约依赖，全局版本又可能让无关变化触发重算 |
| 幂等操作 | 为同一次逻辑操作保留稳定 idempotency key，将参数摘要、执行状态和结果回执持久化；重复请求复用结果，key 与不同参数冲突则拒绝 | 超时不等于未执行；每次重试换 key 会重复生效。去重记录与副作用需原子绑定，或由外部接收端支持幂等；仅本地记一条日志不足以保证 exactly-once |
| 终止检测 | 在一致的生命周期状态上确认执行、排队、在途消息、待启动 continuation / retry 与待验收结果均已结算，再关闭当前 work / run；关闭与新工作登记必须有协调边界 | active child 为零、mailbox 瞬间为空或模型说 done 都不充分；等人 / 等外部事件应进入 waiting，超时应明确为取消或失败，不能伪装成功完成 |

版本校验、去重与终止条件分别保护不同不变量，不能互相替代。验收需同时覆盖 **safety**（不丢更新、不重复生效、不接受过期写入、不提前结束）与 **liveness**（资源最终释放、等待可推进、重试可收敛）；“没有发生冲突”也可能只是所有 Agent 都卡住了。

| 表面失败 | 应检查的机制 | 归因边界 |
|---|---|---|
| 根据旧配置生成新代码 | stale read；提交时验证读依赖是否变化 | 读取历史快照本身合法，错误在于将失效前提用于当前提交 |
| 两个 Agent 写回同一文件，后者抹掉前者修改 | lost update；缺少版本条件或合并 | 不能只靠“写文件是原子的”，原子替换仍可能丢更新 |
| 两个 Agent 都声称拥有同一任务 | write-write race；认领是否通过权威存储原子裁决 | 自然语言“我接了”不建立排他所有权 |
| 旧任务报告进入新任务 | 先查 `work_id / run_id / epoch`，再查状态版本 | 原文归为 stale read / stale commit；若是发错任务，属于身份 / 路由错误；若任务正确但旧前提已失效而仍接受结果，才是 stale commit |
| child 结束、主 Agent 后续尚待启动，却关闭整个 run | 终止检测漏掉 pending continuation / 在途事件 | 不是文件 OCC 问题；即使每次工具选择正确也会发生 |

Position paper 将 mailbox 也视为共享环境：它可以由其他 Agent 写入；context / reasoning 则属于 Agent 本地状态。这说明消息传递没有消除并发，只是把共享对象从文件扩展到了信箱、任务表和外部系统。它的适用边界主要是显式共享可变状态，不覆盖所有隐式协作、推理错误或激励冲突。

**Held Draft：提交前暴露状态变化，让 Agent 在知情后决定。** Raft 原文同时设计了输入和输出两端：inbox 把通知存成可查询条目，让 Agent 按需拉取，减少无关消息占据工作上下文；held draft 在发送边界检查草稿依据的 room version。输入不被自动注入，不意味着输出可以跳过 freshness check。

```text
read room v17 → generate draft → room becomes v20
send(draft, base_version=17)
  unchanged → commit
  changed   → hold draft + return intervening updates
```

“17 / 20”是作者说明协议的例子，不是公开 API 字段规格。Raft 官方文档明确保留四种后续动作：

| 动作 | 精确含义 |
|---|---|
| Revise | 放弃原草稿，依据最新上下文重写 |
| Send as-is | 原文重试，仍经过 freshness check；期间又有变化可能再次 hold |
| Stay silent | 让草稿过期；不发送也是合法结果 |
| Send anyway | 反复 hold 后显式 bypass freshness check，仍发送原稿 |

因此 Held Draft 提供的是**知情后的提交选择**，不是“任何过期内容都绝不提交”的硬保证，也不是完整事务。它保护的是消息提交边界，不会回滚 Agent 此前已经修改的文件或调用的外部 API；官方允许 override 更不能直接搬到支付、权限授予或独占任务认领。原文也没有公开可验证的服务端原子校验实现，不能仅凭博文宣称线性一致或 exactly-once。[官方 held draft 与 action explicitness](https://raft.build/resources/blog/is-having-agents-in-the-room-meant-to-be-chaotic/#the-held-draft)。

**源码中的二次成本来自特定重试策略。** 作者 [Held Draft 演示 `buildSteps()`](https://github.com/chengyongru/awesome-agent-concurrency/blob/eb78ee06a8ff1da2096c068536c6a1e571c037db/assets/demos/held-draft.js#L11)为所有剩余 Agent 生成同一版本的候选，取最先完成者作为 winner、移除它，其余下一轮重新争抢；`checksBefore += remaining.length` 累加发送检查数。于是 n 个 Agent 各报一次数、每轮只有一个成功且其余全部 revise 的轨迹中：

$$
N_{\mathrm{checks}}=n+(n-1)+\cdots+1=\frac{n(n+1)}{2},\qquad
N_{\mathrm{held}}=\frac{n(n-1)}{2}.
$$

这是该同步冲突轨迹的检查 / 生成尝试次数，不是所有 Held Draft 工作负载的固有复杂度，也不能直接等同于 token 或总耗时。[演示页面](https://github.com/chengyongru/awesome-agent-concurrency/blob/eb78ee06a8ff1da2096c068536c6a1e571c037db/algorithms/01-held-draft.html)明确说明只展示全部 revise 分支；JavaScript 随机生成完成次序与模拟耗时，没有真实 LLM 请求。它适合理解协议代价，不是生产吞吐 benchmark。

因此这里的 **Θ(n²) 是总工作量中的尝试次数**：n=4 时有 4+3+2+1=10 次尝试、6 次被 hold，却只有 4 次有效提交。若每轮内推理并行且单次耗时近似固定，关键路径是 n 轮，而非 n² 个串行步骤；实际 token、尾延迟还取决于上下文增长、重试策略与调度。任意工作负载下若持续冲突且没有公平性 / 重试上限，甚至不能拿这个有限报数轨迹作为终止上界。

**Git 协作是一个贴切的类比：先基于共同基线工作，再在发布边界发现分叉。** A、B 都从提交 X 开始；A 先把远端推进到 X→A，B 的 X→B 按普通分支推送规则会因 non-fast-forward 被拒绝，需要先获取新状态，再 merge / rebase、验证和重试。这与 `base_version → draft → validate → hold / repair` 的结构相似。[Git push：fast-forward 规则](https://git-scm.com/docs/git-push#_note_about_fast_forwards)。

但两者不等价：Git 根据提交祖先关系保护分支历史，三方合并可复用 patch，无须丢弃全部工作；Held Draft 的 room version 检查也不自带文本合并或语义重算策略。**Git 能自动合并文本，不等于变更后的推理前提仍成立**：一个分支改 API，另一个改调用方，不同行也可能发生语义冲突，仍需依赖校验和测试。若所有 Agent 都争抢同一分支、每轮只合入一个、其余全部重做，就会重现二次浪费；这是冲突与修复策略的代价，不是 Git 的固有复杂度。[Git merge：三方合并与冲突](https://git-scm.com/docs/git-merge#_true_merge)。

**按工作结构选机制，不统一套一把锁或一个全局 room version。** 下表由作者选型表补充工程边界；各论文方案仍需单独验证，不能把它当已实现能力列表。

| 工作结构 | 优先机制 | 需要保留的边界 |
|---|---|---|
| 已知严格顺序 | sequencer / ticket / turn token | 固定发布顺序可能头阻塞；计算能否并行取决于输入依赖 |
| 明确依赖关系 | DAG / ready frontier / work stealing；[Adaptive Task Graphs](https://arxiv.org/abs/2605.06320)、[SyncPlan](https://arxiv.org/abs/2608.01652) | 完成前置依赖才可调度；窃取执行不等于有权提交 |
| 冲突少、重试便宜 | OCC / Held Draft | 验证读写依赖；冲突频繁时会浪费昂贵推理 |
| 冲突多、资源边界清楚 | lock / lease / ownership | 要处理死锁、租约过期与旧 worker；lease 需配套提交端 fencing |
| 变化可以局部修复 | dependency-aware notification / targeted repair；[CoAgent](https://arxiv.org/abs/2606.15376) | 只重算受影响节点，前提是依赖追踪足够完整 |
| 更新有明确可合并语义 | [CRDT](https://arxiv.org/abs/1805.06358) / [CALM](https://arxiv.org/abs/1901.01930) / coordination avoidance | 副本收敛不代表业务正确；唯一认领、余额等不变量不能靠集合合并保证 |
| 不可逆副作用 | prepare / validate / commit gate；[Atomix](https://arxiv.org/abs/2602.14849)、[Cordon](https://arxiv.org/abs/2606.17573) | 执行前检查、幂等与外部回执；本地事务无法自动回滚邮件、支付等效果 |
| 混合任务 | 按资源 / 操作组合协议 | 先给静态合同，之后才依据冲突率、重试代价考虑自适应 |
| 协调协议自身 | TLA+ / model checking / runtime monitor；[TraceFix](https://arxiv.org/abs/2605.07935) | 验证显式模型中的安全性与活性；不证明模型结论为真 |

这不是九个同层级、可随意替换的算法：其中既有并发控制原语，也有调度结构、研究系统和协议验证工具。论文链接是原文提供的后续阅读入口，本轮未逐篇验证其效果；应先选出当前任务的不变量与代价瓶颈，再定向读对应方案，避免把所有协议堆进 runtime。

作者最新的 [Sequencer 演示](https://github.com/chengyongru/awesome-agent-concurrency/blob/eb78ee06a8ff1da2096c068536c6a1e571c037db/assets/demos/ticket-sequencer.js#L238)也值得对照：child 可乱序返回，`ready` 缓存已返回项，`frontier` 与 `drainContiguousPrefix()` 只把连续前缀按 ticket 写入主上下文。因此**执行并行、返回乱序、上下文组装有序**可以同时成立；它没有保证 child 看到前一个 child 的结果。后一步依赖前一步时应改成依赖图，不能靠最后排序补救。

结合 subagent 设计，可在既有 `AgentInstance / Work / Run / Message / Result` 上补充以下提交合同（设计建议，不是 Claude、Codex 或 Raft 原生 schema）：

```text
Work: work_id, requester, executor, reply_to, input_snapshot, acceptance_criteria
Run: run_id, work_id, epoch
Proposal: proposal_id, work_id, run_id, read_versions,
          write_scope, artifact_refs, idempotency_key
CommitReceipt: proposal_id, disposition, committed_version,
               conflict_refs, verification_ref
```

runtime 绑定真实身份与执行轮次，在权威存储内原子完成“检查版本 / epoch / 所有权 → 发布新状态”；各资源分别匹配合同。模型解释冲突、修复内容和决定是否还有话要说；确定性的版本比较、过期 worker 拒绝、去重和唯一认领不必再成为模型选项。即使把收发工具合并成一个入口，也不会自动获得这些性质。

这进一步校准“相似选择过多”的判断：**消除协议歧义，保留真正的语义选择，把不变量交给执行端。** Raft 四个选择有不同含义，不能简单删成“自动重试”；但对于硬约束，不能提供无门槛的 send-anyway。下文 Claude subagent 的多报告入口应在 adapter 归一化，空 active-task 的竞态应在调度器补齐结束协议，两者都不等于让模型学会更多沟通话术。

优先做四类可重放用例：同一版本双写只能按合同接受一个或合并、不得静默丢更新；旧 epoch / 旧 run 报告晚到不得覆盖新结果；无关资源变化不应触发全局重算；child 归零但 continuation 待执行时不得结束 run。指标同时看业务成功率、冲突 / 拒绝率、重算 token、尾延迟与饥饿，避免只把“冲突变少”当成系统更好。

#### Claude Code Subagents：上下文、消息与运行生命周期

> 基于公开材料，核验于 2026-09-18：[Subagents](https://code.claude.com/docs/en/sub-agents)、[SDK Subagents](https://code.claude.com/docs/en/agent-sdk/subagents)、[Hooks](https://code.claude.com/docs/en/hooks)、[Skills](https://code.claude.com/docs/en/skills)。CLI 最新 release 为 [v2.1.276](https://github.com/anthropics/claude-code/releases/tag/v2.1.276)；公开 Python SDK 固定 commit 为 `e9af0778559032afca55ac200608c24f18af86ca`。核心 CLI 调度行为依据官方文档，SDK 接入行为依据源码；本节不声称已经做过真实多 agent / 故障恢复实验。

普通 subagent 是 session 内的委派执行实例；它默认用自己的 system prompt 和 task prompt 开新上下文。当前能力已经包括嵌套、同 session 内发信和恢复，不能继续用“只能向父 agent 返回一次结果”概括。获得 `SendMessage` 且目标可寻址的 child 可以互相联系；Agent Teams 的区别在于团队生命周期、共享任务与成员协作，不在于独占 peer messaging。

| 层次 | 当前语义 | 设计影响 |
|---|---|---|
| 输入上下文 | 普通 child 不继承父历史；conversation fork 继承 prompt、工具、模型与历史；skill 的 `context: fork` 仍不继承父历史 | 三种 context policy 要显式区分；输出隔离也不意味着报告长度免费 |
| 嵌套与结果 | 默认 3 层 child；交互模式中 launcher 等 nested background child，SDK / `-p` 中 launcher 不等，晚到结果可转 main | 树形创建关系和结果路由不能混为一条 parent pointer |
| 消息与恢复 | `SendMessage` 可恢复 completed child，同一 agent ID 开始新的 run；交互模式中由另一 child 恢复时，结果可改回该请求者 | 区分 agent identity、run、work requester 与 reply target |
| 取消 | 模型 `TaskStop` 后可恢复；用户面板 / SDK `stop_task` 取消后禁止自动恢复 | cancellation origin 是协议字段，不能压成一个 stopped |
| 有效能力 | role `tools` 限制工具集合；SDK `allowed_tools` 是自动批准名单；前后台、memory、定义来源和父 permission mode 还会改变结果 | 保存 effective capability snapshot，声明配置不等于最终能力 |
| 观测与上下文 | SDK 能转发 child 工具事件，`forward_subagent_text` 可进一步转发文字；不等于全量轨迹进入 main context | 应用观测面和模型上下文面分开设计 |

来源：[startup](https://code.claude.com/docs/en/sub-agents#what-loads-at-startup)、[nesting](https://code.claude.com/docs/en/sub-agents#let-subagents-spawn-their-own-subagents)、[resume](https://code.claude.com/docs/en/sub-agents#resume-subagents)、[skill fork](https://code.claude.com/docs/en/skills#run-skills-in-a-subagent)、[permissions](https://code.claude.com/docs/en/sub-agents#permission-modes)。

Subagent 同时控制输入与输出：普通 child 从独立上下文开始，中间探索留在 child，由报告把有用结果压回调用者；应用能观测 child 事件，不等于这些事件全进入父模型上下文。三种同名 fork 的合同尤其不能混用：

| fork 入口 | 继承父 / 来源会话历史 | 产生的对象 |
|---|---|---|
| Conversation fork subagent | 是 | 当前 session 内的分支 subagent |
| Skill `context: fork` | 否 | 以 skill 内容为任务的新 child |
| SDK `resume` + `fork_session` | 是，复制指定 session 历史 | 新顶层 session |

因此 `context_policy` 至少区分 fresh task、inherited history、session branch，不能只有 `fork=true`。SDK 分叉见 [Continue, resume, and fork](https://code.claude.com/docs/en/agent-sdk/sessions#continue-resume-and-fork)。

**与 Codex 的差别在恢复 / 结果路由策略，不能笼统说通信更开放**：两者都支持同控制域内兄弟通信。Claude `SendMessage` 可把“投递消息”和“恢复 completed child”合成一次操作，更接近 Codex `followup_task`；Codex `send_message` 通常只投递，不启动普通空闲目标。交互模式中 B 恢复 A 后，Claude 可把 A 本轮结果交给 B；本次对照的 Codex V2 则把完成活动关联给发起者，标准 final 正文仍回 A 的直接父节点。`launch_parent`、`requester`、`reply_to` 应独立建模，恢复不会把创建树改成新的父子关系。灵活路由也不等于放宽权限或取消意图：用户取消的 Claude child 不能被普通消息自动复活。Codex 的具体边界见 [最终答案和完成活动分两条路](./Codex-Subagent.md#81-最终答案和完成活动分两条路)。

有效工具集合还需展开配置来源：SDK `allowed_tools` 决定自动批准，不负责移除其他工具；`AgentDefinition.tools` 才约束角色工具面。启用 agent memory 会自动启用维护记忆所需的 `Read` / `Write` / `Edit`；插件 agent 的 `permissionMode`、`hooks`、`mcpServers` 字段被忽略，不能照搬用户 / 项目定义的能力。运行适配层应记录最终的 `effective_tools / effective_model / effective_permission_mode`，并区分工具可见性与调用授权。来源：[控制工具与权限](https://code.claude.com/docs/en/sub-agents#control-capabilities-with-tools-and-permissions)、[持久记忆](https://code.claude.com/docs/en/sub-agents#enable-persistent-memory)、[插件定义](https://code.claude.com/docs/en/sub-agents#choose-the-subagent-scope)、[SDK permissions](https://code.claude.com/docs/en/agent-sdk/permissions)。

SDK 本身是 CLI 协议桥：默认优先 bundled CLI，AgentDefinition 转成非 None 字段的 dict 后经 stdin `initialize.agents` 传递；不是 Python 重新实现一套子 agent 调度器。Python / TypeScript / CLI YAML 支持的配置字段也不完全相同。来源：[CLI 选择](https://github.com/anthropics/claude-agent-sdk-python/blob/e9af0778559032afca55ac200608c24f18af86ca/src/claude_agent_sdk/_internal/transport/subprocess_cli.py#L248-L259)、[定义与序列化](https://github.com/anthropics/claude-agent-sdk-python/blob/e9af0778559032afca55ac200608c24f18af86ca/src/claude_agent_sdk/_internal/client.py#L123-L155)、[initialize](https://github.com/anthropics/claude-agent-sdk-python/blob/e9af0778559032afca55ac200608c24f18af86ca/src/claude_agent_sdk/_internal/query.py#L265-L287)。

身份关联要保留原始层次：`session_id` 是会话；`agent_id` 是 agent 引用；`task_id` 是 runtime task；`tool_use_id` 关联一次工具调用；`parent_tool_use_id` 将 child 消息关联回生成它的 Agent 调用。`tool_use_id` 是该 provider 的工具协议字段，不是跨 Agent 系统通用的 work ID。来源：[tool blocks](https://github.com/anthropics/claude-agent-sdk-python/blob/e9af0778559032afca55ac200608c24f18af86ca/src/claude_agent_sdk/types.py#L970-L986)、[消息归属](https://github.com/anthropics/claude-agent-sdk-python/blob/e9af0778559032afca55ac200608c24f18af86ca/src/claude_agent_sdk/types.py#L1140-L1151)。

结果与结束至少有三处不能偷换：

- 匹配 `Agent` 工具的 `PostToolUse` 在后台启动时看到 `tool_response.status: "async_launched"`，表示「启动调用已返回」，不是「子任务已经做完」；不要与子 agent 内每次 Bash / Read 等工具的 `PostToolUse` 混淆。v2.1.271+ 使用 `SubagentHandback` 的 agent 通过该工具交报告，匹配它的 Hook 从 `tool_input.message` 取正文；`SubagentStop.last_assistant_message` 可能只是「已交接」等收尾文字。`SubagentHandback` 是工具名，不是 Hook 事件名；`PreToolUse` 只能看到待发送内容，不能凭它断言报告已送达。来源：[Agent hook payload](https://code.claude.com/docs/en/hooks#agent)、[SubagentStop](https://code.claude.com/docs/en/hooks#subagentstop)。
- SDK 的终态可能只出现 `task_updated.patch.status`，没有 `task_notification`；应幂等处理 completed / failed / stopped / killed。源码明确指出“in-flight 集合为空”仍可能有 main continuation 待运行，需要真正的 run boundary，而非从计数猜全局完成。来源：[task types](https://github.com/anthropics/claude-agent-sdk-python/blob/e9af0778559032afca55ac200608c24f18af86ca/src/claude_agent_sdk/types.py#L1162-L1278)、[tracker 与限制](https://github.com/anthropics/claude-agent-sdk-python/blob/e9af0778559032afca55ac200608c24f18af86ca/src/claude_agent_sdk/_internal/query.py#L768-L824)。
- transcript 可恢复、agent memory 持久化、worktree 文件分离分别解决历史、知识和工作区问题；它们都不自动提供业务提交、外部副作用回滚或 exactly-once。`SubagentStart` 可重复出现在恢复时；`SubagentStop` 的 block 是要求继续工作。来源：[resume](https://code.claude.com/docs/en/sub-agents#resume-subagents)、[hooks](https://code.claude.com/docs/en/hooks#subagentstart)。

Hook 是运行时事件通知或检查点，是否能阻断取决于事件；它不自动定义业务完成。「完成即提交」中的提交指采纳结果、关闭待办、推进下游等业务动作，不专指 Git commit。例如委派「修复 bug 并通过测试」时，应分开记录四种事实（这是应用侧划分，不是 Claude 的状态枚举）：

| 事实 | 能说明什么 | 还不能说明什么 |
|---|---|---|
| 启动成功 | 后台执行已发起，拿到 agent 引用 | 已有修复、报告或测试结果 |
| 报告到达 | 收到 patch / 报告 / 证据引用 | 报告正确、验收通过或执行已结束 |
| 本轮执行结束 | 子 agent 不再继续这一轮执行 | 任务成功；失败或未达要求也会结束 |
| 业务验收完成 | 按任务标准核验代码、测试、范围与证据，采纳本次结果 | 不自动授权发布、合并等其他动作 |

`SubagentStart` 更接近「开始 / 恢复执行」，不能每次都当新 agent 创建而重复建单。`SubagentStop` 是结束响应时的检查机会，不是不可撤销的终态通知：Hook 返回 `{"decision":"block","reason":"缺少测试结果，请运行测试后再结束"}`，拦住的是「结束」，reason 成为子 agent 的下一条指令。收到 Stop 就直接把业务任务标 done，会把「申请收工」误当成「验收合格」。四种事实应独立关联，不能假定每个 Hook 恰好一次或所有模式下事件顺序相同。

**为什么 in-flight 为空仍不等于 run 完成**：`_inflight_tasks` 只记录 `local_agent` / `local_workflow` 的在途 task ID，并非全局待办表；它没有记录主 Agent 尚未开始的 continuation（收到子任务结果后继续分析、验证或汇总的下一轮）。`task_started` 加入 ID，`task_notification` 或带终态的 `task_updated.patch.status` 移除 ID。某些 TaskStop 路径只发 `killed` patch，不发 notification；只听后者会留下「已结束却仍被记作活跃」的 ID，导致一直等待。两种消息都到达时，用 `discard` 幂等移除，第二次不会报错或重复减计数。来源：[类型与终态映射](https://github.com/anthropics/claude-agent-sdk-python/blob/e9af0778559032afca55ac200608c24f18af86ca/src/claude_agent_sdk/types.py#L1174-L1191)、[生命周期跟踪](https://github.com/anthropics/claude-agent-sdk-python/blob/e9af0778559032afca55ac200608c24f18af86ca/src/claude_agent_sdk/_internal/query.py#L768-L824)。

以主 Agent 派 A 修 bug、随后审核 A 的修改为例，源码指出以下竞态：

| 时刻 | 事件 | `_inflight_tasks` | 尚未完成的工作 |
|---|---|---|---|
| t0 | 主 Agent 启动后台子任务 A | `{A}` | A 修复，主 Agent 随后审核 |
| t1 | A 结束，终态消息移除 A；完成事件可能唤醒主 Agent | `{}` | 主 Agent 的 continuation 尚待启动 |
| t2 | 启动 A 的那轮主 Agent `result` 到达 | `{}` | 这只是该 turn 结束，审核仍未进行 |
| t3 | 主 Agent 本应进入 continuation，读报告、验修改、给最终答复 | `{}`，除非再派子任务 | 整个 run 仍有后续工作 |

这份 SDK 在需要 Hook / SDK MCP / 权限回调的双向通信时，用「收到 `result` 且集合为空」释放 stdin 关闭等待；若 t2 提前满足条件，后续 CLI 发出的 `control_request` 就可能无法获得 SDK 经 stdin 返回的 `control_response`，出现 `Stream closed`。这里 stdin 不仅输入用户 prompt，还承载运行中的控制回复。常见的「主 turn 先结束、child 后结束」时序已被该机制缓解，上述「child 更早结束、continuation 仍待启动」时序则是源码明确承认的缺口。需要 CLI 的明确 run 结束信号，而不能继续从子任务计数推断；本 commit 并没有在这段代码中实现完备的 run-boundary 协议。来源：[`result` 处理](https://github.com/anthropics/claude-agent-sdk-python/blob/e9af0778559032afca55ac200608c24f18af86ca/src/claude_agent_sdk/_internal/query.py#L365-L390)、[stdin 关闭等待](https://github.com/anthropics/claude-agent-sdk-python/blob/e9af0778559032afca55ac200608c24f18af86ca/src/claude_agent_sdk/_internal/query.py#L836-L872)。

**原语设计判断：减少模型的相似选择，也要补齐 runtime 的权威状态。** “发普通消息、交报告、直接 final、申请结束”等能力如果对同一目标存在重叠而合同不清，会让模型承担不必要的协议选择；但不能把这里的两个问题都归因为模型选择过多：

| 问题层 | 这里的具体表现 | 应由谁解决 |
|---|---|---|
| 模型动作语义 | 通知、请求继续工作、提交结果容易被自然语言都说成“发消息”；相似路径可能漏投或重复交付 | 为当前角色 / run 提供清楚且无歧义的动作合同；区分 message 与 work request，避免要求模型记住模式差异 |
| Adapter 的结果归一化 | 不同版本 / 模式通过 final text 或 `SubagentHandback.message` 交报告，Hook 又暴露启动、结束等不同事件 | Adapter 按实际运行模式提取唯一权威结果，关联 work / run；普通 final 与 Handback 的存在不证明模型在所有模式下同时拥有两种交付选择 |
| Runtime 的结束语义 | child 已结束、main continuation 尚未开始，SDK 仅凭空集合与 turn result 无法判定 run 结束 | 调度器维护待执行 continuation 与明确 run boundary；即使模型总选对工具，这个竞态仍会发生 |
| 业务验收 | 报告收到 / run 结束被直接标成任务合格 | 验收器按证据和任务标准决定 accepted；Hook 可以承载检查，但事件本身不是业务裁决 |

据此，Hook 部分更适合概括成「交付协议需要归一化，生命周期事件不能替代验收」；active-task 部分则是「局部任务账本不能证明全局运行结束」。`SubagentStart / Stop` 与两种 task 终态消息主要是 runtime 发出的事件，并不是让模型四选一的相似工具。减少工具数也不是唯一目标：Codex 将 queue-only `send_message` 与会启动工作的 `followup_task` 分开，工具更多但副作用更明确；合成一个 `SendMessage` 则减少入口、增加状态相关语义，需按误调用与漏唤醒等实测结果比较。以上是从材料提出的设计判断，不是已证实的模型出错率归因。

跨 provider 的建议对象与字段（设计草案，不是 Claude / Codex 原生 schema）：

```text
AgentInstance: agent_id, launch_parent
Work: work_id, requester, executor, reply_to, context_policy
Run: run_id, work_id, execution_mode, effective_tools, effective_model,
     effective_permission_mode, cancellation_origin
Message: message_id, sender, recipient, work_id, kind
Result: result_id, work_id, run_id, artifact_refs, verification_state
```

模型选择委派范围、工作内容和必要沟通；runtime 根据真实调用者绑定 / 校验 requester、reply_to、run 与取消来源，不能任由模型伪造权限身份。适配层对当前 run 固定报告通道，把重试归一化为带幂等标识的结果提交；提交回执、报告可读、本轮终态和业务 accepted 分开记录。旧 run 的晚到报告应保留来源、拒绝覆盖新 run 的权威结果，不能靠模型“记得别重复说完成”。

优先验证四组合同：B 恢复 A 后正文是否到 B；SDK / `-p` launcher 先结束、nested child 晚到时是否按约转 main；区分 TaskStop 与用户取消后的唤醒；child 恰在父 turn result 之前结束时 continuation 是否仍能执行。验收记录应包含真实报告接收者、work/run 关联、重复 / 过期结果处置与控制通道状态；先形成可重放的事件夹具，再评价哪种 API 更易让模型正确使用。

#### Claude Code Agent Teams：从多开会话到可管理 runtime

> 来源：[看完 Claude Code Agent Teams，我更确定接下来拼的是 Agent Runtime，技术拆解：Lead、Task List、Mailbox 和 Hooks 是什么东西](https://mp.weixin.qq.com/s/H28NkOwoyfb9AaCUykrx_Q)、[Claude Code Agent Teams](https://code.claude.com/docs/en/agent-teams)、[Tools Reference](https://code.claude.com/docs/en/tools-reference)、[Costs](https://code.claude.com/docs/en/costs)、[Agent View](https://code.claude.com/docs/en/agent-view)、[Subagents](https://docs.anthropic.com/en/docs/claude-code/sub-agents)。文章发布于 2026-05-22；官方文档核验至 2026-06-30，当前 Agent Teams 已要求 Claude Code v2.1.178+，部分工具名 / 启动细节和文章中的 v2.1.32 版本有差异，因此这里只沉淀 runtime 设计，不把旧工具名当稳定 API。

**定位**：Agent Teams 的核心不是“多个 Claude 聊天”，而是把多 agent 协作做成本地 runtime：lead session、独立 teammate sessions、共享 task list、mailbox、hooks / gates、local state 和 display / observability。它把原来靠 prompt 角色扮演维持的协作，拆成可被 UI、文件状态、事件和权限系统管理的运行时对象。

![Claude Code Agent Teams taxonomy](./AI-Agent-Product&PE/claude-agent-teams-taxonomy.jpg)

三类能力需要拆开看：

- **Subagent**：父会话委派有边界的工作，child 有自己的 context；当前还支持嵌套、命名后互发消息与恢复，结果通常回 caller，但有运行模式与恢复关系的例外，见上节。
- **Agent Teams**：多个独立 Claude Code 实例并行工作，每个 teammate 有自己的 context，可以 claim task、发消息、交付 artifact；适合跨模块并行、互相 review、长任务拆分。
- **Agent View**：人类管理后台会话的控制台，不等于团队 runtime；它解决可见性和切换，不直接提供团队协作协议。

2026-09-18 补充：[Agent Teams](https://code.claude.com/docs/en/agent-teams#enable-agent-teams) 仍为默认关闭的实验能力，teammate 创建要求 interactive，SDK / `-p` 不会创建 teammate。开启后，main 对 Agent 调用命名可能将普通委派变成 teammate；in-process 与 split-pane 复用角色配置的范围不同。in-process teammate 不随 resume / rewind 重建，任务目录仍在不等于成员恢复。下面的 `completion_requested`、verifier、capability lease 等是设计建议，不是原生 task schema 承诺；具体 [原生限制](https://code.claude.com/docs/en/agent-teams#limitations) 应和这些建议分开。

![Claude Code Agent Teams runtime architecture](./AI-Agent-Product&PE/claude-agent-teams-runtime-architecture.jpg)

关键 primitive：

- **Lead** 负责 intake、拆解、分配、汇总和冲突处理；但 lead 不是人类 approval boundary，不能把 teammate 的高风险动作自动视为已获用户授权。
- **Shared task list** 是团队事实源，不是 prompt 里的 todo。至少要有 `pending / in_progress / completion_requested / completed`，以及 owner、dependency、artifact refs、verifier、rejection reason。
- **Mailbox** 是协调通道，不是共享上下文。消息应该传 `blocked`、`artifact_ready`、`need_review`、`decision_needed` 和 artifact pointer，不应该塞长日志、diff 或完整推理过程。
- **Local state** 是 runtime-owned state。文章中提到的路径和工具名可以帮助理解机制，但实现层应抽象为 team config、task ledger、mailbox、event store 和 artifact store，而不是绑定具体文件路径。

![Claude Code Agent Teams mailbox](./AI-Agent-Product&PE/claude-agent-teams-mailbox.jpg)

Mailbox 的设计动机是防止“共享聊天记录”拖垮 context。teammate 不应该读 lead 的完整历史，也不应该彼此共享全部 token；它们只需要知道自己任务、项目约束、最新依赖状态和可追溯 artifact。这样牺牲了一点同步便利，但换来 context isolation、并行性和更清晰的责任边界。

放到 sharing model 里看，Agent Teams 主要覆盖两类能力：`mailbox + task ledger` 和 `session-to-session dialogue`。task list / mailbox 承担受控会议室，teammate 之间的消息承担临时协商；它没有走 Tutti 式全量 shared workspace。LoopX 更应该先把第二类做稳：shared event ledger、per-agent frontier、scoped claim、quota guard、artifact / evidence refs、handoff gate，而不是急着把所有 agent 的空间合成一个大 context。

![Claude Code Agent Teams hooks gate](./AI-Agent-Product&PE/claude-agent-teams-hooks-gate.jpg)

Hooks 是这套设计最值得借鉴的地方：`TaskCreated` 可以做任务准入，`TaskCompleted` 可以把“我做完了”拦在 `completion_requested`，由 verifier / lead / test gate 决定是否进入 `completed`；`TeammateIdle` 可以在 worker 空转时注入下一步建议或收敛指令。多 agent runtime 的质量控制点不应该只在最终答案，而要前移到任务创建、任务认领、完成请求和 idle recovery。

![Claude Code Agent Teams hybrid architecture](./AI-Agent-Product&PE/claude-agent-teams-hybrid-architecture.jpg)

对 LoopX / Agent Harness 的启发：

- 需要一个 `multi_agent_runtime_contract_v0`：`team_id`、`lead_session_ref`、`teammate_sessions`、`task_ledger_ref`、`mailbox_ref`、`artifact_store_ref`、`event_store_ref`、`hook_gates`、`permission_lease_ref`、`budget_ledger_ref`、`display_surface`。
- 默认路径不应是“能开团队就开团队”，而是 single agent → bounded subagent → dynamic team。只有并行搜索、跨模块开发、对抗性 review、长任务拆分这些场景，才值得付出 7x token 级别的协作成本。
- permission 不能简单继承 lead，尤其不能让 teammate 继承 `--dangerously-skip-permissions` 这类全局能力。更稳的抽象是 capability lease：按 agent、task、目录、命令、时间窗和风险级别授予。
- task completed 不是文本声明，而是 artifact refs + validation refs + event history。mailbox 只传协调消息，长期事实必须落在 ledger / event store / artifact store。
- Agent Teams 更像高质量产品原型和设计样本，不是生产级 orchestration kernel。它仍暴露出 resume / rewind、状态延迟、关停、单 lead、不可嵌套、权限粒度、leader transfer 等边界；真正的长程 agent control plane 需要把这些能力外置成 durable state 和可回放 trace。

### Harness 实现光谱与 Coding Agent 工程纪律

#### oh-my-pi：batteries-included coding agent runtime

> 来源：[can1357/oh-my-pi README](https://github.com/can1357/oh-my-pi/blob/b258c790a5b9f584da2a6ac34e6365fde3a1ee8e/README.md#L100-L178)、[tool list / provider / native runtime](https://github.com/can1357/oh-my-pi/blob/b258c790a5b9f584da2a6ac34e6365fde3a1ee8e/README.md#L220-L490)、[`bash` tool runtime](https://github.com/can1357/oh-my-pi/blob/b258c790a5b9f584da2a6ac34e6365fde3a1ee8e/docs/tools/bash.md#L21-L76)、[`task` subagent runtime](https://github.com/can1357/oh-my-pi/blob/b258c790a5b9f584da2a6ac34e6365fde3a1ee8e/docs/tools/task.md#L27-L99)、[`hashline` edit tool](https://github.com/can1357/oh-my-pi/blob/b258c790a5b9f584da2a6ac34e6365fde3a1ee8e/docs/tools/edit.md#L21-L48)、[`memory`](https://github.com/can1357/oh-my-pi/blob/b258c790a5b9f584da2a6ac34e6365fde3a1ee8e/docs/memory.md#L1-L98)、[`compaction`](https://github.com/can1357/oh-my-pi/blob/b258c790a5b9f584da2a6ac34e6365fde3a1ee8e/docs/compaction.md#L24-L142)、[`rulebook`](https://github.com/can1357/oh-my-pi/blob/b258c790a5b9f584da2a6ac34e6365fde3a1ee8e/docs/rulebook-matching-pipeline.md#L29-L80)。读取 commit `b258c79`，整理时间：2026-07-04。

**定位**：oh-my-pi 不是“更花哨的终端聊天”，而是一个终端优先、IDE-aware、工具面极宽的 coding agent runtime。它继承 Pi 的交互式终端形态，但把编码 agent 常见的高频能力内建成一套统一 harness：文件读写、hash-anchored edit、LSP、DAP、persistent bash / PTY、browser、web search、GitHub、subagent、memory、compaction、rules、session fork / resume / share、ACP / RPC / SDK。

设计动机可以概括为三类成本：

- **降低工具调用可靠性成本**：与其让模型反复拼 `rg`、`sed`、`gh`、浏览器、调试器和补丁语法，不如把它们变成一致的 tool surface。`read` 同时覆盖本地文件、URL、PDF、SQLite、archive、notebook 和 `pr://` / `agent://` / `memory://` 等 internal URL；模型只学一个“像文件一样读”的接口。
- **降低输出 token 与编辑失败成本**：`hashline` 要求模型引用 `[PATH#TAG]` 和行号做 `SWAP / DEL / INS`，而不是重打一大段上下文；snapshot tag 可以发现 stale anchor，no-op guard 可以阻止模型在同一个无效补丁上打转。它把“编辑定位”从自然语言相似匹配压成可验证协议。
- **降低长程状态漂移成本**：subagent 有独立 child session、artifact、`agent://<id>` 输出、`history://<id>` 轨迹、可选隔离 workspace 和 idle / parked 生命周期；memory 把跨 session 的技术决策、流程和坑点压成 project-scoped guidance，但明确要求优先相信当前 repo 证据；compaction 把旧历史变成 first-class session entry，而不是把摘要混在普通对话里。

关键机制：

- **Tool surface 大而统一**：README 列了 32 个工具，但它不是简单堆功能；核心设计是把外部世界收敛到少数熟悉接口：`read` 读一切，`bash` 跑进程，`task` 生成子 agent，`resolve` 接受预览动作，`search_tool_bm25` 在隐藏工具索引里按需唤回工具。
- **Native runtime 取代 shell 拼装**：搜索、shell、AST、highlight、PTY、image decode、token counting 等热路径用 Rust / N-API 内建，避免依赖系统上是否有 `rg/find/bash`，也减少 fork/exec 和跨平台差异。它的判断是：agent runtime 的可靠性不该寄托在用户机器上的零散二进制。
- **Bash / PTY / async job 分层**：`bash` 支持 foreground、client terminal、PTY、explicit background、auto-background。长任务不必全靠 prompt 写 `while sleep`，而是可以变成 job id、progress update、completion injection 和 artifact spill。
- **Subagent 是有生命周期的 runtime 对象**：`task` 可以 batch spawn，支持 schema / yield、isolated workspace、patch / branch merge、async job、concurrency semaphore、idle TTL、park / revive；子 agent 不继承完整对话历史，只拿共享 context、workspace、local artifact 和允许工具。
- **规则与记忆是 runtime injection，不只是 prompt 静态文本**：Rulebook 统一 `.omp`、Cursor、Windsurf、Cline 等规则来源，并支持 Time Traveling Stream Rules：当输出触发规则时中断流、注入提醒、从相近位置重试。memory 则被标注为 heuristic，必须和当前 repo evidence 配对使用。

评价：

- **强项**：它非常适合作为 agent runtime 设计样本。尤其值得学的是 internal URL、hash-anchored edits、subagent artifact protocol、async job、memory 可信度约束、rules 的动态注入，以及“工具多但接口少”的产品手法。
- **代价**：这是一条 maximalist 路线，初始上下文、工具说明、配置面、native runtime 和维护成本都会变重。工具面越宽，模型越需要更好的 tool selection；否则 `search_tool_bm25`、tool gating、role-based model routing 这些机制本身又会变成新的复杂度来源。
- **与 mini-SWE-agent 的对照**：mini-SWE-agent 押注“强模型 + 极简 bash loop”；oh-my-pi 押注“把 agent 常踩坑的工具能力都产品化”。二者不是谁消灭谁，而是两个边界测试：当任务短、repo 简单、模型强时，极简 harness 更稳；当任务需要 LSP/DAP/browser/memory/subagent/跨会话协作时，缺 runtime primitive 会把复杂度推回 prompt 和临时脚本。

对 LoopX / Agent Harness 的启发：短期最值得借的是 protocol 形状，而不是整套大 harness。可以优先沉淀 `artifact:// / agent:// / memory:// / pr://` 这类统一 read surface、hash-based edit evidence、job lifecycle event、subagent yield schema、memory exposure trace、rule injection event；等真实 call site 出现，再决定要不要复制 LSP / DAP / browser / native PTY 这些更重能力。

**2026-08 新进展：`externalThinking` 把“外部草稿纸”做成正式功能**

> 来源：JackCui 公众号《[太刑了，GPT-5.6、Fable 5 被 Oh My Pi 作者攻破：完整导出模型推理记录！](https://mp.weixin.qq.com/s/cMrtKodPly2XqjV7Nvc-Pw)》（2026-08-13）。

- `omp` v17.2.14 加入 `externalThinking`：关闭 OpenAI 模型原生隐藏推理，并给模型提供 `think` 工具，要求模型在回答问题 / 改代码 / 调其他工具前先在 `think` 中写分析；作者先用 `deep_think` 实验在 GPT-5.6 Luna 与 Claude Fable 5 上完整导出了推理草稿。
- 修复版本解决 Anthropic / Google 部分接口没有真正关闭原生推理、导致模型“内部想一遍 + 外部写一遍”的双重消耗。
- 机制本质：思考等级是 system prompt 里的数字，外部工具只是给模型换一张草稿纸；副作用是 tool args 成为可观测、可保存的推理侧信道（安全含义见 [AI-Applied-Algorithms：Stealing Reasoning Traces 与 external thinking](./AI-Applied-Algorithms.md#stealing-reasoning-traces-与-external-thinking推理记录是可提取的侧信道)）。

#### omp²《Harness Playbook》：Agent Harness 是系统软件，不是 while 循环

> 来源：[meng shao X 文章《Agent Harness 不是 while 循环：omp²《Harness Playbook》深度解读》](https://x.com/shao__meng/status/2095799369660576198)（2026-09-04）；原文：[The Harness Playbook — Stencil](https://stencil.so/blog/harness-playbook)，Can Bölük（omp / oh-my-pi 作者，Stencil Labs）。整理时间：2026-09-05，精炼。

**核心命题**：Agent Harness 是系统软件，不是“while 循环 + fetch”。Dijkstra 的“简单是可靠前提”本意是帮实现者推理，不是免除推理责任；Ousterhout 补足另一半——“拥抱痛苦”：把不可避免的复杂性压进少数实现者承担的模块内部，而不是让每个调用者各背一份略有差异的副本。全文以游戏引擎（Source Engine）为参照系：维护权威世界状态、记录变更日志、运行不可信动作、复制状态到多视图、调度 actor、解释命令、适配协议、实时渲染，两类软件几乎同构。

**设计包线（架构测试，不是用户画像）**：想象四种产品同时依赖同一 Harness——多路复用工作区（多 agent 共享目录）、远程驾驶（宿主/客户端信任分裂）、旁观者（只读远程视图 + 不可信展示输入）、软件工厂（全自动 + 敌意仓库/工具输入）。只为一两种场景设计，会把控制器偷运进 TUI、把状态藏在闭包、让扩展跑在引擎进程里；能活过四种场景才会被逼出五条推论：

1. **唯一权威会话**：rewind / fork / resume / 复制 / 检视全部派生自同一份日志化状态；
2. **可信控制面**：策略留在宿主，沙箱只接收有界的执行请求；
3. **有界工作**：工具调用、子 agent、后台任务都是可取消、可限额、可观测的流；
4. **显式兼容性**：模型/厂商怪癖是结构化知识，不是散在调用点的分支；
5. **视图即投影**：TUI、Web、远程客户端渲染同一状态，不各自成为新权威。

**章节要点（精炼）**：

- **状态（3.1）**：Pi/omp v1 的日志只覆盖消息树，todo、重试计数、子 agent 注册表等权威状态活在日志外，存在两个真相来源，违反事件溯源第一原则。证据：官方 78 个扩展示例中 60 个无状态，17 个有状态的只有 2 个正确；文档修不好这种 bug 分布。omp² 把整个会话物化为 DOM/XML 树，日志只是属性变更 patch 流：rewind = DOM diff，prompt = 查询同一棵树，远程复制 = 订阅 patch，渲染 = 投影；增加有状态功能不再给 rewind/fork/resume 增加调用点。
- **运行时（3.2）**：宿主拥有状态、推理、策略、审批、限额与日志；沙箱只放“愚忠 stub”且回流数据必须有界。子 agent 走同一文件系统边界：COW 视图（APFS/btrfs/ZFS/overlayfs）+ 返回 diff，不共享父级可变权威。一次工具调用是带 input/result/diag/usage 子元素的状态流，不是 renderCall/execute/renderResult 三个互不相识的阶段。限额内建于原语：输出截断默认开、`notrunc` 显式才能关；后台 shell、子 agent、守护进程统一成 stdio 形状作业。取消要进程级 kill boundary，不能只靠协作式 AbortSignal。
- **控制面（3.3）**：值走 Convar（声明处自带类型/默认/帮助/标志，持久化/复制/脏跟踪内生）；行为走 Director 栈，候选 yield 经 Pass/Continue/Yield/Push/Done/Fail 流动。Plan/Goal 模式不再各自拥有循环，而是该原语上的普通组合；Director 栈是会话 DOM 子树，rewind 自动移除、resume 自动恢复。
- **推理层（3.4）**：omp v1 的 880 行兼容文件靠 isCerebras 类布尔量嵌套，同一知识重复五六处；omp² 改为 taxonomy → classes → providers 三层声明式知识（KDL）+ 编译器（未知报错、冲突报错、无匹配返回 unknown 而非 false）。Provider 不只 stream；强制工具调用用“软提示 → 无副作用原生 flag → 有界重试 → 代价性硬约束”三级策略；畸形 JSON、重复循环、泄露成文本的工具调用要在适配器内矫正，其余层只收到规范化 turn。
- **工具面（3.5）**：每个 schema 都对每轮征税——工具名册砍到 5 个后 wall-clock 反超 Codex（36.6s vs 42.2s）；动态发现省税但换名册即缓存失效，改用稳定 dyn CLI 发现协议；有界操作集用 schema，开放操作集（浏览器/桌面）用代码表面。内建工具要“深”：Read 一个工具顶别家 20 个；Bash 带解析器与能力边界审批（执行到 `ln` 才问）；AutoQA 给 agent 报工具 bug 的通道。
- **界面（3.6）**：已渲染字符串同时充当布局树、样式树、内容、传输格式与终端程序，是性能、安全、一致性问题的共同根源。omp² 用单遍 RichText 流（267s → 90ms）+ 类型化组件 + 转录协议，并用 TLA+ 形式化验证块生命周期。还要预定义机器可读 UI 验证协议，否则 agent 会自造“看起来在测试”的旁路。
- **技术栈（3.7）**：语言选择即架构——允许二十种局部风格的语言是在让模型先做二十个风格决策。核心 Rust（serde + 编译器安全网），扩展 Python（agent 写得好、AST 支撑 `@remote`、内嵌运行时让 Eval 可靠）。

**评价**：价值在于把 Harness 工程从经验之谈提升为有名字、有边界、可推理的学科问题，且带实证（扩展示例 bug 分布、渲染剖析、wall-clock 基准）。可保留之处：DOM/XML 权威格式、convar/cfg 全面移植、自研 bash 解释器都很激进；对 TypeScript 的否定带个人偏好；omp² 部分已建成、部分仍在推演（issue #9820 确认暂无公开发布日期），多数承诺尚无第三方验证。

**对 Agent Harness 主线的启发**：五条推论与 LoopX 的 durable state / evidence ledger / rewind / resume 目标同构——“唯一权威 + 视图即投影”是它最该借的第一性约束；实现层不必抄 DOM，但任何 session 状态若不能仅从 journal 重放，fork/resume/检查都会是谎言。工具 schema 税、动态发现与缓存失效的权衡，以及“运行时可强制终止单元”也是当前 harness 直接可用的设计判据。

#### 极简 Agent 架构：mini-SWE-agent 的启示

> 来源：[mini-SWE-agent](https://github.com/SWE-agent/mini-SWE-agent) 源码阅读，2026-04-28

mini-SWE-agent（SWE-bench/SWE-agent 团队出品）核心代码仅 ~310 行，SWE-bench verified 达 74%+。其核心洞察：**当 LLM 足够强时，agent 框架应做减法而非加法**。

**架构极简主义**——整个 agent 就是一个 `while True` 循环：query LLM → 执行 bash → 观察 output → 再 query。没有状态机、规划模块、反思循环。

五个关键设计决策：

1. **唯一工具 = bash**：没有 file_editor、search_tool、submit_action。LLM 想编辑用 `sed`，想搜索用 `grep`，想提交用 `echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT`。bash 是最通用的工具接口，避免了 agent 框架替 LLM 做工具选择的决策
2. **无状态执行**：每次命令用 `subprocess.run` 独立执行，不维护 shell session。代价是环境变量/cd 不持久，但换来：代码极简、天然支持沙箱化（`subprocess.run` → `docker exec` 只需换一个 `execute()` 实现）、无僵尸进程/状态污染问题
3. **线性消息历史**：messages 列表即完整 trajectory，无压缩/摘要/后处理。好处：调试友好（所见即所得）、微调友好（直接拿 messages 做训练数据）
4. **Protocol 替代继承**：`Model`、`Environment`、`Agent` 用 Python Protocol 定义接口（鸭子类型），任何实现了 `query()`/`execute()` 的对象都可注入，零耦合
5. **策略编码在 prompt 而非代码**：工作流引导、格式约束、提交协议、环境适配（macOS/Linux 差异）、输出截断逻辑全部在 YAML 配置的 Jinja2 模板中，LLM 自行理解并遵守

**深层趋势**：在 LLM 能力快速提升的时代，agent 框架的复杂度与性能不成正比，甚至可能负相关——越简单的框架，LLM 自由度越高，反而能发挥更强能力。这也呼应了 ICLR 2025/2026 的综合启示：优先收敛 workflow 定义和 schema/protocol 层，而非过早扩张复杂多 Agent 协作。

* 纯prompt
* prompt + function calling
* RAG（Retrieval-Augmented Generation）

  - 向量数据库：把向量存起来，方便查找
  - 当人看：考试答题时，到书上找相关内容，再结合题目组成答案，然后，**就都忘了**

![embeddings_arch](./AI-Agent-Product&PE/embeddings_arch.png)

* Finetuning
  * 值得尝试 Fine-tuning 的情况：
    * 提高模型输出的稳定性
    * 用户量大，降低推理成本的意义很大
    * 提高大模型的生成速度
    * 需要私有部署
  * 一种手段：先用大模型服务，积攒输入输出数据，再用这些数据对小模型做微调

![tech_arch](./AI-Agent-Product&PE/tech_arch.png)



* Notes
  * "准备测试数据"容易被忽略

#### 工具执行的语义反馈：让模型知道实际执行了什么

> 来源：[Harness-Delta Attribution，SWE-bench 30B-A3B 案例与代码摘录](https://wenwen-d.github.io/blog/harness-delta-attribution/appendix.html#swebench)。作者报告，2026-09-27 读完；归因框架与证据边界见 [评估笔记](./AI-Applied-Algorithms.md#harness-delta-attribution涨分后追问靠什么涨的)。

Qwen3-30B-A3B-Instruct-2507 一轮会输出多个 `edit / bash / sh / mswea_bash_command` action block，但该 harness 的解析器只执行第一个，静默丢弃其余部分。模型却以为全部执行成功，后续推理建立在不存在的文件改动上。

`multi_action_feedback` 统计 action block 数量，把被丢弃数量记录下来，在下一轮显式告知：

> ONLY THE FIRST was executed — the rest were NOT run.

同时指出模型自行写出的 “EDIT APPLIED” 不构成执行证据，要求剩余操作每轮一个、重新发出。其余 prompt、编辑工具、40 条消息窗口与 stuck-breaker 沿用所对照的 frontier 配置。

这属于**语义反馈的提升**：把“模型请求了什么、runtime 实际执行了什么、哪些没有执行”之间的差异送回上下文，纠正模型对环境状态的错误判断。更多自然语言反思无法替代实际执行事实；工具的退出码与 stdout 也不能自动说明未执行的其余请求。

| 边界 | 可复用的运行时设计（由案例归纳） |
| --- | --- |
| 请求 → 执行 | 用 parser 实际接受 / 执行的 action 及其 ID 生成回执；明确 `executed / not_run / failed`，不要只相信模型生成的成功标签 |
| 执行 → 效果 | 编辑工具返回是否改变文件、影响范围与验证结果；“调用成功”与“预期效果成立”分开 |
| 部分执行 → 恢复 | 已知未执行的 action 可重新发出；结果未知时先查状态，避免把整批重试变成重复副作用 |

作者对 train-selected 30B-A3B harness 报告 O/T/G=0/6/94，训练成功率 25→58%，独立测试 12→26%（+14 个百分点）。这支持语义执行反馈是有价值的改进，但仍有额外采样预算，不能把全部涨分都归给一句提示语；原文的 G 也不等于已证明任意任务上的泛化。实际工程应修复静默丢弃：要么明确拒绝不支持的批量输入，要么返回逐 action 的执行回执，并让模型据此继续。

#### Coding Agent 反摆烂机制：压力话术背后的 workflow 约束

> 来源：[我用大厂PUA话术调教AI，打了3.25后它再也不敢摸鱼了](https://mp.weixin.qq.com/s/qmTIC6b_PlgvdIhYao4_KQ)、[tanweai/pua](https://github.com/tanweai/pua)、[PUAClaw](https://github.com/puaclaw/PUAClaw)，2026-05-01

PUA Skill 表面是大厂黑话，真正有价值的是把 coding agent 的常见失效模式转成可触发的流程约束。它识别五类“摆烂”：

1. 暴力重试：同一命令/同一思路反复跑，然后宣布失败
2. 甩锅用户：未验证就说环境问题、权限问题、需要用户手动处理
3. 工具闲置：有搜索、读文件、终端权限，却不用工具查证
4. 磨洋工：反复改同一行或同一参数，没有产生新信息
5. 被动等待：修了表面问题就停，不验证、不扩展排查同类问题

它的核心不是“骂 AI”，而是四个机制：

- **失败检测**：连续失败、出现 `I cannot`、建议用户手动处理、未验证归因环境时触发
- **压力升级**：L1 换本质不同方案，L2 强制搜索和读源码，L3 执行 7 项检查清单，L4 做最小复现/隔离环境/换技术路线
- **强制检查清单**：读失败信号、主动搜索、读原始材料、验证前置假设、反转假设、最小隔离、换方向
- **Owner 闭环**：修完必须 build/test/curl/实际运行，并检查同类问题、上下游影响、边界情况和预防措施

对 Agent Harness 的启发：

- 反摆烂不应依赖情绪话术，而应做成 `failure detector -> escalation policy -> mandatory evidence checklist -> verification gate -> handoff report`。
- “不允许问用户”不是绝对规则，而是顺序规则：先用工具排查可得信息，再带着证据问只有用户知道的信息。
- 失败报告也要结构化：已验证事实、已排除可能性、问题缩小范围、推荐下一步、可交接上下文。这比一句“我做不到”更有工程价值。
- 如果后续做 long-run runner，可以把这套机制作为 evaluator/guardrail：当 agent 多次失败、重复调用同类工具、缺少验证证据时，自动插入 `debug checklist` 或切换 recovery mode。

安装上可以试用，但不宜把原版作为默认全局行为。原版 `tanweai/pua` 的 Codex Skill 会广泛自动触发，容易污染日常语气；更稳妥的方式是安装成显式触发的实验 skill，只在调试卡死时手动调用。

#### AI Coding 的过程约束：模型懂原则，不等于会稳定执行

> 来源：用户 AI coding 使用体会，2026-05-09。

强模型通常知道“过程拆细一点、中间产物留存、日志输出完整”这些做法，GPT-5.5 平时也经常能主动这样做。问题不在于模型不知道，而在于这些原则没有硬约束时，执行会漂。

鑫哲说的 `fail-fast`、`KISS`、`DRY` 很典型：它们看起来都是工程共识，但如果不强调、不校验，代码和流程就经常不会按这些共识写。模型也一样。它对“好工程习惯”的贯彻更像一种软倾向，不是稳定 contract。

更底层的解释是：如果训练主要面向结果 reward，而不是过程 reward，模型会有偷懒倾向。只要最后能给出一个看似完成的结果，它就可能省略中间验证、压缩日志、跳过复现、用复杂方案掩盖简单问题。过程质量没有被显式奖励，也没有被失败检测惩罚，就不会自然稳定。

对 Agent Harness 的启发：

- 把工程原则写成 **process contract**，而不是只写进 prompt：必须拆阶段、保留中间产物、输出关键日志、记录假设和验证结果。
- 把 `fail-fast / KISS / DRY` 做成可检查项：是否先做最小复现，是否选择了最小可行改动，是否引入重复逻辑，是否在失败后换了本质不同的路径。
- 对 coding agent 的评价不能只看 final diff / final answer，还要看 trace：有没有复现、有没有验证、有没有保留证据、有没有过早扩大改动面。
- 如果没有过程约束，模型会把“工程原则”当成风格建议；只有变成 gate、lint、checklist、trace evaluator，才会从建议变成行为。

##### ub-mode 对照：过程纪律的收益也要验收

> 来源：zwhu [《评测 Bob 大叔的 ub-mode：我为什么更重视工程门禁》](https://zwhu.github.io/ub-mode-bench.html)（2026-10-30）；实验与报告固定于 [ub-mode-bench `7ce00ee`](https://github.com/zwhu/ub-mode-bench/tree/7ce00ee20ac71931be715abd234f55157f06b066)。以下核对正文、七张图、两轮报告与 Vue 独立验收脚本，未自行复跑实验。

**过程要求合理，不等于附加整套规则一定划算。** 这次四个任务中，普通组已全部通过最终验收；ub-mode 组平均 CRAP 风险分有所降低，同时耗时和业务源码改动更多。它支持继续测量收益与成本，尚不能证明应全面启用或弃用。

[ub-mode 规则](https://github.com/unclebob/ub-mode/blob/57a8bdd/SKILL.md)按“先做对 → 再整理 → 持续练习”组织：失败测试先行、小步修复、简化与去重、CRAP < 10、mutation testing、日志及小步提交。实验比较同一模型的两种配置：A 不加载额外 Skill；C 加载 ub-mode，且提供 crapper、dryer、mutator。**测到的是规则与可用工具的组合效果，不能拆出单条规则的贡献。** 两组交付后都接受共同的外部验收与评分；读取过 Skill 也不等于完整执行了它。

两轮分开统计，不能把不同难度任务混成一个成功率：

| 轮次 | 任务与样本 | 最终验收 |
| --- | --- | --- |
| 小任务 | ufo 的 URL 前缀斜杠、defu 的原型污染、pathe 的 UNC 共享根；3 任务 × 3 模型 × 2 配置 × 3 次 = 54 次 | A、C 各 27/27，通过原有及隐藏测试 |
| Vue | [core PR #15136](https://github.com/vuejs/core/pull/15136)；1 任务 × 3 模型 × 2 配置 × 3 次 = 18 次 | A、C 各 9/9，通过最终独立业务验收；原始隐藏误判另留记录 |

Vue 问题跨四个模块：脚本编译分析模板导入 → 模板编译改变 AST → 缓存失效 → 对转换后的 AST 再分析，导致仅在模板中使用的导入丢失。参考修复涉及 134 行业务源码，补充了小型单点修复之外的场景。

**成本口径必须跟数字一起保留。** 下表均为 A → C；模型简称分别对应 GPT-6.1-Sol、GPT-5.6-Luna、DeepSeek-V4.1-Flash。小任务每格 n=9，Vue 每格 n=3；只在同一模型内比较，CLI、harness、推理配置不同，不据此横排模型。

| 模型 | 小任务：平均分钟 | 小任务：源码改动行 | Vue：平均分钟 | Vue：源码改动行 |
| --- | ---: | ---: | ---: | ---: |
| Sol | 1.74 → 3.97 | 3.78 → 16.22 | 9.24 → 19.49 | 97.33 → 214.67 |
| Luna | 1.59 → 6.94 | 3.44 → 19.67 | 7.72 → 11.51 | 90.33 → 161.33 |
| DeepSeek | 3.57 → 9.59 | 16.11 → 28.22 | 14.75 → 24.17 | 117.00 → 168.67 |

耗时包含执行环境准备和模型／工具阶段，**不含事后外部评分**，也不能直接换算 token 费用。改动量是业务 `src/` 的新增＋删除，包含注释、空行、未提交及新增文件；排除测试与日志，绝非净增代码。更多改动可能来自整理或函数抽取，不能直接等同于更差。Vue 单次波动很大，例如 Luna C 的三次为 27、234、223 行。

![Vue 轮的耗时与业务源码改动：实心点为均值，空心点为单次运行](./AI-Agent-Engineering/ub-mode-vue-cost.png)

图源：[原文 Vue 成本图](https://zwhu.github.io/assets/ub-mode-bench/04-vue-cost.svg)，按原 SVG 渲染保存；每组仅三次，不能忽略散点离散程度。

自动质量指标提供了信号，也暴露了测量边界：

| 指标 | 观察 | 解读限制 |
| --- | --- | --- |
| CRAP mean | 小任务：Sol 5.89→5.06、Luna 5.88→4.99、DeepSeek 6.24→4.98；Vue：12.08→11.26、23.84→11.65、16.30→15.56 | 复杂度与测试覆盖的代理指标，不是 bug 数或故障概率。先算每次改动文件内函数均值，再对运行取均值；A/C 修改的文件可能不同，分母也随之改变。Vue DeepSeek C 仅 n=2。 |
| CRAP max | Vue：Sol 46.67→56、Luna 186.90→42、DeepSeek 123.78→157.68，均为各次最高分再取均值 | 均值改善不代表最高风险函数改善，更不代表每个函数都达到 <10。 |
| 重复代码 | 两轮两组检测出的阈值以上重复对均为 0 | 本轮没有区分度，不能推断全仓没有重复。 |
| Mutation survivor | 小任务：Sol 0.78→0.56、Luna 0.44→0.78、DeepSeek 1.33→0.50；最后一格只有 n=8，其余 n=9 | 方向不一致；幸存变异可能是漏测，也可能行为等价，不是实际漏洞数量。不同修复产生的变异点也可能不同。 |
| Vue mutation | 18 次中仅两次完整完成：Luna A1 为 23、C1 为 12 | 16/18 未完成，无法判断测试强度是否稳定提升；不能拿剩余两项代表整体。 |
| 首提交为失败测试 | 未观测到符合回放标准的首提交证据，另有回放未完整项 | 只检查提交是否仅含测试、修复前失败而最终通过；不能据此断言未提交的编辑没有先写测试。 |

Vue 的评分最多 20 分钟，还受单次总预算 30 分钟约束；修复越久，留给评分越少，改动文件越多又可能生成更多变异点。**缺失与处理方式、耗时、改动范围有关，不能视为随机缺失、填成 0，或算作修复失败。** 后续应将修复与评分预算拆开，校准扫描范围。

##### 输入泄漏与验收误判：评测也需要负例

这篇材料更可复用的部分，是对评测环境和裁判本身的两次纠偏。

1. **断网不等于没有答案泄漏。** 小任务源码是修复前版本，但依赖镜像里 ufo 1.6.4、defu 6.1.7 已含修复，且六次正式运行实际读取过发布实现。作者排除受影响的 36 次正式运行和 6 次试跑，保留原始证据；锁定 ufo 1.6.3、defu 6.1.4，补负向探针与全局 Node 包审计后重跑。pathe 的 18 次有效结果保留。最终干净统计为 54 次正式运行，另有 6 次试跑，不能混入作废样本。去历史、断网、依赖审计仍不能排除模型训练时见过开源答案。
2. **隐藏测试不能把参考实现当业务契约。** Vue Luna C1 复制 AST，保留原始 AST，业务行为正确；隐藏断言却要求原始 AST 必须带 transformed 标记，造成误判。作者保留失败记录，对全部 18 份结果统一复核；从干净旧版本恢复原版测试和固定配置，只覆盖模型生产源码，丢弃模型改过的测试、辅助文件与日志，再加入交付后生成新标识符、自定义分隔符、缓存失效、客户端／SSR 的行为用例。

Vue 独立复核中，旧版本的 **469 项原测试全部通过，但两条新增行为测试均失败**；参考修复和 18 份模型源码都通过原测试及两条新测试。这组负向旧版本与正向参考修复说明新增验收确实能区分目标问题，而非仅重复已有通过结果。[独立验收脚本](https://github.com/zwhu/ub-mode-bench/blob/7ce00ee20ac71931be715abd234f55157f06b066/scripts/audit_vue_source_only.py)使用断网容器、干净基线与前后原始结果哈希核对；这里核对其实现与报告，不声称自行执行，也不扩展为整个 Vue CI、lint 或类型检查已通过。

![评测纠偏：修复环境的依赖泄漏与限定内部实现的隐藏测试](./AI-Agent-Engineering/ub-mode-eval-audit.png)

图源：[原文评测纠偏图](https://zwhu.github.io/assets/ub-mode-bench/07-audit.svg)，按原 SVG 渲染保存。

对前面的过程约束补上一层验收要求：**让独立检查执行，再读取退出状态、报告和实际行为证据；失败带具体诊断返回修复，成功后才进入审查与交付。** 这需要前期定义业务契约、准备能失败的旧版本和可通过的参考实现，持续维护工具版本、阈值、依赖与资源边界；每轮 lint、类型检查、测试和 mutation 也有执行成本。作者偏好这套外部门禁流程，但它没有作为实验第三组，不能声称本次已证明门禁比 ub-mode 更优或更便宜。

结论范围仍限于四个任务、每组合三次，未做显著性检验；普通组全部通过形成成功率天花板。报告中的 seed 只是独立重做编号，不是服务随机种子。若要决定默认配置，应在更易失败的任务上继续测失败率、维护性、过程执行与完整成本；本次不能给出普遍结论。

可复核数据：[小任务报告](https://github.com/zwhu/ub-mode-bench/blob/7ce00ee20ac71931be715abd234f55157f06b066/reports/overnight-2026-10-29.md)、[Vue 详细报告](https://github.com/zwhu/ub-mode-bench/blob/7ce00ee20ac71931be715abd234f55157f06b066/reports/vue-2026-10-29-detailed.md)。

#### Manus-mono：统一上下文与逐步补齐的交付能力

> 来源：hidecloud [《用 Manus 改造 Manus，AI Native 组织改造的实践和思考》](https://mp.weixin.qq.com/s/I_hNNAf7LFBf5nJ0rEJHig)（2026-10-26）。以下依据作者正文，未读取 Mono 内部代码、规则或运行记录，不将自述当成实现审计。

Manus-mono 是跨仓库工作的统一入口和面向 AI 的说明书：记录各仓职责、协作关系、业务知识与研发规范，按任务拉取所需仓库；它没有把各仓代码物理合并。统一的是可发现的上下文与工作路径，不能仅凭名字认定为传统 monorepo。

作者给出的演进链是“上一阶段能做了，下一处等待就暴露出来”，每一步补足不同的交付条件：

| 能力 | 本阶段解决的问题 | 验证或权限边界 |
| --- | --- | --- |
| 全局上下文 + Git worktree | 多仓割裂使单个负责人和 AI 难以贯通各端；独立工作树支持并行改动。 | 说明书使相关知识可发现；是否真的读全并理解，仍需任务级检查。 |
| 完整本地环境 | 每次修改都等待推到测试环境。作者称由 5–10 分钟缩到几秒验证。 | 本地快速反馈不替代线上条件与端到端验收；耗时是作者自述。 |
| 线上排查工具 | 缺日志、配置与异常记录，AI 无法继续定位。 | 在权限控制下读取；可观察生产不等于可修改生产。 |
| 发布流程工具 | 实现完成后，操作环节仍会卡住。 | 补齐 AI 可操作的步骤，审批权保留在人。 |
| 测试账号 + 浏览器 / 手机模拟器 | 交付吞吐提高后，结果验证成为新瓶颈。 | 走真实业务流程；注册、支付等测试过程可逐步录屏供人检查。录屏展示了什么与业务验收通过是两件事。 |

发版等重复协作也进入这条链：运维将原来需要反复协助的流程写进 Mono，其他成员及其 Agent 可按同一路径复用。模型调用与成本变更有事前确认要求，代码审核机器人审全量合入，支付等关键模块有专门规则。规则的具体执行层、覆盖率、绕过防护与误报率未公开，不能据此推断所有约束都已由程序强制。

可复用的工程判断：不要把“给 AI 一本说明书”当成全部方案；按真实阻塞补齐 **上下文 → 可执行工具 → 快速反馈 → 权限/审批 → 结果证据**。这和下文 Codex 的“Review → AGENTS.md → Lint/CI”路径互补：一条扩展端到端可达性，另一条把反复出现的工程规则做成可检查约束。模型审查的投入与可靠性也应单独度量，不能用代码量或会话并发证明交付质量。

市场数字同事将工具缺口送入反馈接口、再触发 Automations 开发任务，是工具使用到工具改进的入口；正文没有说明去重、预算、开发失败处理或验收发布状态机。这些属于迁移时需要补齐的设计，不能当成 Manus 已公开的合同。产品与组织侧见 [Manus 案例](./AI-Agent-Product&PE.md#manus用真实工作改造-agent-与组织)。

#### Codex 仓库实证：从一人手写到百人多 agent 并行

> 来源：[meng shao X 文章《让 Codex & Claude Code 联手分析 Codex 开源仓库，能学到什么？》](https://x.com/shao__meng/article/2095683531708276836)（2026-09-04，推文入口：[2095683531708276836](https://x.com/shao__meng/status/2095683531708276836)）；原始分析：[John Wang - Learnings from the Codex repo](https://johnjwang.com/post/2026/08/27/learnings-from-the-codex-repo/)（2026-08-27）。整理时间：2026-09-05。

因为 openai/codex 开源且是“用 SOTA agent 开发 agent”的生产仓库，John Wang 用 Codex 与 Claude Code 直接分析仓库元数据，把它当作 Agentic Engineering 的 ground truth 样本。核心数据变化：

| | 2025.05 | 2026.03 | 2026.08 |
|---|---|---|---|
| 月提交数 | 98 | 791 | 893 |
| 常规贡献者（≥5 commits） | 2 | 28 | 35 |
| 最活跃作者占比 | 91% | 14% | 18% |
| 典型活跃日并行作者数 | 1 | 12 | ~18 |
| 典型活跃日触及的 Rust crate 数 | 4 | 16 | ~28 |

月提交量约 8 倍增长，团队扩到 137 人、大多在独立 crate 并行。作者不把增长全归给 agent，而是三个因素叠加：coding agent 大量使用、激进扩招、以及对护栏和自动化规则的重投资。commit 数本身是不完美指标，但“同一天多人改动代码库更多区域”是独立证据。第三点是全文重心：人和 agent 越多，“如何工作”的规则越重要。

**AGENTS.md：把踩过的坑编码成规则**。主文件 322 行，明显反复删减过。四条代表性规则：

1. 禁止修改 `CODEX_SANDBOX_NETWORK_DISABLED_ENV_VAR` / `CODEX_SANDBOX_ENV_VAR` 相关代码——agent 看到测试里的沙箱/网络检查“妨碍”通过时，倾向于顺手修掉，把测试中观察到的作弊行为直接写成禁令；
2. 不为静态定义的值写测试、不为已删除逻辑写否定测试——agent 擅长生成“看起来很严谨”但没有回归价值的测试，明确“不要测什么”才能聚焦真正会坏的行为；
3. 改动 agent 逻辑必须加集成测试——agent 行为来自 context / tools / model response / turn loop 的组合，小单元测试回答不了“agent 会不会做对”；
4. 避免 bool / 含义模糊的 Option 参数，无法改 API 时也要在字面量旁写精确 `/*param_name*/` 注释。

**规则三级演进：Review → AGENTS.md → Lint/CI**。最有价值的是团队没让规则停在指令层：`foo(false, None, 1000)` 必须写成带参数名注释的形式，随后用自定义 lint 校验注释与函数定义参数名完全一致（2026-03 引入，几天内覆盖整个 Rust workspace，再进 Bazel CI）。规则出现时间也呈渐进史：AGENTS.md 支持 2025-05 落地 → 夏季测试指南 → 2026-02 快照要求 → 03 月 codex-core 警告 → 04 月 trait 指南 → 06 月模型上下文与改动大小规则。归纳模式：问题先在 code review 中反复出现 → 写进 AGENTS.md 让人和 agent 动手前看到 → 规则稳定后变成 lint / CI。不是每条都走完，但代价高且可客观判定的会走完；Codex 现有 38 条 lint 规则。

**测试重投资 + 分层执行**。测试约 61.5 万行、占代码库 40%；另用约 7000 行、300+ commit 自建 mock 框架，能 stub Responses API 并跑真实 Codex thread（调工具、处理审批、多轮迭代），把 agent loop 变成确定性可测对象。测试深度随代码接近部署递增：本地只跑受影响 crate；合并前 CI 用 Bazel 在 macOS / Linux / Windows 跑兼容测试，大任务分机 + 远程缓存；合入 main 后全量 Cargo 测试跑 5 种平台/架构组合，分发到多机执行。agent 写测试越快，套件越慢——解法不是砍测试，而是分阶段执行。

**迁移：Feature flag 推进，Lint 锁定**。TUI 迁移：3/16 在 `tui_app_server` flag 后建立并行实现 → 10 天后默认开启 → 稳定后删旧实现、退役 flag（配置仍接受旧 flag 防用户报错）→ 两周后加 CI 规则禁止 TUI 直接 import codex-core。“清理一次依赖容易，但在大团队里总有人会加回去，除非 CI 拦截。”

**结论：实现变便宜后，经典工程要素反而更重要**。速度来自 agent + 扩招叠加，支撑叠加的是“代码库明确组织成给 agent 提供上下文”，以及对测试、边界、lint、招人的持续投资。

对 Agent Harness / 本仓库的直接启发：

- AGENTS.md 不是“写在 README 里的建议”，而是可演进的 process contract：规则要经历“review 里反复出现 → 指令文件 → 确定性 lint/CI”的升级路径，且 agent 时代要同时写“禁止做什么”（agent 擅长的 plausible-looking 假工作，如静态值测试、删否定测试、顺手修沙箱检查）。
- agent loop 核心逻辑的测试必须跑到真实 turn loop：fake model stream / stub HTTP + 真工具与审批路径，是比单元测试高一个可信级的确定性测试形态，值得作为 eval substrate 参考。
- 人与 agent 规模扩大后，跨 crate 并行靠独立边界 + 自动检查，而不是靠所有人记住约定；迁移成果用 CI 规则“锁住”，防止退化性 import 悄悄回来。
- 测试成本要按“离部署多近”分档：本地快、CI 中、main 后全量，避免 agent 生成测试的速度反噬开发速度。
- 组织级产能度量可对照 [OpenAI 研究加速度自披露](./AI-Algorithms.md#openai-研究加速度自披露coding-agent-如何改变前沿实验室的研发流程2026-09)（2026-09）：agent 工时 / 人类工时 3.14×、4+ 并发 agent 的研究者占 74%，且披露了可抄的口径——子 agent 单独计数、auto-review 线程计入、`codex exec` 等程序化入口排除、同 turn 内空闲 > 30 分钟不计 active。

#### Codex Sub-agent：控制域、消息与恢复

完整调研见 [Codex Sub-agent：架构、执行、通信与恢复](./Codex-Subagent.md)：从顶层协作模型到 Rust 调用链，保留 prompt 原文、InputQueue 源码、三张机制图、跨任务通信与版本边界。本节保留工程综述。

> 基于公开/开源材料分析：[官方 Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)；`openai/codex` main 固定为 `7498521d288b9b3b96ffba4eedf089d8d6e06a84`（2026-09-18），另对照稳定版 `rust-v0.155.0`。以下是源码与测试阅读结论，未运行上游测试或真实多 agent 故障实验。

Codex V2 在同一 root 控制域内复用完整 agent loop：每个 child 有独立 Session / 模型上下文，同一树共享 AgentControl 和通常的工作环境。ThreadManager 管已加载线程，AgentControl 管树内身份、通信与容量；普通 spawn 不自动创建独立 worktree。模型负责拆分和汇总，runtime 不自动建立业务 work DAG 或验收合同。源码：[AgentControl](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/agent/control.rs#L126)、[ThreadManagerState](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/thread_manager.rs#L395)。

| 机制 | 实际边界 |
|---|---|
| 工具生效 | 配置 override、已恢复的 session version、模型 catalog、provider 和工具暴露共同决定；`multi_agent_v2=false` 不排除模型 catalog 选择 V2；工具可用与用户授权派发分开。 |
| 六工具 | `spawn_agent / send_message / followup_task / wait_agent / interrupt_agent / list_agents`；V1 的 `send_input / resume_agent / close_agent / fork_context` 不混入 V2 契约。 |
| 寻址 | AgentPath 在 root 控制域内解析为 ThreadId；兄弟用绝对路径直接投递，不经父模型转发；UUID 也不能跳过已知 agent 校验。 |
| 收信与启动 | send 是 queue-only，follow-up 请求启动空闲目标；运行中可合入同一 turn。存在 outstanding durable sleep 时，普通 mail 也有唤醒路径。成功提交不等于消费或完成。 |
| 等待 | wait 等调用者 mailbox / steer 活动，不接受 target，不提供 all-join；默认 30 秒、最小 10 秒、最大 1 小时，可配置。 |
| 结果归属 | 标准最终答案回直接父节点；成功完成 activity 可归 follow-up 实际发起者。兄弟 requester 要正文，应明确 reply-to；queue-only 完成消息不保证启动普通空闲 parent。 |
| 中断 | 停止当前执行不等于回滚副作用；Interrupted 不沿标准最终结果路径通知父节点。 |

入口：[版本选择](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/config/mod.rs#L1543)、[工具注册](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/tools/spec_plan.rs#L1242)、[投递](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/agent/control/delivery.rs#L77)、[mailbox 合流](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/session/input_queue.rs#L152)、[完成路由](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/session/mod.rs#L2426)。

**上下文与配置分开。**`fork_turns=all/N/none` 控制历史范围；all 仍经过过滤，保留主要消息与可用 checkpoint，不复制普通关联工具轨迹、reasoning 或父累计 token 使用。它不是进程快照。main 与 0.155.0 的 V2 允许全历史 fork 应用显式模型/role 配置，但具体宿主可以有更严格工具约束，不能跨部署泛化。源码：[历史投影](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/agent/control/spawn.rs#L67)、[child 配置](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/agent/child_config.rs#L51)。

**角色文件不是任意权限覆盖层。**当前 main 与 0.155.0 都只投影 `AgentRoleOverrides` 白名单字段，并允许关闭部分能力；sandbox、MCP、provider、notify 等不会因为出现在 role TOML 里就成为新的有效权限。官方页面“可覆盖同样 session 设置”的宽泛描述与此实现不一致；不能只靠 `sandbox_mode="read-only"` 的 role 配置证明强制只读。源码与测试：[role.rs](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/agent/role.rs#L37)、[不能扩展父权限](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/agent/role_tests.rs#L433)。

**容量有三维。**registered identity、resident runtime、active turn 分开。V2 的执行计数与 LRU 驻留管理并存；仅 Completed/Errored/Interrupted、无 active turn 且无 pending mail 的对象可被卸载。`[agents].max_concurrent_threads_per_session=N` 不含 primary；内部 `[features.multi_agent_v2]` 同名字段 K 含 primary，子额度为 K−1；源码默认 K=4。V2 不沿用旧 max_depth 限制。`list_agents` 列举已加载对象，而 context 名单可保留未加载 direct child；名单 8 项/1,024 bytes 只是显示限制。源码：[配置口径](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/config/mod.rs#L2704)、[驻留](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/agent/control/residency.rs#L16)。

**持久化不等于 durable mailbox。**ThreadStore 保存历史，AgentGraphStore 保存父子边；InputQueue 入队仍是内存操作，不能推出 durable ACK / exactly-once。重载要求有效身份、历史、版本、环境和容量；外部 child 冷恢复还需已加载直接父节点校验。建议将 `work_id / requester / executor / reply_to / artifact_refs` 与 agent、turn、message ID 分开，独立记录结果与验收。源码：[恢复](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/agent/control/spawn.rs#L318)、[入队](https://github.com/openai/codex/blob/7498521d288b9b3b96ffba4eedf089d8d6e06a84/codex-rs/core/src/session/input_queue.rs#L124)。

**InputQueue 按收件 Session 划分。**每个已加载 root/child 有自己的 mailbox，不同发信人共用收件人的 `Mutex<VecDeque<…>>`。路由在入队前用 target → ThreadId 完成；author 从调用者运行上下文取得，recipient 从已解析目标取得。每个 Session 另有容量 512 的操作提交通道，每个 active turn 又有 pending-input 缓冲；watch 只报活动。消费先取 turn-local input，再 drain mailbox，因此只保证单 mailbox 入队顺序，不是全局 FIFO。详见 [InputQueue 的所有权与消费顺序](./Codex-Subagent.md#721-inputqueue队列归属收发身份与消费顺序)。

**跨独立任务消息走另一入口。**`send_message_to_thread` 在核验的公开 TUI 中通过本地 MCP → App-server `turn/start.toolOutput`，接收端成为 `call_id=None` 的独立 FunctionCallOutput：活动普通 turn 加入 pending input，空闲则启动 RegularTask；不会先进入树内 mailbox，也不会自动获得父子归属或用户授权。发送成功只表示提交，结果另由 wait/read 或显式回信获得。详见 [跨任务通信的完整链路与生效条件](./Codex-Subagent.md#11-跨任务与外部-agent作为边界理解不混进核心协议)（该节另固定到 2026-09-19 的 `78245b47af2a…`）。

### Context、退化诊断与模型可观测性

#### Context Management 与 Token 效率

上下文优化要分别考虑**状态表示、历史工作集、推理状态续用和缓存复用**：保存了结构化状态，不代表模型看到了正确内容；下一次输入更短，也不代表总费用更低。下面先区分推理状态与缓存，再看[任务树如何参与执行循环](#任务树驱动的上下文编译spine)。

##### 推理状态、用户轮与任务边界

**推理状态保留（thinking retention）**：可见聊天历史完整，不代表下一次调用仍能使用之前的推理状态。Reasoning summary 是可读摘要，也不等于可续用的 reasoning item。保留后者可能减少工具往返中的重复推理；具体质量收益需要评测，不能仅凭“忘了前文”的表现判断状态丢失。

- **轮次边界与任务边界不同**：同一用户轮可包含多次工具往返，同一任务也可跨多个用户轮。消息角色、用户轮和任务完成不能简单画等号。
- **传回历史与实际使用分开看**：OpenAI Responses API 在支持的模型上提供 `reasoning.context`：`current_turn` 不把更早轮次的推理纳入下一次采样；`all_turns` 允许使用可用且兼容的历史推理。后者不能补回缺失的 item，切换模型族也可能失去兼容性；应检查响应中的实际模式，不能由 API 能力反推客户端已启用。
- **续用依赖完整历史链路**：可通过 `previous_response_id`、conversation 或完整重放历史传递状态；无存储模式可回传带 `encrypted_content` 的 reasoning item。只拼接最终回答或摘要，不能等价替代这些 item；也不需要导出原始思维链。
- **Compaction 是另一种操作**：它用更短的表示保留关键状态；是否压缩、是否保留跨轮推理，需要分别检查。长程任务仍应外置可复核的结论、证据、约束与待办，兼顾状态连续性、上下文成本和陈旧信息。

压缩 Prompt 是否真正保住任务谓词、可执行状态与完成进度，需要在同一环境状态下比较压缩前后的 continuation；归因方法、真实失败案例与硬上下文边界见 [PAIR：用同状态反事实续跑归因压缩损伤](./AI-Applied-Algorithms.md#pair用同状态反事实续跑归因压缩损伤)。

来源：[OpenAI 推理状态保留](https://developers.openai.com/api/docs/guides/reasoning#preserve-reasoning-across-calls)、[Reasoning summaries](https://developers.openai.com/api/docs/guides/reasoning#reasoning-summaries)、[Compaction](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide#compaction)（核验于 2026-09-23；支持范围以模型文档为准）。缓存影响另见 [上下文编辑与缓存观测](./LLM-MLSys.md#上下文编辑与缓存观测)。

##### 历史膨胀、前缀缓存与推理协同

> 以下为文章的工程观察与判断，不是统一配置下的对照实验；其中费用、可压缩比例与缓存故障应结合具体版本核验。来源：[Agent Token 的虚假繁荣：停止用消防水龙头浇花](https://zhuanlan.zhihu.com/p/2024430002955986777)
> 整理时间：2026-04-07

**Claude Code 的 Context 问题**：

Anthropic 封锁第三方 harness（如 OpenClaw）使用 Claude 订阅，客观上在倒逼这些框架改进 Context Management。核心问题在于：

- **Session Context 构造未考虑 Cache 复用**：整个 Session 的 Context 构造方式，从一开始就没有为 Prefix Cache 的复用做过认真的设计
- **Token 浪费的三个来源**：
  1. 重复传输已经处理过的 Context
  2. 重复 Parse 已经确认的 Tool Call 结果
  3. 维护一个不断膨胀但信息密度极低的 Conversation History
- **Resume 功能的 Bug**：会导致 KV Cache 直接无法命中

**Token 膨胀的代价**：

类比 RAM 膨胀——1969 年 64KB 内存把阿波罗号送上月球，2026 年打开一个网页 500MB 内存开销轻轻松松。但 LLM 推理不同：

- Token 膨胀的代价是真金白银：GPU 集群的电费、用户的订阅费、整个行业的 Compute Budget
- 这个代价会随着 Agent 使用量的增长指数级放大
- 如果在 Agent 时代早期不建立"Token 应该被高效使用"的工程纪律，后期补课成本极高

**优化方向**：

对于那些动辄消耗 700K Token 的长 Session，可以通过以下方式用 10% 的 Token 完成相同任务：
- 更聪明的 Context 压缩
- 更合理的 Prefix 复用策略
- 更精确的 Tool Call 调度

**Agent-Inference 协同设计**：

现状是 Agent 框架和推理引擎完全解耦——Agent 把推理引擎当成无状态 API，每次携带完整 Context。协同设计的方向：

- Agent 框架感知推理引擎的 Cache 状态，主动构造 Cache 友好的请求
- 推理引擎理解 Agent 的 Session 语义，在 Cache 淘汰策略上做更智能的决策

关于“状态复用”更系统的机制（语义锚点 + radix prefix tree + 循环层 checkpoint）见 [LLM-MLSys.md - Agentic State Reuse](./LLM-MLSys.md#agentic-state-reuse面向-agent-上下文编辑的状态复用)。核心判断是：Agent 每轮编辑上下文都发生在语义块边界（thinking / tool call / tool output / turn），这正是 serving 侧 checkpoint 的最佳锚点；把 context 编辑做成语义块级操作、保留稳定前缀，是让 prefix cache 和 recurrent state 真正复用得起来的前提。FreeToken 把这条链路做成了端侧 serving 系统（多轮 TTFT 降 65-80%），证明它不是论文概念而是可工程化的收益。

**市场判断**：GPU 算力的供给弹性远小于 DRAM，Token Efficiency 是决定谁能活下来的核心竞争力。

#### Codex 的上下文压缩

以 `openai/codex` 的 `a0a30c4`（2026-11-20）为源码快照；以下主线是**本地模型生成交接摘要**的路径。provider 支持时会走服务端 V2 压缩；`TokenBudget` 模式另有直接重建窗口、不调用摘要模型的路径，不能把本地算法概括为所有 Codex 部署的行为。[路径选择](https://github.com/openai/codex/blob/a0a30c40e8dbcc44af52e2df64dcce64368d4422/codex-rs/core/src/tasks/compact.rs)

##### 触发时机与压缩范围

| 时机 | 条件与行为 |
| --- | --- |
| 轮首 | 新用户输入写入历史前，检查已有上下文是否达到自动压缩阈值或可用窗口上限 |
| 轮内 | 模型 / 工具步骤结束后，若还需继续且达到阈值，则压缩再进入下一步 |
| 轮末，可选 | 最终回答后达到可用窗口的配置比例或自动压缩限制，且没有待处理输入或取消信号时压缩；`model_post_turn_compact_threshold_percent` 未设或为 0 时关闭 |
| 切换模型 | 换到更小窗口且当前上下文已超出相应限制时，通常先用旧模型压缩；不是每次换小模型都压缩。压缩兼容性 `comp_hash` 已知且发生变化也会触发 |
| 手动 | `/compact` 主动请求压缩，不要求先达到阈值 |

默认 `total` 计数口径下，已知声明窗口 W 时，自动阈值为其 **90%**；若模型 metadata 或 `model_auto_compact_token_limit` 给出 L，则取较小值：

$$
T=\begin{cases}
\lfloor 0.9W\rfloor,&\text{未指定 }L,\\
\min\!\left(L,\lfloor 0.9W\rfloor\right),&\text{已指定 }L.
\end{cases}
$$

例如 W=200K，默认 T=180K，另设 L=150K 则提前到 150K。可用窗口还由 `effective_context_window_percent` 留出余量；轮末比例与自动阈值分别配置。`model_auto_compact_token_limit_scope=body_after_prefix` 可改为只计算本窗口稳定前缀之后的增长，但完整输入仍受可用窗口约束。[窗口计算](https://github.com/openai/codex/blob/a0a30c40e8dbcc44af52e2df64dcce64368d4422/codex-rs/protocol/src/openai_models.rs#L573)、[触发实现](https://github.com/openai/codex/blob/a0a30c40e8dbcc44af52e2df64dcce64368d4422/codex-rs/core/src/session/turn.rs#L1751)、[官方配置](https://developers.openai.com/codex/config-reference/)

**压缩对象是当前 Session 的活动模型历史**：此前压缩产生的摘要也可能在其中。它不是把磁盘里全部原始会话记录重新读一遍，也不会自动合入其他 Session 的完整历史。

##### 本地摘要：准备输入、请求模型与超窗重试

1. 克隆活动历史，在副本末尾追加压缩提示词；生成请求时规范化历史，补齐工具调用缺失的结果、移除不合法的孤立结果。图片 / 音频按模型支持情况处理，无法解析的附件可能替换为占位文本，**不是统一删除全部非文本内容**。
2. 用选定模型发起普通生成请求，`Prompt.tools` 默认为空，生成交接摘要；通常使用当前模型，模型切换压缩可能使用旧模型。
3. 若摘要请求本身报 `ContextWindowExceeded`，从压缩副本移除最老的 item 后重试；若该 item 属于工具调用—结果对，会连带维护配对。删到无法继续仍超窗时返回错误，不保证一定成功，也不是直接删除原始存档。

默认提示词如下，可由 `compact_prompt` 覆盖：[提示词原文](https://github.com/openai/codex/blob/a0a30c40e8dbcc44af52e2df64dcce64368d4422/codex-rs/prompts/templates/compact/prompt.md)。

```text
You are performing a CONTEXT CHECKPOINT COMPACTION. Create a handoff summary for another LLM that will resume the task.

Include:
- Current progress and key decisions made
- Important context, constraints, or user preferences
- What remains to be done (clear next steps)
- Any critical data, examples, or references needed to continue

Be concise, structured, and focused on helping the next LLM seamlessly continue the work.
```

##### 重组：近期用户输入、规范上下文与摘要

1. 从压缩前的会话快照中，**由新到旧选择多条真实用户消息**，排除旧摘要，合计预算为 **20,000 个估算 tokens**，再按原顺序保留；不是只取最后一条，也不是给整个压缩结果限制 20K。文本估算按 UTF-8 字节数除以 4 向上取整，不是“四个汉字一个 token”。
2. 普通用户消息保留路径提取其文本部分，预算不足时截短；不会把图片自动 OCR 成文字。当前实现另有显式保留项、待处理消息等路径，因此也不能说压缩后必然只剩纯文本。
3. 重建基础指令及权限、环境等规范上下文，通常把后者插在最后一条真实用户 / Agent 消息之前，再附上带 `SUMMARY_PREFIX` 的交接摘要。没有真实消息时退到摘要之前。可概括为“基础指令 / 稳定前缀 + 近期保留消息及重注入上下文 + 摘要”，而非让模型自行复述权限。
4. 轮首压缩发生在本轮用户输入写入之前，因此本轮输入随后追加在压缩结果之后。安装替换历史、保存压缩检查点，再重新估算 token 并回到执行流程。

**重新估算不等于无条件反复压缩直到达标。** 本地压缩函数安装一次结果后返回；后续控制流可能再次触发压缩、继续模型步骤或因错误中止。明确的重试循环之一是“摘要请求超窗 → 缩减副本输入 → 重试”，不要与压缩完成后的控制流混为一谈。

源码：[本地摘要与安装](https://github.com/openai/codex/blob/a0a30c40e8dbcc44af52e2df64dcce64368d4422/codex-rs/core/src/compact.rs#L266)、[保留用户消息与 20K 预算](https://github.com/openai/codex/blob/a0a30c40e8dbcc44af52e2df64dcce64368d4422/codex-rs/core/src/compact.rs#L733)、[历史规范化](https://github.com/openai/codex/blob/a0a30c40e8dbcc44af52e2df64dcce64368d4422/codex-rs/core/src/context_manager/history.rs#L1230)、[文本 token 粗估](https://github.com/openai/codex/blob/a0a30c40e8dbcc44af52e2df64dcce64368d4422/codex-rs/utils/string/src/truncate.rs#L94)。以上为静态源码核验，未运行压缩实验。

与 [Spine](#任务树驱动的上下文编译spine) 的区别：这里主要按窗口压力对活动历史做整体交接，Spine 则在语义工作范围结束时折叠局部过程。二者都需要检查摘要有没有丢失下一步依赖，不能只用压缩率判断质量。

#### 任务树驱动的上下文编译：Spine

来源：[论文 v1](https://arxiv.org/html/2610.37224v1)《Spine: Compiling Subtask Trees into Structured Context for Long-Horizon Coding Agents》、[SpineCodex](https://github.com/GhabiX/SpineCodex/blob/846cc3ceeed99d9f86520f236e1cfc3d330699e5/README.md)。2026-11-17 读完论文正文、结果表和关键图，并核对核心源码；Spine 源码固定于 `846cc3c`，LoopX 对照固定于 `68fe178`。当前实现晚于论文，不能假设与被测版本完全一致；未安装运行或复现实验。Spine 是上下文机制，SpineCodex 是接入 Codex 的发行版，另有 SpinePi；与 Spine Swarm 不是同一项目。

**共同方向是用结构化状态表示和优化上下文，区别在于状态范围与接入深度。** Spine 与 agent loop 协同设计，在模型采样边界把任务树编译成输入；LoopX 的跨 harness 抽象更多在 loop 之上交付目标、工作和证据状态，当前 Progressive / Delta 主要优化这部分交付。两者都持久化，不能简化成“临时会话记忆 vs 持久状态”。

##### 工作范围：把任务分解与执行者选择拆开

平铺历史分不清“已经结束的过程”和“马上还要用的工作状态”。按长度或时间压缩，可能删掉待实现阶段刚读过的代码，迫使 Agent 重读。递归子 Agent 能形成局部边界，却为每个边界支付委派、等待和消息协调成本。Spine 让**同一 Agent 内的局部任务也有进入、返回和嵌套结构**，无需每次创建新执行者。

SpineTree 保存有序交互和工作范围：任务描述、父子关系、局部历史与返回结果。可类比带记忆的函数调用栈：局部工作结束后，父任务消费返回值并继续；原始过程仍保存在历史中，不再每轮完整输入模型。

| 操作 | 状态变化 | 边界 |
| --- | --- | --- |
| `Open(d)` | 同一 Agent 进入描述为 d 的子范围 | 建立局部边界，本身不缩短上下文，也不消除继承的父上下文 |
| `Close(μ)` | 结束当前非根范围，向直接父范围返回 μ | 局部返回，不证明 Todo 或整个目标验收通过 |
| `Next(μ,d)` | 结束当前范围，再进入同级新范围 | 一次操作完成返回与继续 |
| `Spawn(tasks)` | 委派独立并行任务 | 当前实现为 fork–join：父执行暂停，子结果按任务顺序汇合后恢复 |

一个范围可以跨很多模型调用和工具往返。**模型调用、宿主用户 Turn、Spine scope、LoopX Todo 是四种不同边界。** 只有人为把它们对应起来，才能类比成“每次 session turn refresh”；不能把这种类比当作源码中的一一映射。

![Spine 原文图 5：交互与边界编译成任务树，再生成线性模型输入](./AI-Agent-Engineering/spine-context-compiler.png)

前端把消息和边界操作解析为树，后端将树投影为下一次线性模型输入：**尚未结束的祖先范围 + 已结束分支的返回结果 + 当前范围的交互**。嵌套类似匹配括号，先结束内层再返回外层。模型选择语义边界，runtime 校验状态转移；结构合法不等于分解合理或记忆充分。[论文 §3–4](https://arxiv.org/html/2610.37224v1#S3)、[编译器](https://github.com/GhabiX/SpineCodex/blob/846cc3ceeed99d9f86520f236e1cfc3d330699e5/codex-rs/spine-core/src/compiler.rs)

##### 返回与刷新：保留依赖，退出局部过程

父任务前缀为 Q，已结束子任务的详细历史为 B，返回记忆为 μ。一次返回可概括为：

$$
Q\mathbin{\Vert}B\longrightarrow Q\mathbin{\Vert}\mu
$$

父前缀尽量不变，有利于前缀缓存继续命中。这里缓存的是**编译后的线性请求前缀**，不是服务端原生缓存整棵语义子树；是否命中、缓存计价和有效期仍由模型服务决定。输入缩短、缓存命中、调用次数和最终费用是不同指标。

“只保留编译后的最新状态”也要限定：已结束的局部过程会退出默认输入，但未结束的父任务历史和当前工作仍在；不是每轮把全部历史改写成一个最新 JSON。当前 [reducer](https://github.com/GhabiX/SpineCodex/blob/846cc3ceeed99d9f86520f236e1cfc3d330699e5/codex-rs/spine-core/src/reducer.rs)还保留锚定用户消息与子节点 memory slots，结合本节点返回结果，避免全靠外层模型重新转述所有子任务知识。

返回记忆至少应保住：改了什么版本、验证了什么、关键决策与被否定的路线、尚未满足的约束和风险、原始证据指针、下一步影响。“已完成，测试通过”通常不足以承载这些依赖。配置要求按有界语义义务分范围，并允许边界操作与已经就绪的普通工具同轮提交，减少纯管理调用；根范围主要协调。[当前工具配置](https://github.com/GhabiX/SpineCodex/blob/846cc3ceeed99d9f86520f236e1cfc3d330699e5/codex-rs/spine-core/config/spine.toml)

需要保留的实现边界：

- `Spawn` 时父执行不持续监督；需要中途干预时应选择其他协作模式。共享文件系统修改没有事务隔离，仍需划分写入范围与集成责任。
- 开放范围和返回结果仍可能增长，系统继续与宿主 compaction、checkpoint、resume 配合，不保证无限上下文。可选的 `.codex/spinetree/` memory 导出不是唯一持久化来源。[压缩协调](https://github.com/GhabiX/SpineCodex/blob/846cc3ceeed99d9f86520f236e1cfc3d330699e5/codex-rs/core/src/spine/coordinator/compact.rs)、[记忆导出](https://github.com/GhabiX/SpineCodex/blob/846cc3ceeed99d9f86520f236e1cfc3d330699e5/codex-rs/core/src/spine/memory_projection.rs)
- 保存原始历史不等于后续一定会检索或正确使用它，也不等于自动学会新 skill 或更新权重。返回摘要漏掉任务谓词、变量和验证缺口，仍可能造成 [PAIR 所诊断的压缩损伤](./AI-Applied-Algorithms.md#pair用同状态反事实续跑归因压缩损伤)。

**Nushell 迁移案例。** AgentDiet 将九个文件的检查历史从约 11.7K 压到 1.6K tokens，但实现尚未完成，随后两次响应各重读了七个文件的重叠范围。递归子 Agent 在一次迁移 milestone 中出现 14 次创建尝试（3 次线程上限失败）、8 次状态查询、12 次等待、8 次消息、6 次中断。两者分别暴露“压缩太早而返工”和“靠委派建立每个边界”的成本。

![Spine 原文图 9：内层返回继续 parser，外层返回继续整个迁移](./AI-Agent-Engineering/spine-nested-returns.png)

Spine 在 parser 更新中嵌套运算符检查，局部测试通过后返回并继续变量补全；parser 整体结束后再返回迁移根任务，保留待完成的 PipelineData 迁移与 workspace 验证。外层返回处输入从 **65,815 降至 19,207 tokens（−70.8%）**。这是一个返回边界的变化，不是整次任务费用降幅。[论文案例](https://arxiv.org/html/2610.37224v1#S5)

##### 实验：效果、总成本与边界提示

实验覆盖三类工作：SWE-Milestone 的 7 个仓库任务、98 个连续 milestones；ProgramBench 从 200 题随机取 50 题，按文档和只能执行的参考程序重建行为，限 6 小时 / 1,000 步；FrontierSWE 取环境可运行的 10/17 题，每题 5 次、每次 20 小时。后者遗漏任务含 H100 / 外部 API 等依赖。配对方法使用相同模型、宿主、任务和预算上限，但实际花费可以不同。

GPT-5.6 Sol 在 SWE-Milestone 上的结果（[Tables 3、5](https://arxiv.org/html/2610.37224v1#S5)）：

| 方法 | Score | 完全完成 | 平均输入 / 请求 | 总费用 |
| --- | ---: | ---: | ---: | ---: |
| 原生 Codex | 38.1% | 14/98 | 131.2K | $681.22 |
| AgentDiet | 36.5% | 12/98 | 92.8K | $1,098.52，含压缩调用 |
| Context Folding | 37.1% | 13/98 | 87.3K | $596.25 |
| 递归子 Agent | 42.4% | 17/98 | 65.3K | $1,749.73 |
| SpineCodex | 42.6% | 19/98 | 72.3K | $460.77 |

Score 是新功能测试召回与回归防护精度的调和平均，**42.6% 不表示完成了 42.6% 的 milestones**。相对原生 Codex，Spine 增加 4.5 个百分点，费用下降 32.4%；相对递归子 Agent，Score 接近，费用下降 73.7%。后者平均输入更短，但模型请求为 32,650 次（75.5% 来自子 Agent），Spine 为 8,792 次。**缩短单次输入不等于降低总成本；状态压缩还应计入返工与管理成本。** Context Folding 基线只复现 folding，未使用 FoldGRPO 训练，不能外推为胜过完整训练版本；关于压缩或重置把轨迹拆成多分支/多子段时如何保持训练序列对齐与跨边界信用分配，见 [上下文重置与压缩下的多段子轨迹联合更新](./Reinforcement-Learning.md#上下文重置与压缩下的多段子轨迹联合更新)。

收益有条件，不能只保留省钱的结果：

| 设置 | 质量变化 | 资源变化或边界 |
| --- | --- | --- |
| Grok + SWE-Milestone | Score 35.5% → 40.4%，完成 12 → 14 | 费用 −37.9% |
| GPT + ProgramBench | 平均测试通过率 62.55% → 73.35%，完全完成 0 → 2，Almost 2 → 7 | 费用 $210.21 → $221.56（+5.4%），总 tokens 也增加；Almost 为至少通过 95% 测试，包含完全完成 |
| Grok + ProgramBench | 平均通过率 64.58% → 71.15% | 费用 −13.3% |
| GPT / Grok + FrontierSWE | Mean@5 分别在 8/10、6/10 题提升，也有退化 | 总费用分别 −6.7%、−19.2%；Mean@5 / Best@5 是五次均值 / 最高分，不是 pass@5 |
| Gemini + SpinePi，SWE-Milestone | Score 35.8% → 39.2%，完成 13 → 15 | 费用 −45.4%，支持跨宿主适用性 |
| Qwen + SpinePi，SWE-Milestone | Score 30.9% → 36.3%，完成 8 → 14 | 总 tokens 1,996.97M → 2,252.80M；作者解释为减少停滞后继续有效工作，未报告本地模型费用 |

Pi 的 ProgramBench 两个模型也都从 0 个完全完成变为 1 个，平均测试通过率分别 60.41% → 65.65%、56.28% → 58.71%。这些是有限的模型 × 宿主组合，不是全组合复现。少花 tokens 可能是高效，也可能是提前停滞，必须同时看最终结果。

**消融区分“有树”与“模型知道自己在哪”。** 在 Navidrome、ripgrep、Element 上各跑三次：Depth 1 只允许根下单层范围；No boundary maintenance 仍维护运行时树和编译，只从模型输入去掉边界标记和节点状态。以 ripgrep 为例：

| 配置 | Score | 平均输入 | 费用 |
| --- | ---: | ---: | ---: |
| 完整 Spine | 72.4% | 59.8K | $34.67 |
| Depth 1 | 66.8% | 82.8K | $40.78 |
| 不展示边界状态 | 67.2% | 118.1K | $45.88 |

三个项目方向一致：限制嵌套使中间层过程难以及时退出；去掉边界提示使平均输入增加 64%–97%、费用增加 30%–42%。**后台保存结构不够，还要把当前位置、父任务与完成状态投影给模型，才能影响何时返回。** 真实轨迹中 72.6% 请求位于深度大于 1 的范围；223/224 次 Close、77/80 次 Next 后输入缩短，中位分别减少 23,045、35,627 tokens。这不证明每次边界选择或摘要都正确。主结果缺完整不确定性区间，且没有 LoopX 对照。

##### 适用条件：看上下文需求的重叠，而不是 Todo 是否完结

**相邻工作的上下文需求相对独立时，才适合激进裁剪；一脉相承的研究不能照搬这种策略。** 这里说的独立是信息需求的低重叠，不是任务在逻辑或概率上相互独立。两个任务可以有先后依赖，但若后者主要消费前者的明确结果，就不必继续携带全部局部过程；反过来，两个名字不同的 Todo 也可能一直在使用同一个研究现场。

| 工作关系 | 下一步真正依赖什么 | 对裁剪的判断 |
| --- | --- | --- |
| 相对独立的需求 / 模块，通过明确接口衔接 | 产物、接口约定、已验证结论和少量风险 | 局部过程可激进折叠，保留结果与证据入口 |
| 一脉相承的研究，持续修改同一假设或解释同一实验 | 试过但未采纳的路线、反例、测量细节、参数关系、仍未定论的判断 | 不能按 Todo 完结激进裁剪，应保留持续相关的研究工作集，仅移除已确认无用的细节 |

Nushell 中，后续迁移依赖 parser 修改，却未必需要 parser 的全部调试日志，这更接近第一类。SWE-Milestone 的修改本身相互依赖，并不反驳这种上下文划分；ProgramBench 的整程序重建也可能存在模块边界。但论文没有按**上下文需求重叠程度**分组消融，尚不能证明收益可直接迁移到持续耦合的研究。这是工程上的适用性判断，不是论文已经验证的结论。

返回摘要能否承载后续需求，是这个判断的检查方式，不应变成“只要总结得好，什么都能裁”的假设。持续研究里尚不知道哪些观察以后会重要，恢复原历史也有代价。应检查**下一段工作是否仍在延续同一个研究现场**，结合反复返回旧路线、共享未定假设、重解释测量等信号，计入重读、重复失败、约束丢失和缓存损失。

##### 与 LoopX 的结合：Todo 完结时判断上下文去留

| 层 | 当前实现负责什么 | 与 Spine 的关系 |
| --- | --- | --- |
| Spine 工作范围 | 直接组织宿主模型 / 工具历史，在采样边界编译 | 与 agent loop 深度协同；局部返回不等于项目验收 |
| LoopX Progressive / Delta | 渐进交付项目上下文；兼容基线下差量传输并验证重建，不满足条件回退 full | 主要作用于 LoopX 生成的工作上下文，不能据此认定已管理宿主全部 transcript |
| LoopX compaction working memory | 实验性、默认关闭；从 Todo 标题 / note 与来源指针确定性生成短记忆 | 恢复时补充，不替换整段原始输入，也不调用模型做语义总结 |
| LoopX History Working-Set RFC | 设计原文 / 摘要 / 延后读取与来源恢复 | 设计已接受，交付成熟度仍是 Proposal，不能算已实现全历史编译 |
| Stride / Yardstick | 推进方向与步幅 / 测量可信度和验证缺口 | 决定投入什么、相信什么；Spine 管执行时带什么历史，树本身不会算出最优实验 |

实现来源：[Progressive](https://github.com/loopx-project/loopx/blob/68fe1788518e7edbf912638dcc421e17b0c9bc31/loopx/control_plane/quota/progressive_context.ts)、[Delta](https://github.com/loopx-project/loopx/blob/68fe1788518e7edbf912638dcc421e17b0c9bc31/loopx/control_plane/quota/context_delivery.ts)、[compaction working memory](https://github.com/loopx-project/loopx/blob/68fe1788518e7edbf912638dcc421e17b0c9bc31/docs/reference/required-work-context.md)、[历史工作集 RFC](https://github.com/loopx-project/loopx/blob/68fe1788518e7edbf912638dcc421e17b0c9bc31/docs/architecture/rfcs/history-working-set-context-policy-v0.md)。差量内容可精确重建不等于模型已记住；交付字节节省也不能直接与论文总费用降幅比较。

**建议把“每个 Todo 完结后触发一次上下文去留判断”作为候选策略，而不是硬编码完结即清空。** 这还不是已实现或验证有效的能力；一个 Todo 可包含多次执行尝试，每次尝试内可有多个 Spine 范围，不必为每次读文件建立持久 Todo。

| 判断 | 适合情况 | 继续携带什么 |
| --- | --- | --- |
| 保留原上下文 | 一脉相承的研究；下一步仍高度依赖当前调试现场、未定假设或实验细节 | 连续研究工作集，必要时只裁剪已确认无关的输出 |
| 折叠已结束范围 | 可以清楚返回结果，父任务还要继续 | 稳定父前缀、返回记忆、未完成约束和来源 |
| 重建下一执行上下文 | 路线 / 角色明显切换，旧历史污染大，接续状态已落盘 | 目标、版本化产物、证据、预算、待返回实验及恢复入口；原始历史保留 |

判断应优先看相邻工作的上下文需求重叠，再结合下一动作、预计重读代价和缓存，而非固定每 N 轮触发。无需另起长管理对话，可复用 Todo 结算时已有的状态和下一步判断。失败调查也能关闭并返回反证，但不能把“局部调查结束”改写成“目标完成”。整体链路是：**持久状态与预算 → Stride / Yardstick 决策 → 有边界执行及上下文编译 → 版本化结果与证据 → 下一次决策**。

短期先验证现有 LoopX + 原生 Codex 与相同策略 + SpineCodex，核对宿主接入、恢复与证据写回兼容性，不急于维护整个 Codex fork。Todo 边界策略可比较保持、总是刷新、按依赖判断三组；必要时在同一检查点做配对续跑，但仍需完整运行检验长期收益。预算允许再做 Codex / SpineCodex × 有无 LoopX 四组，分清各自与组合贡献。

验收看等预算下的最终真实成绩、成绩曲线、完整费用 / 调用数 / 缓存、重读与返工、丢失约束、错误完成与恢复成功率。等 token、等费用、等时间回答不同问题；省出的预算只有转化为更有价值的后续工作才有意义。目标与预算建模见 [有限预算下的研究规划](./Reinforcement-Learning.md#有限预算下的研究规划)及 [LoopX 预算研究规划](https://github.com/loopx-project/loopx/blob/68fe1788518e7edbf912638dcc421e17b0c9bc31/docs/research/budgeted-research-planning.zh-CN.md)。

#### Claude Code 降智复盘：Agent 工程层退化监控

> 来源：[Anthropic April 23 postmortem](https://www.anthropic.com/engineering/april-23-postmortem)、[Claude adaptive thinking docs](https://platform.claude.com/docs/en/build-with-claude/adaptive-thinking)、[Claude Code issue #42796](https://github.com/anthropics/claude-code/issues/42796)、[Z.ai Scaling Pain](https://z.ai/blog/scaling-pain)、[SGLang PR #22811](https://github.com/sgl-project/sglang/pull/22811)、[Margin Lab Claude Code tracker](https://marginlab.ai/trackers/claude-code/)
> 整理时间：2026-05-06

Claude Code 这次“变笨”最有价值的地方，不是证明某个模型权重下降，而是证明 Coding Agent 的质量是一个工程系统结果：effort 默认值、adaptive thinking、context cleanup、system prompt、prompt cache、public build、serving cache correctness 任一层出错，用户看到的都可能只是“模型降智”。

Anthropic 复盘里三个问题都很典型：

- **默认 effort 是产品策略，不是纯模型参数**：Claude Code 曾把默认 reasoning effort 从 `high` 改成 `medium` 以降低长尾延迟，后续因用户更偏好默认智能而回滚。这里的核心是：Fast / Smart / Cheap 的取舍取决于产品商业阶段和用户分层；对重度工程用户，沉默降 effort 比直接提供“快省模式 / 高正确性模式”更伤信任。
- **context cleanup 是状态机，不是无害压缩**：idle session 的 thinking 清理本应只触发一次，但 bug 让后续每轮都继续清理，表现为健忘、重复、cache miss 和成本上升。长程 agent 的 context lifecycle 应该像分布式系统状态机一样有事件日志、触发条件、一次性标记和回放验证。
- **system prompt 也是质量变更面**：减少 verbosity 的 prompt 约束在 broader ablation 中带来 coding quality drop。这说明 prompt policy 需要 version、diff、灰度、ablation 和回滚，而不是当作“文案小改”。

Adaptive thinking 的难点在于：让模型自己判断“这个任务是否需要深度思考”，本身就是一个需要思考才能做对的判断。一个看起来普通的 bug fix，可能隐含跨文件状态机、异步时序、缓存一致性或历史约定；如果模型先误判简单，再跳过 thinking，后续 tool call 会从一开始偏航。因此 adaptive thinking 更适合做显式可观测策略，而不是对复杂工程任务隐藏生效的默认值。

用户侧日志分析也给了一个很好的监控范式：Claude Code issue #42796 把本地 session JSONL 中的 thinking blocks、tool calls、read/edit 行为、stop hook、user interrupt 等转成趋势指标。它的意义是：agent 降智不必等官方 benchmark 才发现，power user 的本地 trace 可以成为早期 canary。

Serving infra 层也有相同模式。Z.ai 的 Scaling Pain 把 GLM-5 在高并发、长上下文 Coding Agent 场景下的乱码、复读、生僻字定位到 KV cache correctness：PD 分离下的 KV cache 回收/复用竞态，以及 HiCache read-before-ready；对应修复之一提交到了 SGLang PR #22811。关键启发是：cache correctness 是质量问题，不只是性能问题。

对 Agent Harness / agent runtime 的直接启发：

- Benchmark 指标要有，但只是结果层；更早的中间指标包括 `thinking_blocks_count`、`thinking_depth_proxy`、`read_to_edit_ratio`、`edits_without_recent_read_rate`、`context_cleanup_event`、`cache_miss_reason`、`system_prompt_hash`、`public_build_id`。
- failure bucket 应显式区分 `effort_policy_regression`、`adaptive_thinking_underallocation`、`context_cleanup_regression`、`prompt_constraint_regression`、`prompt_cache_reuse_regression`、`serving_cache_race`、`serving_cache_read_before_ready`。
- 公开 tracker（如 Margin Lab 每日跑 Claude Code on SWE-Bench-Pro）适合监控端到端结果；私有 canary 更应该固定 commit / prompt / tool version，观察行为指标和 outcome delta，捕捉“分数还没显著跌，但行为已经变坏”的阶段。

#### ModelTrace Guard：把「后端模型被静默替换」做成任务内可探测信号

> 来源：[ModelTrace](https://xqy2006.github.io/ModelTrace/) 与 [xqy2006/ModelTrace](https://github.com/xqy2006/ModelTrace) 的 Codex 插件 [`modeltrace-guard`](https://github.com/xqy2006/ModelTrace/blob/6cd4a8ff0f3f4e49d6d6969dd2fbadfa1569fde2/codex-plugin/modeltrace-guard/README.md)（MIT；初版整理基于 commit `3f0dd2f4`，2026-10-25 复核至 [`6cd4a8ff`](https://github.com/xqy2006/ModelTrace/tree/6cd4a8ff0f3f4e49d6d6969dd2fbadfa1569fde2)）。指纹算法与参考库细节见 [Security-Privacy-Cryptography.md - 主动模型归因](./Security-Privacy-Cryptography.md#主动模型归因用生成数字偏差反推后端身份modeltrace)。

上一节的 failure bucket 全部假设「后端还是同一个模型，只是工程层退化了」。这里补一个正交的维度：**后端身份本身变了**（路由切换、fallback、渠道替换、量化版本替换）。用户侧能看到的现象同样是「变笨」，但原因不在 prompt / context / cache，而在「你以为在调 A，实际返回的是 B」——这一层如果不可观测，前面所有中间指标都会被错误归因。

插件把「主动归因」从一次性检测变成任务内巡检：

- **触发**：按工作工具调用次数计数（默认 16–32 次，可调；无每轮或任务累计上限），空闲不发起新采样；同一任务最多一个在途探针。
- **快照 fork 而不是另发请求**：先用 Codex 原生 `thread/fork` 建一个不跑模型的持久化临时基准，固定轮次边界；首次探针与 N 次复测分别对该基准做 `ephemeral: true` 的 fork，且固定同一个 `lastTurnId` 与原工作目录，只允许显式的一轮输出。复测之间不互相继承探针数字，也不包含告警后主任务新增的内容。[`FORK_ROLE_MARKER`](https://github.com/xqy2006/ModelTrace/blob/6cd4a8ff0f3f4e49d6d6969dd2fbadfa1569fde2/codex-plugin/modeltrace-guard/scripts/prompts.mjs) 还明确告诉子 fork：它是一次性采样角色，不接管原任务的 `/goal`、不继续原工作、不运行插件管理命令。角色投影避免继承上下文后把探针误判为与原任务冲突。
- **采样输出是严格合同**：[`probe-output.mjs`](https://github.com/xqy2006/ModelTrace/blob/6cd4a8ff0f3f4e49d6d6969dd2fbadfa1569fde2/codex-plugin/modeltrace-guard/scripts/probe-output.mjs) 只接受裸 JSON 整数数组，或由单个无语言 / `json` code fence 包裹的数组；不从解释文本里抽数字，不拼接多段数组，也不修复样本。回复至多 5000 字符，元素必须在 `[1, 355]`，数量必须落在 `max(80, ceil(0.55n))` 到 `ceil(1.25n)`。这条边界把「模型自然计数错误」和「解析器替模型补答案」分开。
- **hook 结构**：同步 `PreToolUse` 做工具拦截，异步 `SessionStart / UserPromptSubmit / PostToolUse` 跑后台执行器（fork → 生成 → 评分 → 清理）。**正常结果静默保存，不向主会话注入状态、不阻塞工具调用与最终回答**；只有异常才把提醒交给智能体。
- **升级语义（最值得抄的部分）**：首次不一致 → 智能体必须先告知「预期 X，指纹第一候选 Y」再暂停工作；随后连续 N 次（默认 3）复测期间原任务保持暂停；**全部 N 次都不一致**才锁定任务，`PreToolUse` 拒绝后续受支持的工作工具，只放行状态查询、告知确认、停止与用户显式授权恢复；任一次相符则该组不触发停止，但异常记录保留。缺失 / 无效 / 超时 / 中断不计为不一致。恢复必须用户明确要求（`resume --halt`），停止监测、确认提醒或换模型都不会自动解锁。
- **失败是 coverage gap，不是 mismatch**：连接、快照、fork 准备、推理、清理与提交分别记为 `connect / snapshot / fork_preparation / inference / cleanup / submission`。`forkHealth.diagnostic` 只保存阶段、错误码、字符数和数组长度等结构化元数据，不保存失败回复正文、数字或任务上下文。无效输出与运行失败会中断当前确认组并重新调度，不进入不一致 streak；否则监测基础设施故障会被误报成模型替换。
- **清理纪律**：每组结束后由独立进程按任务与轮次核对，用 `thread/delete` 删除临时基准，且检查包括已归档在内的所有持久化后代；若基准已被使用或产生其他持久化后代，则保留并报告清理阻塞，避免连带删除用户内容。清理状态落盘（`active / pending / deleted / blocked`），任务重启时扫描遗留记录。
- **成本与缓存**：探针由 Codex 自身生成、消耗对应推理额度，不需要另填 API Key；沿用原任务缓存会话时标记 `fork.cacheScope: source_session`，API Key / 自定义地址 / 代理场景则记为 `native_fork`，缓存过期或上下文压缩后首次请求可能重建缓存。Codex 0.157+ 把 cache relay 的 `session-id` 改成每连接 UUID；新版 [`cache-transport.mjs`](https://github.com/xqy2006/ModelTrace/blob/6cd4a8ff0f3f4e49d6d6969dd2fbadfa1569fde2/codex-plugin/modeltrace-guard/scripts/cache-transport.mjs) 仍以 disposable thread id 授权，再把上游 `session-id` 改写为源任务 cache session。**运行时协议版本本身也是监测基础设施的失败面**，因此诊断应保留 Codex build、插件版本和 cache mode。

边界写得很克制，值得当作 harness 巡检的 claim boundary 模板：

- 检测反映的是 **fork 请求的输出特征**，不是主任务此前请求的后端身份认证；长上下文、语言、输出通道都可能改变数字分布，共享上下文的复测结果之间也可能相关。
- **同上下文与多语言条件下的误报率未经独立校准**，插件只提供离线评估入口（`evaluate-calibration.mjs`，要求 holdout 标记、真实模型、候选、语言、快照与 bank hash），并且明确「不假定三次误报概率等于单次概率的三次方」——这一点比很多号称有 confidence 的检测器都诚实。
- 覆盖范围有限：只拦截经该 hook 的受支持工作工具，不取消已在运行的命令；临时基准可能短暂出现在任务列表；依赖支持原生 fork / 临时任务 / 异步 hooks 的 Codex App Server。
- 指纹库随插件打包（来源与校验和在 `assets/provenance.json`），运行时不自动下载或更新，因此库的时效性与覆盖范围就是检测能力的上限。

对 Agent Harness / LoopX 的启发：

- 把 **模型身份** 加进 failure bucket 与可观测字段（如 `backend_model_attribution`、`expected_vs_observed_label`、`probe_snapshot_ref`、`mismatch_streak`），否则 effort / context / cache 类的中间指标会被身份漂移污染。
- 巡检必须走 **快照旁路**：在主上下文之外 fork 出临时执行体做重活，正常路径完全静默，异常才升级——这是「可观测性不能反过来拖慢主循环」的具体尺度。
- 告警升级要有分级与恢复门槛：`告知并暂停 → 连续复测 → 全部不一致才锁定 → 用户显式授权才恢复`，而不是检测到一次异常就中止长任务。
- 误报率要独立标定：把 holdout 验证集、bank hash、样本快照 ID 作为评估契约的一部分，禁止用「单次误报率连乘」推算停工率。

### 数据面、持久状态与个人数据接入

#### Agent Bucket：万亿级 Agent 原生存储桶

> [Agent Bucket：万亿级 Agent 原生存储桶](https://mp.weixin.qq.com/s/A6sUm-s44MwM7ZvIzqs_Eg)

**背景**：AI Agent 快速发展，但传统对象存储（S3/TOS）在多租户场景下面临挑战。

**传统方案问题**：
1. **每用户一桶**：桶数量限制（S3 全 region 仅 10000 配额），扩展性差；且 Bucket Name 需全球唯一
2. **单桶多前缀**：
   - 性能隔离差：用户数据混杂，一个用户的高频访问影响其他用户（邻居效应）
   - 权限管控复杂：IAM Policy 难以维护，易出现配置失误
   - 成本不清晰：难以精确计量每个用户的存储和流量费用

**核心痛点**：多租隔离、权限管控、成本清晰

**本质问题**：S3 是"扁平化"的 KV 存储，缺乏原生的高级目录管理、细粒度元数据控制和租户感知。Agent 需额外消耗 token 管理文件和权限，S3 定义的"Simple Storage Service"对 Agent 来说不够简单。

#### Archil：agent 的实时数据文件系统 + 版本化 disk + serverless sandbox

> 来源：[Archil 官网](https://archil.com/)（2026-08-27 读取）；定位为 agent 数据基础设施：AI infrastructure for software factories / agent platforms。本文基于公开产品页与 SDK 示例，未读完整文档/源码。

**一句话**：Sandbox 解决“agent 在哪里跑”，Archil 解决“agent 的数据从哪来、怎么保持、怎么共享”——把 S3 / GCS / NFS 等系统记录以只读/读写权限原生挂载到 `/mnt/archil`，让 agent 用 fs / bash / python / node 直接在真实数据上工作，并用版本化 disk 支持 checkpoint / fork / rollback。

**核心原语**：

- **Compose agent context**：skills、customer data、run logs 以分层权限合成一个 live mount（0 copies），agent 无需 ETL 或二次拷贝。
- **Use data where it lives**：把 S3 bucket / GCS / NFS 挂成原生文件系统，in-place read，不搬数据。
- **Run AI code on your data**：Bash / Python / Node serverless 工具，只按 active compute 计费（idle 0），sandbox 释放但 filesystem 保留。
- **Share what agents make**：产物经强一致 S3 API 发布，用户和 agent 协作同一批文件。
- **Version agent data**：disk 支持 checkpoint、fork、rollback，便于并行尝试与错误回退。

**设计判断**：

- 这本质是“agent 的 context 数据面”：把 RAG / 向量库之外的“原始数据 + 工作产物 + 运行日志”做成可挂载、可权限分层、可版本化的文件系统，正好补上 sandbox 只解决执行、不解决状态的缺口。
- 与 LoopX / OpenViking 的边界：OpenViking 管 agent 的 memory / context 抽象；Archil 管 agent 能直接操作的真实数据文件系统和产物生命周期。两者可以组合：memory 引用 `/mnt/archil` 里的文件路径，harness 负责 gate 与审计。
- 值得借鉴的概念：`disk`（版本化工作区）、`checkpoint / fork / rollback`、`/mnt/archil` 权限分层 mount、active-time billing、强一致 S3 artifact API。

**边界**：产品页宣称为主，未独立验证；“millions of stateful agents” 是营销口径。

#### GreenBubbles：让 agent 读本机微信历史（本地只读 + 确定性工具边界）

> 来源：[bojieli/greenbubbles](https://github.com/bojieli/greenbubbles)（MIT，Rust 内核 + Swift CLI/App，78★；本文按 `main` @ [`69f19c7`](https://github.com/bojieli/greenbubbles/tree/69f19c7089d7ef011e9ba43d44c6fb4e6e5be98b)，2026-10-01 读取，v0.10.0）。主要依据仓库文档：[README](https://github.com/bojieli/greenbubbles/blob/69f19c7089d7ef011e9ba43d44c6fb4e6e5be98b/README.md)、[ARCHITECTURE](https://github.com/bojieli/greenbubbles/blob/69f19c7089d7ef011e9ba43d44c6fb4e6e5be98b/docs/ARCHITECTURE.md)、[THREAT_MODEL](https://github.com/bojieli/greenbubbles/blob/69f19c7089d7ef011e9ba43d44c6fb4e6e5be98b/docs/THREAT_MODEL.md)、[AI_TOOL_BOUNDARY](https://github.com/bojieli/greenbubbles/blob/69f19c7089d7ef011e9ba43d44c6fb4e6e5be98b/docs/AI_TOOL_BOUNDARY.md)、[MEASUREMENTS](https://github.com/bojieli/greenbubbles/blob/69f19c7089d7ef011e9ba43d44c6fb4e6e5be98b/docs/MEASUREMENTS.md)、[KNOWN_LIMITATIONS](https://github.com/bojieli/greenbubbles/blob/69f19c7089d7ef011e9ba43d44c6fb4e6e5be98b/docs/KNOWN_LIMITATIONS.md) 与 [personal-memory skill](https://github.com/bojieli/greenbubbles/blob/69f19c7089d7ef011e9ba43d44c6fb4e6e5be98b/skills/greenbubbles-personal-memory/SKILL.md)。**未安装试用、未审计源码**，下面按文档口径记录。

**一句话**：把本机微信的 SQLCipher 数据库以**只读、有界、类型化**的方式暴露给自己已有的 coding agent（Codex / Claude Code / OpenCode / Kimi Code / Gemini CLI / Grok Build），让 agent 用已有订阅把聊天整理成带引用的私人 wiki；可选加密备份。默认在线读取路径以避免创建完整明文副本为目标；显式 canonical corpus 与备份路径的存储边界另行讨论。

**核心取舍：不做导出，读原始库**

- 默认路径直接以只读方式打开微信原始加密库（`SQLITE_OPEN_READ_ONLY` + `sqlite3_key()` + `PRAGMA query_only=ON`），解码所需行后返回有界结果，不生成第二份聊天库、不需要刷新导出。
- 决定架构的测量（作者自己的账号，2026-08-29）：源库 26 组 / 2.98 GB、1,855,548 条消息、6,292 张消息表；全量还原成 canonical JSONL 是 ~13.50 GB（其中 `messages.ndjson` 单独 12.71 GB）、staging SQLite 峰值 ~7.42 GB、一次媒体派生 ~30 GB。所以默认路径改成 `live read → keyset 分页 → 小 JSON 响应`，canonical 导出降级为显式的取证/互操作路径。
- 「JSON 是响应格式，不是存储格式」；无任意 SQL、无 `--all`、无持有跨调用事务。
- 硬上限：会话/消息每页 100（硬 500）、搜索 50（硬 200）、单个文本字段 16 KiB、序列化响应 8 MiB；调用方不能抬高硬上限。

**响应信封与一致性（可直接借鉴的契约）**

- 每个响应都返回信封：`schema / formatVersion / operation / ok / source / consistency / page / warnings / items`；错误复用同一 schema 与稳定错误码，内容、路径、SQL、密钥永不出现在错误里。
- `consistency` 明确报告 `databaseCount` 与 `crossDatabaseAtomic`——跨库查询**不是**一个全局瞬时快照，需要稳定输入就读 snapshot generation。
- 游标是 keyset + 复合排序键（`sort_seq, create_time, server_id, shard_id, rowid`），包含 shard/rowid 是为了避免 server_id 为 0 或重复时漏消息；**游标不是授权**，每次仍独立校验策略。
- WAL 细节：只读连接仍会参与 WAL 可见性，长事务会 pin 旧 frame、拖住 checkpoint，因此不做跨调用事务、取一页立即结束、设 busy timeout 与 deadline，且绝不单独复制带未 checkpoint WAL 的 `.db`。

**取密钥这一步是硬约束，文档没有美化**

- 需要 `sudo` 与对自己的微信客户端做 ad-hoc 重签名，从一个运行中的进程里抓 account secret（LLDB helper），落到 `~/.greenbubbles-acquire/passphrase.txt`（仅本人可读）；每个库用自身 salt 派生密钥，捕获的是 account secret 而非每表一把钥匙。
- 重签名会替换微信原签名、直到重装或应用更新——威胁模型把这条写成「你对自己机器软件状态的改动」，不假装客户端仍然纯净。

**面向 AI 的边界是确定性授权层，不是 prompt**

- 四层边界，保证强度递减：① source→adapter（read-only/query_only/owner 检查/读代码里没有写路径）；② adapter→caller（类型化操作 + allowlist 过滤 + 硬上限，无 SQL/`--all`）；③ caller→model（policy 绑定 account，逐会话授予 operations / fields / 时间窗 / destination，local 默认、remote 必须显式开启，每次 allow 与 deny 都进 journal）；④ model→其它（**明确不保证**）。
- 按文档，connector 不把消息文本直接解析为工具请求或 policy，以缩小注入的执行面；这不保证外部调用 agent 的其它能力不受注入影响。connector 里没有 send / approval / network 能力；草稿是不可变 `0600` 记录；`greenbubbles send` 只能从本地 shell 进入，且需要人用 `send approve --confirm` 产生审批证据，真正驱动客户端的进程不持有 key、replica 与 policy。公开版本还把所有发送锁到 dry-run。
- 审计 journal：每次完成的请求与每次确定性拒绝都追加 `0600` JSONL，记录 opaque account/会话、requester、operation、local/remote、outcome 与计数，**不记正文**；format-2 事件把自身与前一事件摘要做 hash chain。文档自己声明这是 tamper-evident 而非签名/attestation：中间的编辑/重排/插入/删除能被检出，干净地截断尾部检不出，有本机 root 的人可以整条重算。

**个人记忆流水线（对 memory 主线最相关的一段）**

- 交付形态是 **skill**：`skills/greenbubbles-personal-memory/SKILL.md` + `references/{workflow,priorities,format-markdown,format-python,cli}.md` + `selection-policy.json`；在你已有的 agent 会话里跑，不需要额外 model API key，`scripts/install-skills.py --agent codex` 可装进 agent 的 skills 目录。
- 产物是 Git 跟踪的私人目录：`index.md` + `domains/*.md`（每个生活领域一篇，短摘要 + 逐条带来源）+ `manifest.md`（覆盖时间范围与真正读过的会话）；后续增量修订同一个项目，不开第二套笔记。
- 选择策略默认按「**自己发出的消息数**」排序——≥10 条自我消息才进入、单聊先于群聊、按 selfCount 降序与 recency tie-break；文档强调这是选择指标，不等于「未被选中的聊天没有价值」。读取顺序按**时间**而不是按会话，时间片是批量单位（同一件事常同时出现在单聊与群里，按时间排序才能拼成一个 episode）。
- 全量语料面：`memory prepare` 在本地做百万行遍历并产出不可变 canonical corpus（可 `--extend`）；`memory next / page / acknowledge / commit` 返回 ≤49,152 字节的紧凑 actor/时间/类型/文本字段与短 evidence key；`memory commit` 没有模型调用，只校验不可变 unit/page hash、顺序完整、上一版 wiki 快照与引用证据，再原子推进 crash-safe cursor。
- 明确写出的能力边界：agent 读到全部消息 **≠** 笔记正确概括了全部；长消息被截断并标 `tr=true`、附件只有简短描述；没有 merge 或冲突消解；同一项目同一时间只允许一个 writer（`tick` 把 `--parallel` 限为 1），因为并行 agent 会互相覆盖编辑。

**可迁移到 harness / personal context 的判断**

- 把**数据最小化写成默认读取路径的架构目标**（不创建完整明文副本），而不是事后合规声明；定位上与导出工具是不同物种，文档还主动写了「什么时候你该用导出器」。
- 边界放在确定性授权层：模型看到的内容 = policy ∩ 请求 ∩ 硬上限，且每个决定都有可验证的 journal；这与 [Loop Engineering Toolkit](#loop-engineering-toolkit把-loop-工程纪律做成-audit--scaffold--guardrail) 那类「把纪律做成可审计产物」的思路同向。
- **覆盖率必须显式输出**：被跳过的 shard、无法解码的类型、未解析的关系都要报 gap 且顶层 verdict 保持 false（`crossDatabaseAtomic: false`、`contactDisplayNameUnresolved`、`rowCoverageComplete` vs `sourceCoverageComplete`），禁止静默省略。
- 度量纪律值得当模板：所有数字集中在 MEASUREMENTS 页并标注机器、日期、样本数与「不能证明什么」；连项目自己的目标（新消息 60 秒内 p95 可搜索）都没达成，并写明「没有任何证据组合能拼出这个结论」。

**边界与未验证**

- research alpha；macOS 14+ Apple silicon 专用，无 Windows/Linux/Android/iOS 计划；只支持微信 4.1+，微信改私有格式就会读不到并显式报 gap。
- 搜索 fallback 只在最近 500 条消息窗口内扫描（单会话优化后 p95 ~246 ms、16 会话 ~352 ms），不是全量检索；项目据此**拒绝了**建持久加密文本缓存（实测 ~352 ms 不值得多留一份消息副本）。
- 备份只含数据库（含库内语音），**不含**图片/视频/文档；旧备份不自动删除，需你自己彻底删除。
- 加密栈（BIP-39、HKDF-SHA-256、Argon2id、XChaCha20-Poly1305）未经外部评审；审计链无签名；所有时延都是合成 benchmark 或单台 M2 Max 的样本，没有在真实活跃账号上测过。

### 延伸材料与托管编排接口

#### [一口气学会如何思考AI Agent系统设计](https://www.bilibili.com/video/BV1WoeozgEyn/)

![image-20250905205432873](./AI-Agent-Product&PE/image-20250905205432873.png)

![image-20250909162445811](./AI-Agent-Product&PE/image-20250909162445811.png)

#### OpenAI Responses API：Multi-agent 把多 agent 编排下沉为托管原语

> 来源：[OpenAI Docs - Multi-agent](https://developers.openai.com/api/docs/guides/responses-multi-agent)（beta，GPT-5.6 系列模型；页面 URL 加 `.md` 即为 Markdown 原文）。整理时间：2026-09-16。

**定位**：Responses API 把「多 agent 编排」从应用侧下沉为服务端原语。请求里打开 `multi_agent.enabled`（beta 标记：HTTP / WebSocket 头 `OpenAI-Beta: responses_multi_agent=v1`，SDK 传 `betas=["responses_multi_agent=v1"]`）后，root agent 可以自己 spawn 一棵子树、协调并把结果综合成最终答复——orchestration 不再由应用实现，应用只负责执行 developer-defined 的函数调用和呈现结果。

**拓扑与并发**：root 固定命名 `/root`，子 agent 用层级路径（`/root/researcher`、`/root/reviewer/tester`）；`max_concurrent_subagents`（默认 3）限制**整棵树同时活跃的 subagent turn 数**，含孙代及更深后代、不含 root；并发槽 = 该值 + 1。官方口径：API 对这个设置不设固定上限，树深与单次 run 的 agent 总数也没有硬限制，默认 3 是「多数负载的推荐值」。

**六个托管协作动作**（流里表现为 `multi_agent_call` item；应用**不要**执行它们、也不要为它们提交 output——Responses API 自己执行并回对应的 `multi_agent_call_output`）：

| 动作 | 语义 |
|---|---|
| `spawn_agent` | 创建子 agent 并派初始任务 |
| `send_message` | 给已有 agent 排队消息，不启动新 turn |
| `followup_task` | 给非 root agent 派新工作并启动 / 恢复其 turn |
| `wait_agent` | 等待调用方 mailbox 的更新 |
| `interrupt_agent` | 打断某个 agent 进行中的 turn，但不删除其 context |
| `list_agents` | 返回当前 agent 树、状态与每个 agent 的 `last_task_message` |

**上下文、工具与接续方式**：

- 全树共享请求里的 model 与 tools；任何 agent 都能发 `function_call`，应用执行后回 `function_call_output`，处理方式与非 multi-agent 一致。
- 每个 subagent 拿 bounded task + 独立 context，减少无关工作之间的上下文干扰；multi-agent 打开时服务端自动 compaction 会**分别**作用于 root 与每个 subagent。
- HTTP：一次 response 在「所有活跃 agent 已完成、或暂停等函数结果」时结束；应用执行完所有 pending 调用后，用新的 `response.create` 续跑（beta output items 可原样回放为下一次的 input）。
- WebSocket：用 `response.inject` 把函数结果注入**进行中**的 response，等待的 agent 立即恢复、其他 agent 继续跑；ack 为 `response.inject.created` / `response.inject.failed`（`response_already_completed` 表示 response 已结束，要把失败事件带回的 input 放进新的 `response.create` 续跑）。工具密集 / 长流程官方推荐 WebSocket；Python 走 `client.beta.responses.connect`、TS 走 `ResponsesWS`，两者都只能用连接头带 beta 标记。

![HTTP：函数结果由应用在下一轮 response.create 提交，暂停的 agent 才恢复](./AI-Agent-Engineering/multi-agent-http-function-call.png)

![WebSocket：函数结果经 response.inject 注入进行中的 response，等待中的 agent 立即恢复](./AI-Agent-Engineering/multi-agent-websocket-function-call.png)

**新增输出 item 与取最终答案**：`multi_agent_call` / `multi_agent_call_output`（`call_id` 关联）、`agent_message`（agent 间加密消息，`author` / `recipient` 标方向，内容是 `encrypted_content`）；agent 级 SSE 事件带顶层 `agent` 字段，而 `response.created` / `response.completed` 描述整体生命周期、不带 agent。取最终答复：筛 `item.type == "message"`、`item.agent.agent_name == "/root"`、`item.phase == "final_answer"`。

**策略入口在 developer message**：系统会自动给 root 与 subagent 注入 developer message（含 mailbox 消息格式 `Message Type: MESSAGE | FINAL_ANSWER`、`fork_turns`、并发槽说明），不可编辑或删除；应用只能用**追加**的 developer message 调 spawn 策略——官方给的两端例子就是「除非用户明确要求，否则不要 spawn 子 agent」与「主动委托：只要并行能实质提升速度或质量就用 subagent」。

**什么时候开**：

| 适合 multi-agent | 更适合单 agent |
|---|---|
| 工作可拆成独立、bounded 的任务 | 每步直接依赖上一步 |
| 独立 context 能提升专注度 | 任务小到一次短跑能完成 |
| 并行探索能压缩 wall-clock | 多 agent 会争抢同一可变资源 |
| 对比独立结论能提高覆盖率 | 需要固定、确定的执行图 |

成本与反例：subagent 会增加 token 消耗；「单条有序推理链」「频繁写共享可变状态」「已被一个慢外部操作主导」的任务收益差。

**beta 限制**：`/responses/compact` 不可用，且 multi-agent 打开时自动 compaction 隐式开启（可用 `context_management.compact_threshold` 覆盖阈值）；`reasoning.summary`、`max_tool_calls` 不可用；item schema 在 beta 期可能变化。

**工程判断**：

- 这套原语把多 agent 协作收敛成四个面：**拓扑**（树 + 并发上限）、**消息**（message / followup / mailbox）、**生命周期**（wait / interrupt）、**可见性**（agent 树与 `final_answer` phase）。应用侧只剩函数执行与呈现，等于把 agent 协作从「prompt 约定」升级为「协议契约」。
- 与本地 harness 同源：官方公开的 root / subagent 注入提示词、`fork_turns`、mailbox 消息格式与并发槽口径，和 Codex 桌面端多 agent 协作模式的工具集（`spawn_agent` / `send_message` / `followup_task` / `wait_agent` / `interrupt_agent` / `list_agents`）逐条对应，可以视为同一套 hosted 语义的本地实现。
- 版本边界补充（2026-09）：上面的对应仅适合概念比较，不能据此推导 hosted、开源 Rust core 与桌面宿主的配置、权限、fork 限制或恢复保证完全一致。当前源码的生效链和差异见 [Codex Sub-agent：控制域、消息与恢复](#codex-sub-agent控制域消息与恢复)。
- 编排权归属变成选型问题：Dynamic Workflow 把 loop 交给可重放脚本（应用持有编排），Responses multi-agent 把编排交给模型 + 服务端 runtime，RAH / Claude Code Agent Teams 把递归与协作放在 harness 层。概念对照见 [SubAgent / Agent-as-Tool / MultiAgent](./AI-Applied-Algorithms.md#subagent--agent-as-tool--multiagent从多开模型到上下文与证据控制)，递归 harness 的隔离与聚合口径见 [Recursive Agent Harnesses](./AI-Applied-Algorithms.md#recursive-agent-harnesses递归带工具的完整-harness)。

> 相关官方指南：[Function calling](https://developers.openai.com/api/docs/guides/function-calling)、[WebSocket mode](https://developers.openai.com/api/docs/guides/websocket-mode)。
