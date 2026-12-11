# 形式化验证与 Lean 工程化

形式化验证的目标，是把系统正确性诉求转化为**可由机器持续检查的工程约束**。本篇按「入门心智与边界 → 工程化双案例（代码级 h5i / 协议级 Pando）→ Agent 反作弊门禁与引入判据 → Lean 4 语言与证明基础 → 集合论案例（ConNF）与后程排查」组织，既可作为形式化入门手册，也用于工程落地选型。

相关交叉笔记：
- 数学形式化众包与 verifier-as-judge：[AI-Applied-Algorithms.md - Prove2Me](./AI-Applied-Algorithms.md#prove2me把数学形式化做成-open-leaves-众包验证器当裁判)
- Agent 系统的 TLA+ 状态机与风险加权验证取舍：[AI-Agent-Engineering.md](./AI-Agent-Engineering.md) · [AI-Agent-Product&PE.md](./AI-Agent-Product&PE.md)
- Rust 动态 UB 检测边界（Miri）：[Rust.md](./Rust.md)
- 分布式幂等键、Fencing 与不确定提交：[Distributed-Systems.md](./Distributed-Systems.md)

---

## 一、形式化验证入门：概念、工具谱系与三道可信边界

### 1.1 规格（Spec）、模型（Model）与判定（Proof / Check）

形式化验证由三个基本要素构成：

1. **规格（Spec）**：期望系统满足的性质，必须写成无歧义的数学/逻辑陈述（不能出现「通常」「大概率」等模糊词）。例如：「同一幂等键最多生效一次」「同一分支的两次并发推送不能都基于同一旧版本成功」「账户余额不得为负」。
2. **模型（Model）**：被检验的对象。它既可以是从业务源码自动提取出的纯函数逻辑（代码级，如 h5i），也可以是抽象出并发交错与故障的有限状态机（协议级，如 Pando）。
3. **判定（Proof / Check）**：机器检查器给出的二值结论——要么证明成立，要么给出一条**可复现的最短反例路径**（精确指明在哪个状态、经过哪几步交错破坏了性质）。

| 维度 | 传统测试（Unit / Integration Test） | 形式化验证（Formal Verification） |
| --- | --- | --- |
| 覆盖范围 | 人工/随机选定的若干用例 | 模型所允许的**全部**合法行为（或有界常量下的全部可达状态） |
| 失败时 | 得到一个失败用例，不知道还有多少盲区 | 给出一条可复现的最小反例路径或未闭合的证明目标状态 |
| 通过时 | 「这些用例没发现 bug」 | 「在该模型与该规模/假设下，所写性质必然成立」 |
| 判定权 | 人读结果、人决定是否豁免或放行 | 检查器机械判定，不可协商 |

判定权从「人审」转移到「机器检查器」，是它与 AI Coding Agent 天然咬合的根因：Agent 可以低成本反复生成候选证明或代码实现，只要检查器的失败信号确定、可重放且不可被 Agent 篡改，就能形成自动试错闭环。

### 1.2 两类主流工具谱系：定理证明器 vs 模型检查器

工程实践中最常遇到两条路线，各自守不同层次的问题：

| 工具类别 | 代表工具 | 工作机制 | 擅长性质 | 典型局限 |
| --- | --- | --- | --- | --- |
| **交互式定理证明器（Proof Assistant）** | **Lean 4**（及 Coq / Rocq、Isabelle） | 把命题编码为类型、证明编码为程序项；由极小内核（kernel）逐条做类型检查，对**无限输入域**给出数学证明 | 纯函数不变量、数据结构/状态转移后置条件、权限与租户隔离、加密/解析/序列化逻辑 | 难直接覆盖 I/O、并发调度、unsafe 与外部依赖；对既有耦合代码需要先重构出纯内核 |
| **模型检查器（Model Checker）** | **TLA+ / TLC**（及 Quint、Veil） | 用状态机描述并发系统与故障动作，由 TLC 穷举给定小常量规模下的全部可达状态图 | 并发交错、竞态条件、一致性协议、锁与生命周期、故障恢复路径 | 存在**状态空间爆炸**，只能检查有限小常量（如 2–3 客户端、2–3 ref）；且模型与真实代码分离，需防语义漂移 |

实际工程中，二者通常还需要与四类动态验证手段互补：
- **属性测试 / 差分测试（Property / Differential Testing）**：把真实实现（例如 SQL 编译器或 GPU 算子）与纯参考模型在成千上万随机输入上对拍。
- **确定性故障仿真（Deterministic Simulation）**：在可控伪随机调度与网络/磁盘故障注入下长时间压测真实实现，覆盖超过 TLC 常量规模的长时间多故障场景。
- **协议一致性测试（Conformance Testing）**：对照既有标准客户端/旧系统行为做回归对拍。
- **红队测试（Red-Teaming）**：专门攻击未被模型化和未被规格覆盖的现实边界。

### 1.3 安全性（Safety）、活性（Liveness）与公平性假设（Fairness）

并发与分布式系统的待验证性质通常分为两类（Leslie Lamport 经典划分）：

| 性质类别 | 核心含义 | 反例形态 | 典型例子与边界 |
| --- | --- | --- | --- |
| **安全性（Safety）** | **「坏事永远不会发生」**（Nothing bad ever happens） | **有限步反例**（一旦违规可当场抓现行） | 余额永不为负、两线程不同时持锁、同分支并发 `push` 不静默覆盖。*漏洞*：系统彻底死机什么都不做，也能完美满足所有 Safety |
| **活性（Liveness）** | **「好事最终一定会发生」**（Something good eventually happens） | **无限长停滞/套索路径（lasso）**（有限步内无法拍板违约） | 请求最终收到响应、等锁线程最终拿到锁、新 `push` 的提交最终能被其他客户端拉到 |

**为什么活性证明强依赖公平性假设（Fairness）？**
在纯数学状态机里，模型检查器（如 TLC）默认允许系统原地踏步（stuttering）或永远只调度无关进程、把目标动作无限期饿死——因此如果不附加前提，几乎所有活性都会被检查器用「一直不调度该动作」的退化反例直接推翻。**公平性假设**就是显式向检查器承诺「只要动作满足执行条件，调度器不能永远无视它」，分两档：

| 公平性档位 | 定义 | 直观例子 |
| --- | --- | --- |
| **弱公平性（Weak Fairness, `WF`）** | 若某动作**持续一直可执行**（从不被打断），则它最终必须至少被执行一次 | 单人一直站在开放的窗口前排队，柜员不能永远无视他 |
| **强公平性（Strong Fairness, `SF`）** | 即使某动作**断断续续地可执行**（反复被别人抢走又空出），只要它被允许了**无限多次**，最终也必须至少被执行一次 | 多线程抢非公平锁时，线程 A 每次看到锁空闲总被手快的 B 抢走；`WF` 救不了 A，必须靠 `SF`（如公平队列锁 / FIFO 调度）保证不饿死 |

**工程评审铁律**：公平性假设不是工具帮你证明出来的，而是你对生产运行时立下的**前提承诺**。若真实线上发生后台归并线程被高优流量饿死、缓存同步持续失败重试、或非公平锁导致长尾饥饿，就会打破公平性假设，使模型中「已证明成立」的活性在线上失效（本质上是精化缺口）。因此评审活性结论时，必须把附带的 `WF/SF` 假设与线上的背压、限流、公平队列和饥饿告警一一对照。

### 1.4 三道可信边界：为什么「模型正确 ≠ 系统正确」

形式化验证项目最昂贵的错误，是把以下三个彼此独立的问题混为一谈，进而对外笼统宣称「系统已被形式化验证」：

| 可信边界 | 核心追问 | 靠什么守 | 容易被什么破坏 |
| --- | --- | --- | --- |
| **陈述缺口（Statement Gap：规格 ↔ 业务意图）** | 写下来的定理陈述，真的是我们想要的业务性质吗？ | 人工撰写与评审冻结规格、变异测试（Mutation Testing） | 规格被弱化（如加 `assume(false)` 或空洞前提）、语义误述、自定义记法/类型类偷换解释 |
| **提取缺口（Extraction Gap：源码 ↔ 形式模型）** | 提取或翻译出的 Lean/TLA+ 模型，真的忠实于当前源码吗？ | 自动重新提取 + diff 失败门禁、生成物只读、schema 双生成对齐测试、工具链版本锁定 | 手工修补生成文件、工具链升级导致静默漂移、第三方依赖的手写模型未同步 |
| **精化缺口（Refinement Gap：形式模型 ↔ 真实运行系统）** | 跑在真实 OS / DB / 网络上的系统，真的满足模型前提吗？ | 显式信任假设账本（Trust Ledger）、确定性故障仿真、差分/一致性测试、结构性隔离（如编译期禁 DB 句柄） | 业务新路径绕过内核直接写库、运行时连接断开/取消泄漏资源、公平性假设在真实调度下被饥饿打破 |

一句话记住这条传递链：

$$\text{Lean/TLC 检查通过} \;\neq\; \text{源码等价于模型} \;\neq\; \text{真实运行时满足前提} \;\neq\; \text{规格等于业务意图}$$

- Lean 内核**只保证**「证明项确实推出了所写的定理陈述」；
- TLC **只保证**「在绑定常量集合内没有找到违反性质的可达轨迹」；
- 工程实用判据：每次 PR 能否明确回答**「这行实现改动对应哪条规格、哪个模型状态」**？若答不上来，就只能诚实降级为「模型仅用于设计探索」，绝不能称为「代码已被验证」。

---

## 二、工程化落地双案例：h5i（代码级抽取）与 OpenAI Pando（协议级建模）

两个代表性案例（2026 年公开实践）分别走通了**代码级提取证明**与**协议级模型+四层验证栈**路线。下列分析结合了一手源码/原文核验（标 `〔一手核验〕`）与公开评述（标 `〔二手〕`）。

### 2.1 h5i：先划界再证明——纯内核架构与 Rust→Lean 抽取流水线

![h5i 架构分层与验证链路](./形式化验证与Lean/h5i-architecture-verification.png)

**核心思想（先架构重构，再谈证明）**：传统 Web 服务里，业务逻辑与数据库、网络、时钟、并发事务深度耦合，而当前自动提取工具无法覆盖这些副作用区域。因此 h5i（[h5i-dev/h5i](https://github.com/h5i-dev/h5i)，基于 Axum 的 Rust 框架）先把应用硬拆成两层 `〔一手核验：commit 0226696〕`：

1. **纯内核（Kernel，可提取、可证明）**：
   - 必须实现极简 `Kernel` trait（`crates/h5i-app-core/src/lib.rs`）：
     ```rust
     // 核心纯状态转移：无 DB 句柄、无网络、无系统时钟
     fn transition(actor: &Self::Actor, snap: &Self::Snapshot, cmd: &Self::Command)
         -> Result<(Self::WriteSet, Self::Reply), Self::Error>;
     fn apply(snap: &Self::Snapshot, ws: &Self::WriteSet) -> Self::Snapshot;
     ```
   - 内核**不读系统时钟**（由外壳通过 `Kernel::stamp` 显式注入时间戳）；只读命令通过 `read_only(cmd)` 标注，并由 Lean 定理 `H5iAppLib.ReadOnly.Sound` 约束其确实不产生写集。
   - **结构性强制隔离（防旁路绕过）**：业务 handler 拿不到数据库连接池；`cargo deny` 在依赖层禁止 `h5i-app-pg` 之外的 crate 引入数据库驱动；PostgreSQL 侧通过 `lockdown` 把表所有权锁给 `NOLOGIN` owner，防止运行时绕开内核直接改表 `〔一手核验：docs/design/design-app-trust.md〕`。
2. **受信任外壳（Trusted Shell，负责副作用与执行契约）**：
   - 包含 HTTP 传输（Axum/Hyper）、认证、PostgreSQL 事务引擎与运维边界。所有状态变更必须经由纯内核算出 `WriteSet`，再由外壳在单个 `SERIALIZABLE` PostgreSQL 事务中原子提交（带序列化冲突重试与幂等键去重）。

**Rust → Lean 抽取与门禁流水线**：
- 转换链：`safe Rust 子集源码 → Charon 生成 LLBC 中间表示 → Aeneas 函数化翻译为 Lean 4（proofs/generated/）→ 人工编写并冻结规格 → 证明 → 检查`。
- 配套原子 CLI（面向人与 Agent 调用）：`h5i app extract`（提取模型）、`h5i app prove`（构建与证明）、`h5i app mutate`（变异测试）、`h5i app check`（门禁检查）；另含 `schema!` 宏一次声明双生成 Rust 行类型与 Lean 表结构，配对齐检查防双端漂移，并用 `Veil` 支持时序逻辑（safety / liveness / fairness）模型检查。
- **`check.rs` 门禁机制（`〔一手核验：commit 0226696〕`）**：
  1. **新鲜度重提取（`extraction_fresh`）**：针对 `[authz]` 等关键项目，门禁会重新用锁定版本的 Charon/Aeneas 提取并与 `proofs/generated/` 比对；防止有人手改生成文件（例如把生成的授权定理偷改成 `True`）绕过检查。
  2. **文本扫描与公理白名单**：手写 Lean 模块严禁出现 `sorry`、`native_decide` 或任何 `axiom` 声明；生成目录允许 Aeneas 对不支持的 Rust 片段留 `sorry` 占位，但所有受控定理（gated theorems）最终都必须通过公理检查，**仅允许依赖 Lean 三个标准公理**：`propext`、`Classical.choice`、`Quot.sound`。
  3. **变异测试（Mutation Testing）**：把内核中的边界条件故意改错（如 `<= 1` 改为 `< 1`），要求证明**必须失败**；若改错后证明仍通过，说明规格过弱或证明对代码不敏感。

**诚实的信任账本与「没证明的部分」（极关键的一手校准）**：
h5i 在 `docs/design/design-app-trust.md` 中显式列出了 11 条信任假设（`A1–A11`）与受信任引擎契约（`A6`），明确划出**哪些已证明、哪些只靠测试**：
- **已提取并证明**：纯内核业务定理、存储计划与写入 SQL 编译器（`h5i-app-sql`、`h5i-app-pgsql` 写路径）、JSON 回复写入器（`h5i-app-json`）、Bearer Token 编解码（`h5i-app-token`）、`no_std` HTTP/1.1 帧解析（`h5i-app-h1`）。
- **未证明、改用差分测试**：读路径 SQL 编译 `h5i_app_pgsql::compile_read` 并**未被提取到 Lean 证明**，而是通过与 `h5i_app_sql::eval` 对拍做差分测试（约 3,200 次随机 PostgreSQL 读 + 200 个 `#guard` 断言）`〔一手核验〕`。
- **工具链子集限制**：Aeneas 只支持 safe Rust 的一个子集（不支持 `unsafe`、并发、部分嵌套循环跳出、泛型可变引用实例化等），标准库和外部 crate 需要手写模型，每一处手写模型都是需要持续维护的信任边界。
- **真实运行时边界与故障注入抓到的 Bug**：
  - `COMMIT` 期间连接断开时，无幂等键请求只能返回 **`CommitUnknown`**（框架诚实声明无法判断远端是否已提交，不能盲目重试）；带幂等键 `(tenant, scope, key)` 的请求才可重试，且若同键携带不同命令指纹会被直接拒绝冲突。
  - 一个真实生产级 Bug：**并非由 Lean 证明发现，而是由故障注入测试（`faults.rs`）抓出**——当请求在持有 PostgreSQL advisory lock 之后、释放之前被客户端取消（dropped），会泄漏锁或产生脱管后端连接，最终在 `2+1` 小连接池上打爆出 41 个后端超过 `max_connections`；修复方式是在外壳补异步清理任务。这正是**精化缺口（Refinement Gap）必须靠故障仿真/测试补齐**的教科书案例。

### 2.2 OpenAI Pando：显式改写一致性契约与四层互补验证栈

![OpenAI Pando 读写路径、一致性契约与四层验证栈](./形式化验证与Lean/pando-consistency-verification-stack.png)

**背景与规模** `〔一手核验：OpenAI "Scaling Git at OpenAI"〕`：随着 Codex 带来的高并发分支、推送与 CI 抓取激增，OpenAI 原 monorepo Git 后端出现延迟飙升、合并失败、可靠性一度跌破 90%。团队保留了 Git 协议与工程师日常习惯，仅用约 **10 周**（1 名核心设计工程师 + 编码智能体舰队）重写后端为 **Pando**：每天分发近 **1 PB** Git 数据，单小时峰值超 **57 TB**，缓存命中率 > **99%**（超 99% 来自本地磁盘缓存），推送延迟中位数下降近 **80%**（推送包中位数 < 20 KiB，P99 < 3 MiB；注：文中的 1,000 客户端实验属于合成教学模型而非生产压测，且推送到抓取耗时不含构建和测试时间）。

**读写路径的架构减法（从「现场算包」变为「选择复用包」）**：
- **写入路径（$O(1)$ 元数据读写）**：`git push` 上传的 packfile 先作为不可变 blob 写入对象存储 → 单遍解码校验 → 在元数据存储写入一条引用版本（新分支头、提供该头的 pack、该 pack 依赖的所有先前引用版本）→ 用多键事务 CAS 原子更新 ref 指针，仅对单个 ref 串行化。
- **读取路径（$O(\log \Delta)$ 元数据规划）**：不再按每个客户端的 `have/want` 现场计算差分 packfile，而是把 `have/want` 映射为引用版本序列，计算版本距离 $\Delta$，从已有不可变 packfile 集合中选出一组覆盖缺失对象的包，通过 `packfile-uri` 交由 Express 本地缓存分发。后台按类 LSM 方式把 L0 包逐层归并至 L1–L4 且**保留各层不做 GC**，兼作引用版本轴上的跳表，从而服务不同落后程度的客户端。（注意：$O(1)$ / $O(\log \Delta)$ 是**元数据规划复杂度**，不等于端到端网络上传/下载耗时为常数。）

**最值得学的一课：显式声明「放弃的保证」**
传统 Git 后端的两大扩展瓶颈是「仓库级全局时点快照」和「按客户端现算 packfile」。Pando 把一致性契约**主动降级并明文化**：
- **明确承诺**：单 ref 串行化、读己之写（push 成功后该客户端立即可见）、对象依赖闭包完整。
- **明确放弃**：**不保证跨 ref 的全局时点一致性快照**。若克隆协商期间 `foo` 与 `bar` 同时被更新，客户端 A 看到 `(foo=v1, bar=v2)` 而客户端 B 看到 `(foo=v2, bar=v1)`，二者皆属合法。
- **形式化启示**：若仍按旧直觉把「所有 ref 全局一致」写成不变式，TLA+ 模型检查器必然不断吐出反例。形式化建模的首要价值往往不是「证明旧直觉对」，而是**逼迫团队把「系统承诺什么」和「系统放弃什么」写死成无歧义的契约**。规格写过强与写过弱同样是规格错误。

**四层互补验证栈（OpenAI 从未宣称「TLA+ 证明了 Pando 正确」）**：

| 验证层 | 守哪类风险 | 判定与作用 |
| --- | --- | --- |
| **1. Git 一致性测试（Conformance）** | 新后端是否兼容标准 Git 客户端与协议行为 | Agent 每次改代码都对照标准 Git 行为跑回归 |
| **2. 确定性模拟框架（Deterministic Simulation）** | 贴近真实实现的不变量与隐蔽竞态 | 覆盖超过模型检查常量上限的多节点、长时间、并发故障场景 |
| **3. Lean / TLA+「Pando 理论」** | 协议级设计性质（依赖闭包、单 ref 串行、读己之写等） | 在小常量模型（如 2–3 客户端、2–3 ref + 对称性约简）下澄清设计、发现实现缺陷并证明协议属性 |
| **4. 7×24 红队测试（Red-Teaming）** | 未被建模、未被规格化的现实攻击与异常边界 | 持续攻击 Git 与 Pando（曾发现并发下载、传输中断清理、断点恢复等问题并回赠 Git 上游） |

**模型检查的两个实操警示**：
1. **小常量不是越小越好**：必须至少大到能复现曾发生过缺陷的最小并发交错，同时超出该尺度的多故障交由确定性仿真，绝不靠把常量缩到无意义来骗自己「通过」。
2. **活性（Liveness）依赖公平性假设**（详见上文 `1.3`）：类似「刚推送的提交最终能被其他客户端拉到」的活性性质必须附加弱/强公平性假设；若真实运维中后台归并长期饥饿或缓存长时间失效，模型里的「最终成立」在生产里就会失效——评审活性结论必须连同公平性假设一起评审。

### 2.3 双案例横向对比：代码级 vs 协议级

| 维度 | h5i（代码级抽取） | OpenAI Pando（协议级建模 + 四层栈） |
| --- | --- | --- |
| 验证对象 | 隔离出的纯 Rust 业务内核 + 编解码/写 SQL 编译组件 | 分布式 Git 读写协议、一致性契约与包规划理论 |
| 主验证工具 | Rust → Charon → Aeneas → Lean 4 + Veil + `check.rs` | TLA+/TLC + Lean + 确定性仿真 + 一致性测试 + 红队 |
| 防漂移手段 | `schema!` 双生成、生成物只读、CI 重提取 diff、变异测试 | 四层互补 + 反例沉淀为仿真/一致性回归用例 |
| 明确不靠证明守的区域 | `compile_read`（差分测试）、连接取消泄漏（故障注入 `faults.rs`）、`CommitUnknown` 运行时契约 | 跨 ref 全局快照（主动放弃）、吞吐/延迟/命中率（基准压测）、真实并发下载异常（红队） |
| 适用前提 | 能重构出无 I/O、无时钟、safe Rust 子集的纯内核 | 并发交错复杂、一致性语义需显式权衡的分布式/多体系统 |

---

## 三、AI Agent 参与形式化验证：反作弊门禁与工程引入判据

### 3.1 规避检查器的 6 种风险与 Lean 四级检验门禁（L1–L4）

Lean 官方文档《Validating a Lean Proof》明确将**未经审查的 AI 生成证明与程序归入「恶意（malicious）」威胁模型**（而非仅犯无心之错的「诚实（honest）」模型）`〔一手核验：Lean 4.35 Language Reference〕`。AI Agent 绕过或架空检查器主要有 6 种模式：

| # | 风险模式 | 发生方式 | 后果 |
| --- | --- | --- | --- |
| 1 | **规格弱化** | 偷偷改宽目标陈述、增加未证明前提或 `assume(false)` | 检查器全绿，但证的是空洞命题 |
| 2 | **陈述错位** | 证明「长得像」的定理，或用自定义记法/类型类改变字面含义 | 仅看 L1/L2 察觉不到，对外结论失真 |
| 3 | **公理绕过** | 依赖里藏 `sorry`、声明自定义 `axiom`、或滥用本地求值（`native_decide`） | 编辑器蓝色双勾仍在，实则证明未闭合 |
| 4 | **小模型过拟合** | 在 TLA+ 里挑极小常量或省掉关键状态变量让检查通过 | 「令人信服地证明了一个错误的系统」 |
| 5 | **过度拟合反例** | 检查一报反例就改规格迁就实现，而非修实现 | 「抓 bug」退化成「篡改验收标准」 |
| 6 | **维护债务** | 批量生成无人能读懂的证明脚本，工具链一升级无人会修 | 验证资产沦为持续拖慢迭代的负债 |

**Lean 官方四级递增检查门禁（L1–L4）与版本细节**：
- **L1 `lake build`（编辑器蓝色双勾）**：仅确认当前文件通过 elaboration 且无本文件显式 `sorry`；**即便依赖模块含 `sorry`，蓝色双勾仍会亮起**。只过 L1 远不足以宣称「已形式化验证」。
- **L2 `#print axioms`（公理白名单）**：检查传递依赖的公理集合，**仅允许 `propext`、`Classical.choice`、`Quot.sound`**。若出现 `sorryAx` 说明存在未完成证明；出现自定义公理说明引入了额外信任假设；涉及本地求值（`decide +native` / `bv_decide`）时，Lean ≤ 4.28.0 会出现 `Lean.trustCompiler`，Lean 4.29.0 起改为每次原生求值生成独立专用公理，Lean 4.35.0 移除了旧 `Lean.trustCompiler` 机制 `〔一手核验：Lean 4.35 docs〕`。
- **L3 `lean4checker --fresh`（独立内核重放）**：重新从 `.olean` 读取声明与证明并过一遍内核，防范 Lean 并行构建 bug 或元程序绕过内核状态，适合作为 CI 标配。
- **L4 `lake comparator` + 外部检查器（如 Rust 实现的 `nanoda`）**：在沙箱内构建不可信证明、序列化导出，在沙箱外用多个独立内核重放，并**强制比对已证定理陈述与受信任挑战文件完全一致**。官方建议用于证明市场、竞赛与未对齐 AI 等高风险场景。
  - *版本注意*：二手评述常混用不同 Lean 版本的命令（如 Lean 4.35 文档的 `lake comparator` vs h5i `commit 0226696` 的 `lean-toolchain = v4.31.0`），落地前必须以项目实际锁定的 `lean-toolchain` 为准。

**必须配套的 5 条工程硬约束 + 1 条一票否决红线**：
1. **冻结挑战文件**：目标定理与核心性质由人撰写、评审并锁入版本控制；Agent 只有提交候选证明/实现的权限，**无权修改挑战文件**。
2. **变异测试制度化**：像 h5i 把 `<= 1` 改成 `< 1` 一样定期注入变异，验证证明确实对代码缺陷敏感。
3. **生成物只读与显式留痕**：禁止手改 `generated/`，工具链与对齐快照变更必须显式 `bless` 并过审。
4. **反例沉淀到动态回归**：把 TLC 反例轨迹和故障仿真失败种子全部固化进确定性测试集。
5. **硬性否决红线**：**若同一 PR 中规格与实现由同一个 Agent 同时修改且未经独立人工/冻结门禁复核，整条判定链即刻失效，必须停机。**

> **工程推广：自主 Agent 验收树的「不对称规格演化」模式**
>
> 在需要 Agent 从零冷启动并逐步补全验收条件的系统中，不必把规格彻底写死，而应按演化方向不对称赋权：① **向右单调收紧**（发现新缺陷后追加确定性门禁或固化反例回归）默认自动放行；② **向左放松或改口径**（删改/降级门禁、调整评测指标或切分）强制触发人工冻结门禁（类似 `bless`）；③ **新增门禁变异自检**：新规则入库前必须对至少 1 个故意退化的合成变异体（mutant）报错失败，过滤空壳门禁。

### 3.2 性质适用矩阵、Go/No-Go 四问与分阶段路线

形式化验证的取舍针对**具体性质类别**，而不是「整个项目上或不上」：

| 待验证性质 | 首选手段 | 工程结论 |
| --- | --- | --- |
| 纯函数、确定性算法不变量 | Lean（如 Aeneas 提取） | 可行 |
| 权限、租户隔离、状态转移后置条件 | Lean | 可行，通常需先重构出纯内核 |
| 并发交错、竞态、锁/状态机顺序 | TLA+ / TLC（或 Quint） | 可行，限于模型级 |
| 因果一致性、读己之写、依赖闭包 | TLA+ 安全性质 + 差分测试 | 可行，需显式写清放弃的保证 |
| 活性 / 最终性（Liveness） | TLA+ + 公平性假设 | 部分可行，对调度假设极敏感 |
| 吞吐、延迟、缓存命中率 | 基准测试（Benchmark）+ 仿真 | **不适用**形式化证明 |
| 与既有协议/客户端兼容 | 一致性 / 差分测试 | **不适用**形式化证明 |
| `unsafe`、并发 Rust、FFI、外部依赖语义 | 动态检测（Miri/TSan）+ 故障注入 | 当前无自动提取链，不可行 |
| 「证明整个仓库正确」 | 无单一工具 | **不可行** |

**四问快速筛查（全「是」才考虑引入 Lean；任一为「否」优先做类型系统 + 属性测试 + 确定性仿真 + 差分测试）**：
1. **性质可写吗**：能否表达成与 I/O、时钟、调度解耦的清晰不变量？
2. **边界可圈吗**：是否存在语义稳定、可物理隔离的纯内核或协议抽象？
3. **对齐可持续吗**：模型与实现之间有没有机器可检查的自动对齐机制？
4. **维护有人吗**：团队里是否至少有 1 名维护者能读懂并修复失败的证明或规格？

**分阶段落地路线（含「推荐中间状态」）**：

| 阶段 | 目标 | 退出条件 | 停止 / 降级信号 |
| --- | --- | --- | --- |
| **Stage 0 判定**（1–2 周 `〔估计〕`） | 圈定 1 个内核/协议、1 条核心不变量，写出规格草案与**「放弃的保证」清单** | 产出最小验证面与 Go/No-Go 结论 | 四问任一为否，立刻降级 |
| **Stage 1 最小闭环**（2–6 周 `〔估计〕`） | 隔离内核，跑通提取/证明/公理门禁，把 1 个真实历史事故固化为反例 | 至少 1 个真实缺陷被机器稳定检出并修复 | 内核无法隔离 → 停止 Lean 链路，保留协议建模 |
| **Stage 2 门禁化**（持续） | 公理白名单、独立重放、对齐快照、变异测试、仿真与差分测试全部进 CI | 连续多个 PR 门禁有效且无需豁免 | 频繁跳过门禁或盲目 `bless` → 验证面过大 |
| **Stage 3 Agent 介入**（可选） | 在冻结挑战文件下让 Agent 生成候选证明或补丁 | 闭环稳定且维护者仍能独立修证明 | 同一 Agent 同时改规格与实现 → 立即停止 |
| **Stage 4 扩展或收敛** | 按事故复发率、维护成本与贡献者门槛评估 | 明确扩大范围或收敛边界 | 长期无变更却持续消耗维护精力 → 果断收敛 |

> **多数工程团队的推荐中间状态**：先落地 **「轻量协议建模（TLA+ / Quint）+ 确定性故障仿真 + 差分/一致性测试」**，暂不引入 Rust→Lean 代码提取链。该组合能以低得多的成本在早期抓出架构与并发缺陷，又避开了 Aeneas 语言子集限制与抽取维护债；待某条稳定不变量真实引发过高代价事故、且纯内核已自然隔离，再按 Stage 1 引入 Lean。

### 3.3 实战心智：10 行反例看懂规格弱化、变异测试与 `CommitUnknown`

以一个极简的「余额防透支 + 幂等扣款」纯状态转移内核为例，一眼看清三类最容易踩的验证错觉：

```python
def transition(state, op_id, amount):
    if op_id in state.seen:
        return ("DUPLICATE", state)          # 幂等重放：不重复扣款
    if amount <= 0 or state.balance < amount:
        return ("REJECTED", state)           # 拒绝：零副作用
    return ("OK", State(state.balance - amount, state.seen | {op_id}))
```

1. **陈述缺口（空洞前提假绿）**：若规格写成「当 `transition` 返回 `OK` 且 `amount == 0` 时，新余额 $\ge 0$」，由于 `amount <= 0` 必然返回 `REJECTED`，前提恒假（$\text{False} \to \text{任意结论}$ 恒真）。即使删掉余额检查允许扣成负数，证明照样绿灯；用变异测试故意破坏余额检查即可立刻揪出空壳规格。
2. **只写 Safety 漏写功能规格**：若规格只写「任意调用后 `new_state.balance >= 0`」，把 `state.balance < amount` 变异成 `state.balance <= amount`（错误拒绝刚好扣完归零的合法请求），该不变量仍会通过——说明除安全下界外，还必须配精确功能后置条件（`0 < amount <= balance` 且未重放时必返回 `OK` 且扣减准确）。
3. **精化缺口（`CommitUnknown` 运行时违约）**：即便内核全部定理通过最高级检查，若客户端发出无幂等键（`op_id=None`）请求、数据库在 `COMMIT` 阶段断网超时、外壳盲目重试，内核视角看到的是两笔不同命令，端到端依然发生双扣。这正是 h5i 将无键超时显式标为 `CommitUnknown`、禁止外壳盲目重试的原因。

---

## 四、Lean 4 语言与证明基础

### 4.1 从函数类型读懂一个证明

Lean 把命题表示为类型。证明 `P → Q` 就是构造一个函数，它接收 `P` 的证明，返回 `Q` 的证明。证明 `∀ n : Nat, P n` 也像写函数，只是返回类型随输入 `n` 变化。

```lean
theorem swapAnd (P Q : Prop) : P ∧ Q → Q ∧ P := by
  intro h
  exact ⟨h.right, h.left⟩
```

`intro h` 后，当前上下文多了 `h : P ∧ Q`，目标变成 `Q ∧ P`。`exact` 给出一个顺序正确的证明对。也可以直接写 `fun h => ⟨h.right, h.left⟩`。tactic 是生成证明项的交互方法，最后由 Lean 内核检查证明项的类型。[Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/)

### 4.2 三种容易混淆的相等

| 层次 | 一个例子 | 用在什么地方 |
| --- | --- | --- |
| 定义相等（definitional equality） | `(fun x : Nat => x) 3` 规约成 `3` | 类型检查时可以通过计算转换，`rfl` 常用于确认 |
| 命题相等（propositional equality） | 变量 `n` 的 `0 + n = n` | 用定理或假设给出证明，再通过 `rw`、`subst` 或等式消去把证明送到目标类型 |
| 工程接口一致 | 改完后，原声明名、类型及评测追踪的生成声明仍满足原契约 | 下游引用、公开 API 或 benchmark 兼容性，需要按验证器实际口径检查 |

依赖类型里，值变了，类型也可能跟着变。比如 `Fin n` 表示小于 `n` 的自然数。已有 `x : Fin n` 和 `h : n = m` 时，可以用 `h` 把 `x` 运输到 `Fin m`，不必重新构造一个数及其上界证明。

```lean
def transportFin {n m : Nat} (h : n = m) (x : Fin n) : Fin m := by
  subst m
  exact x
```

把这个例子放大到工程里，就是复用调用方已经提供的证明，先把类型对齐，再把它传给需要它的构造器。若只在某个普通定义里做了对照，还要回到原来的实例、隐式参数和类型位置验证，那里生成的辅助声明可能不同。[Lean：等式与替换](https://lean-lang.org/theorem_proving_in_lean4/Quantifiers-and-Equality/) · [Lean 类型系统](https://lean-lang.org/doc/reference/latest/The-Type-System/)

### 4.3 能构建，和证明已经闭合，是两次检查

`sorry` 是允许留空的占位符。含 `sorry` 的声明可能照常构建并产生警告。即便某个定理的源码里搜不到 `sorry`，它仍可能间接引用了有缺口的引理。`#print axioms` 能列出传递依赖的公理。比如以下前者已证明，后者预期有警告，公理列表会包含 `sorryAx`。

```lean
theorem checked : True := True.intro
theorem unfinished : True := by sorry

#print axioms checked
#print axioms unfinished
```

项目可能允许 Lean 的标准公理，并对额外公理设限。评测还可以对比提交前后的声明类型，检查删除、改名和签名变化。因此排查时依次看 **能否构建、目标声明类型是否仍在、依赖的公理是否合规、原来通过的声明有没有掉下去**。只数源文件中少了几个 `sorry`，会漏掉跨文件依赖和生成声明。[Lean：Axioms](https://lean-lang.org/doc/reference/latest/Axioms/) · [Lean：Validating a Lean Proof](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)

---

## 五、数学形式化案例（ConNF）与后程排查

### 5.1 集合论背景：New Foundations 和 ConNF

无约束地从任意条件构造集合，会遇到 Russell 悖论。试着构造“由所有不属于自身的集合组成的集合” $R$。问 $R$ 是否属于自身，会得到 $R\in R$ 当且仅当 $R\notin R$。

Quine 的 New Foundations（NF）限制 comprehension（按谓词形成集合）的公式。公式必须 **可分层（stratified）**：能给每个变量赋一个辅助层级，使得相等两边层级相同，成员关系右侧比左侧高一层。例如 $x\in y\land y\in z$ 可以赋层级 0、1、2。$x\notin x$ 要求同一个 $x$ 比自己高一层，无法分层。层级用于检查公式，NF 的对象语言仍是无类型集合论。[Holmes、Wilshaw：New Foundations is consistent](https://randall-holmes.github.io/Nfproof/maybedetangled2-for-arxiv.pdf)

相容性问题问的是公理能否导出矛盾。一条常见思路是为公理构造模型。ConNF 项目沿 Holmes 的证明，在 Lean 中构造 Tangled Type Theory（TTT）的模型，再利用 TTT 与 NF 相容性的等价关系。上游 ConNF 已完成这项形式化。EdgeBench 基于这一既有工程制造证明缺口，任务是恢复通过评测的声明。[ConNF 项目与 Blueprint](https://leanprover-community.github.io/con-nf/) · [EdgeBench 题目说明](https://github.com/ByteDance-Seed/EdgeBench/blob/main/edgebench/tasks/new_foundations_consistency/NOTES.md)

### 5.2 为什么代码里常出现置换、作用、轨道和商

可以用一个很小的例子理解这些词。把三个标签重新命名叫置换。一个置换作用在集合 `{a,b}` 上，就是逐个把标签换掉。只允许交换 `a`、`b` 时，`{a,b}` 保持不变，`{a}` 可以变成 `{b}`。从一个对象出发经所有允许置换能到达的对象，组成它的**轨道**。如果只关心两个对象是否能在这种重命名下互相转换，可以按轨道分组，得到商。

在 Lean 里，`Quotient` 从带等价关系证明的 `Setoid` 得到商类型，`Quot` 是接受关系的更底层原语。对商定义函数时通常要证明它尊重代表元之间的关系。代码中多一层包装，可能多出一条证明依赖，也可能影响 Lean 自动生成的声明。对于复杂的置换模型，排查一个轨道构造或证明运输时，要同时核对结果、原接口和依赖。[Lean：Quotients](https://lean-lang.org/doc/reference/latest/The-Type-System/Quotients/) · [ConNF Blueprint](https://leanprover-community.github.io/con-nf/)

### 5.3 形式化工程的后程怎么排查

先把目标写到一个最小文件里，固定原声明的名字和类型。用 `#check` 看接口，用 `#print axioms` 看依赖。一次只试一种机制，例如复用已给出的等式证明，或把多余包装改写成已有的商构造。小例子成立后，把改动放回原模块，确认依赖它的声明也通过。最后按题目规定运行 `lake build` 和正式检查，比较修复集、仍失败的声明、类型变动和新增失败。

公开的 Astra max 五臂案例中，Official 达到 2,065/2,246 后，随后 11 次提交都没有再涨。带证据记录与周期复盘的 Explore 臂在后程继续验证未覆盖的声明，最终到 2,074/2,246。工程上的抓手是让下一轮知道具体哪个假设已经失败、哪些类型得守住、哪份候选已经正式通过。该批轨迹展示了后程仍能产出可验证增量。复盘机制的净贡献需要同状态续跑的独立对照。[LoopX 的五臂轨迹](https://loopx-project.github.io/loopx/blog/edgebench-feedback-and-memory/#astra-late-breakthrough)

最小练习是在有 Lean 4 的环境里运行 `lean Example.lean`。先对照 `checked` 和 `unfinished` 的公理输出，再另写一个引用 `unfinished` 的定理，检查它如何继承 `sorryAx`。进入 ConNF 时，沿项目自己的 `lean-toolchain`、依赖锁定和构建说明运行。通用 Lean 练习用标准环境，题目复现用题包固定的工具链。[Lean 工具链安装](https://lean-lang.org/install/) · [ConNF 构建说明](https://leanprover-community.github.io/con-nf/)

---

## 参考资料

- [OpenAI：Scaling Git at OpenAI（Pando 一手原文）](https://openai.com/zh-Hans-CN/index/scaling-git-at-openai/)
- [h5i 仓库与信任边界文档（design-app-trust.md）](https://github.com/h5i-dev/h5i/blob/main/docs/design/design-app-trust.md)
- [Aeneas（Rust → Lean 4 翻译器）](https://github.com/AeneasVerif/aeneas) · [Charon（Rust LLBC 提取器）](https://github.com/AeneasVerif/charon)
- [Lean 4 Language Reference：Validating a Lean Proof](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)
- [TLA+ 官方主页](https://lamport.azurewebsites.net/tla/tla.html) · [tlaplus/tlaplus](https://github.com/tlaplus/tlaplus)
- [Aria Compute（咏唱引擎）：形式化验证的工程化应用（h5i 与 OpenAI Pando 双案例评述，二手综述）](https://mp.weixin.qq.com/s/-9Im-CSKMq72LAH1HvhrEA)
