# AI-Agent

[toc]

## Intro

* Intro
  * 做大模型，很难理解全部，退而求其次，理解其能力的边界很关键

* 术语
  * Large Language Model(LLM)
  * ChatGPT
  * PaLM/Bard(Google)
  * Llama(Meta)
  * Github Copilot
* 大模型的发展
  * https://arxiv.org/pdf/2304.13712
  * BERT pretrain的概念
  * 2018年英伟达可以生成图片的StyleGAN模型、2019年DeepMind可以自动生成连续视频的DVD-GAN模型和2022年OpenAI聊天机器人ChatGPT是AIGC在应用层面的三个重要节点。

### 场景

![image-20250506022138609](./AI-Agent-Product&PE/image-20250506022138609.png)

### 大模型简要介绍

* 表面上做什么事情：不断根据前文生成"下一个"词
  * OpenAI的接口名：「Completion」
  * 上文信息越多，对后文信息的约束性越强

* 大模型的输入
  * 编码：word embedding、one-hot、文字、整数
* 关键要素
  * 数据
    * 微调数据如何大量获得

  * 算力
  * 训练技术：RLHF、prefix tuning、hard/soft prompt tuning、SFT、retrieval augment
  * 模型结构
    * Ilya: 数字神经网络和人脑神经网络，在数学原理上是一样的（把AI当人看）
* 影响要素
  * 信任
  * 安全
  * 隐私
  * 认知

### AI Engineer 的边界

> "One of your key responsibilities will be to coach the organisation and be at the forefront of deciding where and if LLMs are even needed to solve a business problem."

* [What is AI Engineer?](https://www.newsletter.swirlai.com/p/what-is-ai-engineering?utm_campaign=post&utm_medium=web)
  * **AI Researchers -** they are masters of prototyping, coming up with novel ideas and testing their hypothesis. Analyse the output data and come up with novel strategies how to keep continuously improving the models. Deep understanding of statistics and ML fundamentals. Nowadays, very likely they are able to run LLM training on distributed systems themselves.
    - What they might initially lack in skills is the ability to deploy real world production applications and implementing MLOps best practices in the world of LLMs.
    - "The goal of AI Engineer is to take what is already available and stitch up an AI system that would solve a real business problem."
  * **ML Engineers -** capable of building and deploying regular Machine Learning models as AI/ML systems with all of the bells and whistles of MLOps. This includes implementation of feedback flywheel and ability to observe and continuously improve the system. Also, ML Engineers are usually involved in Data Engineering to some extent, often utilising ML specific data stores like Feature Stores or Vector DBs.
    - What they might initially lack in skills is the ability to perform deep research and build production ready high throughput systems as well as implementing and operating regular software best practices.
  * **Software Engineers** - they are great! Capable of crafting complex high throughput, low latency systems that are deterministic. Translating business requirements into complex software flows. Masters of DevOps and software engineering best practices, capable of high velocity development and shipping to production in a safe way.
    - What they might initially lack in skills is the ability to reason in non-deterministic systems and knowledge how to observe and evaluate them. Also, it is not in their nature to continuously learn non software related topics that could completely shift in a day, requiring re-architecture of the entire system.

![image-20250227193138998](./AI-Agent-Product&PE/image-20250227193138998.png)

### 技能点

- **Research** - white papers need to become your best friend. There is so much research happening in the field of Agentic applications that it is hard to keep up. As an example, just recently, there has been a [paper](https://arxiv.org/abs/2411.10541) released with research around how Prompt Formatting can influence the performance of your LLM applications. The truth is that with internal data and compute resources at your disposal, you - the AI Engineer - are best positioned to do your own research on what works and what does not, and you should do it for the sake of your employer.
- **Prompt Engineering** - while it might sound simple, the techniques for prompt engineering and formatting are vast. When it comes to agentic systems, you are also dealing with cross agent prompt dependencies, shared state and memory that is also implemented via prompting. On top of this, everything needs to be evaluated so you will need custom evals for any prompt you are crafting coupled with datasets that you can test on.
- **Software Development -** no questions here, the systems you are deploying need to be solid. You need to know and follow software engineering and DevOps best practices.
- **Infrastructure -** one aspect of this is that you need to be able to deploy your own work, you could say it is part of Software Development. Also you need to understand your data and new types of storage systems like Vector DBs. In general, these are not new, but rarely used by non ML Engineers.
- **Data Engineering** - you would be surprised in how much time you would actually spend understanding, cleaning and processing the data that is then used in your AI Systems. Not everything is about prompting, the hardest part is usually integrating the data sources into your AI applications.
- **MLOps adapted for AI Systems (AgentOps)** - we have introduced a lot of good practices into building AI systems in the past ~5 years via the MLOps movement. Most of them should be transferred when building with LLMs.
  - Evaluation.
  - Observability. I talk about some of the challenges in observing Agentic systems in one of my articles: [Observability in LLMOps pipeline - Different Levels of Scale](https://www.newsletter.swirlai.com/p/observability-in-llmops-pipeline)
  - Prompt tracking and versioning.
  - Feedback and the continuous system improvement flywheel.

![structure](./AI-Agent-Product&PE/structure.png)

### 互联网已死，Agent 永生

> 参考资料：[互联网已死，Agent 永生](https://mp.weixin.qq.com/s/bHF1JT1QJeC6JVwoEVs08Q)

#### 核心论断

**Agent 才是软件的新主人。不要服务人，服务 Agent。**

#### 一、砍掉的六张旧地图（互联网时代已过时）

1. **DAU 过时**
   - 互联网时代：网状拓扑，网络效应，边际成本递减，DAU 是资产
   - AI 时代：星型拓扑，无网络效应，每用户多一份推理成本，DAU 是负债
   - ChatGPT 用广告逻辑扩张 DAU，Claude 摆明立场绝不加入广告

2. **工具→平台路径堵死**
   - 互联网时代：工具→社区→平台，三级火箭
   - AI 时代：工具本身足够强，不需要社区补充（社区本质是人帮人，AI 比人更能帮人）
   - 只有大模型公司、算力基座拥有者才能做平台（星型拓扑中心节点）

3. **SaaS 没死，但主人换了**
   - 过去：人类是软件用户（2B/2C），围绕"人怎么用软件"设计
   - 现在：Agent 是软件用户（2A），软件公司变成面向 Agent 的基础设施
   - 人类要的是结果，不是软件；Agent 可以自己看文档、百倍速操作软件

4. **"AI 应用"是错的**
   - "应用"天然暗示使用者是人，思维会被锁死在界面、交互、留存等面向人的思考
   - 换一个词，换一种思考：不要服务人，服务 Agent

5. **注意力经济已死**
   - 注意力经济：抢夺用户时间卖给广告商，零和博弈（平台赚你浪费的时间）
   - 生产力经济：付费让 AI 帮你完成工作，正和博弈（双方都创造价值）
   - 注意力经济追求停留时长，生产力经济追求结果交付效率

6. **"出海"过时**
   - Agent 的世界里没有海，不需要翻译、适配支付、本地化推广
   - 只需要把 API 做好、文档写清楚、协议对接好，全世界 Agent 都能找到你
   - 需要的不是出海，是接入新世界

#### 二、新世界的四块基石

1. **Token 是新时代的特权**
   - 顶级模型不仅没降价，反而更贵（Opus 4.6：200k 上下文内输入 /输出 ，上下文外更贵）
   - Claude Fast 模式：2.5 倍速度，5 倍 Token 费用，一天总消耗可达 12 倍
   - 算力马太效应：更多算力→更好结果→更多收入→买得起更多算力

2. **燃烧 Token 的速度，决定人的进化速度**
   - 买 Token 不是消费，是投资自己
   - 用 100 分顶级模型 vs 90 分模型，看似省钱，实则浪费最稀缺资源：判断力和时间
   - 用谷歌 vs 百度，一年认知差 2 倍；用顶级模型 vs 垃圾模型，一年认知差 100 倍
   - 要做能疯狂燃烧 Token 的事/产品：AI Coding、AI Agent、AI Video

3. **Agent 是新世界的人口红利**
   - 过去：研究怎么让人用得爽（界面、交互、推送）
   - 现在：研究怎么让 Agent 用得爽（API 稳定、文档清楚、结果准确）
   - 一个人可能有 10-100 个 Agent 工作，每个 Agent 每天调用外部接口几千几万次
   - Agent 时代增长飞轮：
     - 先被发现：Skills 发布早、文档好、测试到位、SEO 到位，让 Agent 需要时第一时间找到你
     - 再被依赖：稳定、准确、快速、有品味，每次调用返回更好结果，让它没理由换掉你
   - 反面：需要人联系销售、填表单、等审批的产品，Agent 用不起来，在新世界里不存在

4. **愿力时代**
   - Agent：有能力、有理性、有耐心，但不会产生任何想法
   - 人类：有欲望、有情感、有想象，但无法独自完成一件大事
   - 人类的价值：不是亲自干活，是决定干什么、为什么干
   - 人和人的差距：不取决于自己能做什么，取决于能驱动多少 Agent 为你做什么
   - 韩信点兵，多多益善：不是自己能打，是有一套体系，给多少兵都能管

#### 三、如何让海量 Agent 更容易找到并愿意付费

1. **让 Agent 第一个知道你**
   - 早发布 Skills/Tools
   - 写好机器可读的结构化文档（语义化、示例清晰）
   - 做好 Agent SEO（针对大模型检索优化）
   - 加入主流 Agent 生态（Claude Skills、GPTs 等）
   - 标准化能力描述和接口定义

2. **让 Agent 用了就离不开你**
   - API 高可用、低延迟、高并发
   - 返回结果准确、一致、有品味
   - 完全自助化（无需人工介入开通、计费）
   - 良好的错误处理、重试机制和降级策略
   - 每次调用都比上一次更好（持续学习和优化）

3. **产品设计面向 Agent**
   - API First：优先设计 API，UI 是次要的
   - 提供清晰的能力边界和使用示例
   - 支持标准协议（REST、GraphQL、gRPC）
   - 提供多语言 SDK 和工具库
   - 机器友好的计费和计量方式

#### 四、模型越顶级越好卖的认知

- **顶级模型的价值**：
  - 结果质量差异巨大（100 分 vs 90 分）
  - 时间和判断力是最稀缺的资源
  - 用顶级模型是投资，不是消费
  - 马太效应：更好的模型→更好的结果→更多收入→更好的模型

- **用户付费意愿**：
  - 愿意为更好的结果支付溢价
  - 认识到使用低质量模型是浪费生命
  - 孩子都不愿意跟智商低的模型聊天

- **商业策略**：
  - 顶级模型不需要降价，反而可以涨价
  - 可以按能力分级定价（如 Fast 模式）
  - 比拼的不是价格，是结果质量和速度



## 头部 AI 产品与公司

关键词：5000万美元ARR、Top Lean AI榜单、人均创收

模型公司的差异化还可从[模思的情境智能路线](#模思智能从回合制问答到情境交互)观察：持续感知、回应时机、硬件入口与用户反馈闭环，须分别核对愿景、公开能力和商业验证。应用公司的另一条路线是把窄场景中的用户上下文、主观评测和交互积累成难以被通用模型平均掉的能力，见 [YouMind 案例](#youmind窄场景评测资产与增长纪律)。

模型能力不断变化时，还要区分机会发现、早期吸引力与规模化经营，见[能力窗口、需求信号与验证阶段](#产品探索能力窗口需求信号与验证阶段)。原型惊艳、团队精简和模型跑分，都不能单独证明产品市场契合。

### 前沿模型的经济账：训练投入、任务分层与降价

> 来源：Hardy Tan / Startup Research《[Anthropic/OpenAI：Next Scale、后续应用场景、产品讨论纪要](https://mp.weixin.qq.com/s/dMtoHG70TbRLIAQtnY9J3Q)》，2026-11-13，主要对应 §1、§5–6。本文是讨论纪要；未获一手资料确认的收入、模型和资金数字按交流口径或情景理解。

规模扩展要同时回答“能否训练并持续迭代”和“能力如何变成收入”。前者见[数据回流与研究吞吐](./AI-Algorithms.md#从语料扩量到研究迭代)。后者不能只看最强型号的直接收入，也不能只看服务毛利：

| 观察对象 | 应计入的价值或成本 | 常见误读 |
| --- | --- | --- |
| 旗舰模型 | 难题上的溢价、品牌与能力边界；作为教师或辅助部署的间接收益 | 大部分请求不用它，就推断训练毫无价值 |
| 主力、小模型 | 针对特定任务优化后的成本、延迟、吞吐与质量 | 把今天便宜的教师数据、开放权重视为永久条件 |
| 一代模型的回收 | 训练、研究迭代、部署、服务与持续维护投入 | 推理收入减推理成本后的毛利，足以证明整体研发回本 |

会上谨慎方把一代模型的主要变现窗口估为约六个月，担心下一代到来前收不回训练投入；这是投资分析假设，不是统一会计规则，旧模型、数据、配方和教师能力也可能留下价值。小模型承接大部分工作、最强模型只处理少数难题，是另一种分工，但“4B 更划算”“只路由约 10% 难题”都是特定案例或推演，应以实际任务分布验证。

**降价后的用量增长，不等于收入增长。**在可比产品、相同统计口径下：

$$
\text{收入}=\text{有效单价}\times\text{付费用量}
$$

单价减半，需要用量翻倍才维持收入；降价 90%，需要十倍用量。成本也可能下降，收入持平不等于利润持平。纪要中“等效价格年降约 50%”是产品侧估计，不能套到所有 SKU；不同模型的收入占比、企业预算样本与不同时间的 ARR 也不能直接横比。新模型发布后的用量脉冲，更不等于持续留存。

于是 Labs 希望把高价值 workflow 和 context 留在工作台中，通过持续完成任务取得收益。按任务收费能更接近客户价值，但仍要明确结果归属、质量、验收和交付成本；完整机制见[企业 Agent 的组织上下文与结果交付](#企业-agent组织上下文决策记录与结果交付)。

#### 谁能持续投入，取决于现金、交付与需求

纪要对竞争的判断是：原来各守消费、企业或搜索主场的大公司，现在把大量资金压在相近的能力赛道。Google 有保卫搜索入口的动机；SpaceX／xAI 的判断取决于项目交付能否支持内部训练与云业务；Meta 的讨论围绕产品采用、留存与变现能否支持持续支出。这些解释了不同公司的激励，不能当作具体经营状态已被核验，更不能据此确认谁将在 2027／2028 年退出。

Labs 对 CSP（cloud service provider，云服务商）的议价权，可能来自其占**实际新增算力需求**的比例，而不只是合同 backlog。纪要转述的乐观情景是两家头部 Labs 的份额从 2026 年约 30% 升到 2027 年 50–60%；分母是增量算力，不是全部云市场。

同样，会中将“1,000 多亿美元现金、假设 IPO 再募约 1,000 亿美元、银行授信”合并成 2,000–3,000 亿美元资金空间，是未逐项验证的情景。已有现金、拟募资、可提款授信，以及最终交付的机房、电力和 GPU，是不同阶段；不能把后几项直接当作今天已经能用的算力。产能延迟也可能使资金充足与研究进度脱节。

### 5000 万美元 ARR 的 AI 应用公司有多少家？
- 全球 ARR 超过或等于 5000 万美元的 AI 原生企业约 40-70 家，主要集中在 AI Coding、内容创作 Agent、法律及教育等场景
- 中国背景或华人创立的公司：
  - Manus（蝴蝶效应）：25 年底以超过 20 亿美元被 Meta 收购，后遭外资安全审查撤销，26-08 老股东回购恢复独立
  - Genspark：前小度 CEO 景鲲创立，25 年 9 月 ARR 达 5000 万美元
  - OpenArt：Coco Mao 创立，20 人团队实现 7000 万美元 ARR
  - PixVerse 与 Lovart：PixVerse 25 年总收入超 4000 万美元；Lovart 10 月 ARR 突破 3000 万美元
- 推荐榜单：Henry Shi 维护的 "Top Lean AI" 榜单，收录人均创收超 100 万美元的团队

### AI 应用不是好生意：有用户有收入，却难成为独立公司

> 来源：[晚点 LatePost《有用户，有收入，AI 应用却不是好生意》](https://mp.weixin.qq.com/s/EANN8gVcsrRm4opUU3X58Q)，2026-08-31，作者祝颖丽，编辑赵磊。约 9600 字，基于 Kuse、OiiOii、Devv、AI 写作、AI 工作流等公司的真实案例。

#### 核心论断

- 独立 AI 应用同时面对三个问题：**产品多久会被模型吞掉、增长能不能带来利润、用户入口在谁手里**。找到需求、获得用户、做出收入，都不足以让一家独立公司长期成立
- "死透了"——一位接触过上百家 AI 创业公司的业内人士对 AI 应用行业的第一判断
- 两条突围路径：往下游去（卖结果/交付/进入客户经营），或往上游去（自己做模型）
- 投资人侧的同一判断：云九资本袁语把这个结构概括为「**两头低估、中间高估**」——模型与最终端服务交付被低估，听起来 scalable 的中间层应用会被两头吃掉；模型的提升对做细分、做交付的服务型公司是朋友而不是敌人。见 [金融投资与区块链.md - 云九资本袁语](./金融投资与区块链.md#云九资本袁语ai-投资是找天庭下凡的人)

#### 卖 token 的生意：增长越快，亏得越多

- **AI 应用本质上都在卖 token、做大模型的分销商**：Kuse 创始人吴显昆反思 ARR 指标，"你其实是在卖货，大家是把 GMV 当成 ARR 来说"，"所有 AI 应用本质上都在卖 token，你拿几个大客户，annualized 了一下不就 1000 万了吗"
- 起量快但质量差：Stripe 统计头部 100 家 AI 公司，年化收入做到 100 万美元中位只需 11.5 个月（2018 年头部 SaaS 是 15 个月）；但 ARR 注水普遍（一次性收入乘 12、最高单日×365）
- **续约率低**：传统 SaaS 本月付费用户下月 95% 续费；AI 应用的 coding plan 续约率远低于此
- **毛利差距大**：Bessemer 研究 20 家高速增长 AI 公司，商业化第一年毛利约 25%；传统云软件成熟期毛利约 70%
- **推理成本是结构性成本**：用户每用一次都产生推理成本，不随增长下降。免费/试用用户尤其烧钱：
  - Perplexity 公布的 60% 毛利率，是把约 3300 万美元（主要花在免费/试用用户的计算与网络成本）计入研发费用；若计入营业成本，毛利率为负
  - Cursor 截至 2026 年 1 月的季度毛利率为 -23%（含免费用户推理成本约 -31%）
  - 办公类 Agent 增长期毛利极端低到 -200%，好一点的 0%–10%
  - Fireworks CEO Lin Qiao 的概括："scaling to bankruptcy"（越增长越接近死亡）
- 案例：Kuse 每天新增上万用户却主动压低增长（新用户试用额度成本高）；OiiOii 排队 10 万、日活超 10 万，后来不看活跃只看付费转化/续费率/客单价
- 视频模型垄断定价权（Seedance 2.0 1 元/秒、量大难折扣）+ 同行补贴战，应用公司付费用户毛利只剩约 30%

#### 模型每升级一次，就让一批应用变得多余

- 模型升级吞噬应用的速度在加快：Epoch AI 估算 2024 年 4 月后前沿模型能力提升速度从每年约 8 个指数点提高到约 15 个
- a16z 消费 AI 榜单：2023–2025 年前 50 名中只有 14 家每次都在榜
- 案例：
  - **Devv Search**（张佳圆）：代码搜索产品，原计划搜索→代码生成→自动化三阶段；Claude 3.5 Sonnet（2024-06）和 Claude Code（2025-02）让搜索阶段只维持半年，市场直接跳过第二阶段。Devv 转做自然语言应用生成，窗口只有 2024-09 至 11 月，2025 年中 Devv 2.0 停止扩张
  - **AI 写作工具**：2023 年生成一篇论文成本 1-2 毛、售价约 70 元，年收入约 1000 万、净利润率 50%；2024 年增长停止，2025 年 Kimi/DeepSeek 免费写长文后收入归零。同类公司：Jasper 转企业营销、Copy.ai 连接销售流程、蛙蛙写作被手机厂商收购
  - **AI 工作流**：Skill 流行后成为标准配置，投资人认为"Skill 会替代 Workflow"，创业公司拿不到下一轮；创始人 3 个月内换两次方向
- 创业者失去的不是眼前的用户，而是未来的可能

#### 卖给你模型的人，也来抢你的用户

- **"模型即应用" 是否成立**是唯一关键问题。Manus 的"壳有壳的价值"曾给独立应用信心，但 2026 年 Claude Code、Codex 的快速发展让判断倒向另一端
- 布鲁金斯学会分析：模型能力趋同后，单卖 API 撑不起巨额训练投入，做应用成为模型公司回收利润的方式
- Anthropic 案例：Cursor 验证需求后推出 Claude Code 反超；与 Figma 合作的同时推出 Claude Design 进入其核心市场
- OpenAI：Deep Research 与搜索/研究工具竞争，ChatGPT Work、Codex 进入文档表格演示，ChatGPT Sites 进入应用生成部署
- 模型公司能提前看到下一代模型能力，还能从 API 调用里判断哪些场景更活跃——需求被创业公司验证后，模型公司直接做成产品
- 大厂办公 Agent 碾压：腾讯 Workbuddy、阿里千问办公、字节豆包办公，3-6 月流量新增 2 倍但三分之二流向大厂 3 款产品；Workbuddy 免费版每月积分成本约 2500 万（日活 100 万口径），拉新每 100 万用户最高投 1 亿
- 创业公司只能缩到大厂入口的一个插件位（"通用办公 Agent 像浏览器，插件是网页"）

#### 逃离竞争，也逃离了用户

- 以"模型公司不会做什么"为选方向起点（如画布交互避开对话入口），容易把交互做复杂、追小众需求，最后进入没有多少用户的位置
- Kuse 曾长时间打磨画布 PDF 阅读体验，后承认"可能根本没有多少人愿意在画布上读 PDF"；一年后归因于选方向时的"发心"——先想"躲避"而不是释放模型能力，路只会越走越窄
- Devv 2.0 教训：盯着竞品设计功能，做出的差异可能根本不是用户需求；产品从 0 到 1 先回答"谁在用、为什么用"
- 反面参照：Cursor/Claude Code 让模型直接理解代码库完成任务，而不是用新交互限制模型
- 新可能：在大厂主战场做开源产品（借 Claude Code 做设计类 Agent 的开源版，一周近 5 万 star，收入超过之前的工作流产品）

#### 往下游去：不卖产品，卖结果

- **OiiOii**：不再打补贴战，进入细分行业 + 后训练小模型解决具体场景（如日漫/日番风格 2D 转动画），交付内容和工作流而非工具；工具做 2 分钟成本 200 元的交付物，符合需求的视频可卖 1 万；AI 解决过去 To B 交付太重的问题（生产工具足够好用后需要的人极少）；已验证方案沉淀成 Skills
- **论文写作工具**：不再做新消费工具，转向 500 多万学生用户承接定制需求 + AI 培训（"一人公司"，线上陪跑数千元、线下课程一两万），卖"从学会工具到做出内容、赚到钱"的结果
- **Kuse（吴显昆）**：曾做企业"数字员工" Junior，因数据/权限/流程差异化难以标准化复制；改走与投资机构合作收购服务公司、用 AI 改造流程、持股分享利润（已收购一家公司）
- 这些路都没完全走通：交付业务要面对 To B 拓展客户、AI 培训缺规模化复制证据、收购整合可能失败；但至少"先活下来的可能性更高"

#### 往上游去：自己做模型

- Cursor、Krea、Captions、Perplexity、HeyGen、LiblibAI 都从应用进入模型层，沿已验证的编程、搜索、设计、图像、视频场景训练垂直模型
- **Cuflow（杨博麟）**：把课件转交互视频，公测数万注册、海外 2000 万次曝光；发现超一半用户上传企业培训/漫画/小说/商品页后停更，转训以代码为核心的实时交互视频模型
- 上游依赖的代价："应用公司某种程度上成了模型评测博主"，每次上游更新都要重测能力成本；有些更新直接抹掉几个月工程（如模型上下文变长后旧的长文档切分流程反而多余）
- 核心判断："我们永远只是一个租客"；绑定工作流、做强品牌渠道没有用到团队的长处（算法/训练人才）
- 转向模型层后：竞争更少（做实时交互视频的少）、有未充分验证的信息（代码生成视频成本低、可编辑可审计、天然支持交互协作）；转向 2-3 个月拿到 21 家企业客户合作意向
- 代价：25 人要搭 SFT/偏好优化/RL 后训练管线，处理奖励函数、容器化、GPU 调度；后续训练需数百张 GPU，融资主要用于训练资源；21 家客户还没多少真正付费
- 真正的优势不是做模型本身，而是**在场景和模型间持续互相强化**：先找到能持续产生数据的场景，再把场景理解通过后训练沉淀进模型

### YouMind：窄场景、评测资产与增长纪律

> 来源：[玉伯《在模型和大厂的窄缝里找创业的活路》](https://x.com/lifesinger/status/2108945321749549480)，2026-10-10。文章由 YouMind AI 根据播客《出海相对论》第 29 期改写，核心事实和判断主要来自创始人自述；定价、增长和产品效果未在本文外独立核验。

YouMind 的案例补充了上一节“AI 应用容易被上下游挤压”的另一面：应用公司先用足够具体的用户与工作流活下来，再把**什么是好结果**沉淀为评测资产，最后才可能把这套标准写进垂类模型。这里的“窄”不是单纯躲开模型公司，而是找到通用模型和大厂组织难以稳定服务的主观需求。

#### 从抽象愿景缩到同一用户身上的需求集合

- “纸和笔 3.0”太宽，无法直接定义首批用户和关键任务。团队后来收窄到内容学习者和创作者，并用“用户是需求的集合”解释二者可以出现在同一个人身上：消费内容时产生选题和表达冲动，创作过程中未采用的材料又回到学习。
- 早期 YouTube 插件提供了更具体的价值闭环：先概览视频、定位用户自己认为精彩的片段，再对不懂之处追问。它把被动线性观看改成主动选择，比“万能创作空间”更容易观察首次成功与留存理由。
- 选窄场景不能只从“模型或大厂不会做什么”倒推。那会把产品推向缺少真实用户的复杂交互。更可靠的判据是：特定人群是否反复完成同一高价值任务，团队是否比通用产品更懂其判断标准和工作流。

#### 应用层可积累的是上下文、评测标准与交互

作者把护城河分为三层：

| 层 | 能形成什么价值 | 边界 |
| --- | --- | --- |
| 用户私有数据与项目上下文 | 让生成连续理解产品、素材和过去选择；按项目分工作间比把所有历史塞进一个全局包袱更可控 | 数据可导出、可再次上传，本身未必形成强锁定 |
| 主观评测集 | 把“什么是好、什么是坏”从口头偏好变成可重复检查的样例和标准，用于调 prompt、选模型和回归验证 | 作者明确说仍在实验；若评测不来自真实 outcome，只会固化团队偏见 |
| 垂类模型 | 用评测与任务数据做后训练，让领域判断逐步进入模型 | 成本高，还需证明相对持续 prompt / retrieval 改进的增量与跨任务泛化 |

“用户能带走数据，带不走评测”是这篇访谈最有价值的判断。更精确地说，难复制的不是一份静态 test set，而是持续把用户选择、修改、接受和业务结果转成版本化评测的能力。评测只有和具体任务、目标人群、分布变化及真实 outcome 绑定，才可能成为产品资产。

交互也是应用层的工作。对不熟悉 prompt 的大众用户，空白输入框会把任务定义成本转嫁给用户；按钮、模板、项目空间和阶段性选择可以直接暴露可完成的任务。输入框更适合作为 GUI 无法覆盖时的兜底。UI 的价值不能只用“更漂亮”解释，它应降低首次成功时间，并让用户看懂当前状态、可选动作和结果差异。

#### 定价先算单位经济，再谈规模

文章给出的 YouMind 当时价格是 Starter 20 美元、Pro 40 美元、Max 100 美元，主推 40 美元并希望客单价向 50–60 美元移动；免费档因成本和低转化被弱化。这些是创始人自述的阶段策略，不是 AI 产品的通用最优价格。

可复用的纪律是：

$$
\text{收入}=\text{付费用户数}\times\text{客单价}
$$

还必须同时看：

$$
\text{贡献毛利}
=\text{收入}-\text{推理、存储、支付、投放和可归属服务成本}
$$

低价订阅需要更大规模，视频等高推理成本场景又可能“卖得越多亏得越多”。可缓存、输入短、同类请求复用高的品类更容易随规模改善成本；依赖第三方高价模型、每次请求都要完整生成的产品则需要更高客单价、限额或新的交付方式。ARR、活跃和注册数不能替代续费、毛利与 cohort 回收期。

#### 增长渠道服从产品载体和 PMF 阶段

YouMind 对海外增长的复盘可以整理成四步：

1. **先验证 PMF，再放大。**0.5 版已初步验证 PMF 后仍只慢慢试 SEO，作者认为错过了窗口；但“初步验证”应落到留存、付费、复购和目标用户口碑，不能只凭少量好评。
2. **Web 与移动端使用不同发现机制。**浏览器端的 SEO、Google Ads 经验不能直接迁移到移动端。文章给出的经验是：**移动端先靠社媒爆款验证自然传播，再在 PMF 成立后用 Meta 广告快速起量。**它是 YouMind 团队访问同行后的渠道判断，不是所有移动产品的固定公式。
3. **先修完整漏斗。**巴西投放无效最终被归因于支付链路；流量、激活、支付、本地币种和交付任一环节断裂，都会让获客渠道看似失效。
4. **增长经验需要交叉验证。**日本案例中，别人总结的速成步骤隐藏了五个月铺垫。团队此后会再找一个独立来源核对技巧。渠道打法要记录市场、时间、产品阶段和先决条件，避免复制幸存者叙事。

“快而不急”可操作化为：PMF 与单位经济成立后尽快扩大已验证渠道；本地支付、用户教育、内容供给和品牌信任只能按真实周期建设。速度来自缩短测量—决策—执行闭环，急躁则是跳过前提、照抄其他市场的结果。

#### 组织侧：Agent 扩大执行，主人承担结果

YouMind 把团队分成研发、设计、增长三组，用各工程师维护的领域 Agent 连接可行性分析、实现、review 和上线。最可复用的不是“每人都要做 Agent”的形式，而是两条责任边界：领域 Agent 随 owner 的岗位与知识更新；数据库修改、代码评审、合并和上线仍由人验收。文章把第二条价值观定为“责任”，强调 Agent 不理解公司级后果，owner 要对其动作负责。

这篇材料仍没有证明评测资产已经形成稳定护城河，也没有披露 cohort 留存、渠道回收期、毛利或后训练增量。适合保留为**产品策略与实验假设**：窄场景带来早期生存，版本化评测和真实反馈可能带来长期差异化，单位经济与渠道实验决定它能否成为生意。

### Top Lean AI 榜单：人均创收超 100 万美元的 AI 公司

> 来源：Henry Shi 维护的 "Top Lean AI" 榜单，收录人均创收超 100 万美元的 AI 公司。核心洞察：AI 时代的创业公司不再比拼人数，而是比拼人均创造价值的能力。

#### 代表性公司深度调研

##### HeyGen - AI 视频生成领域的领军者

**公司简介：**
- 创立时间：2023年
- 总部：美国/中国（曾在旧金山和深圳设有团队）
- 国内主体：诗云科技（已在2023年12月申请注销）
- 年营收：已突破 5,000 万美元

**核心产品与功能：**
1. **AI Video Generator** - 从文本、图片或音频创建完整的AI视频
   - Text to Video：从脚本创建完整AI视频，支持1080p或4K画质
   - Photo to Video：将静态图片转换为动态视频，支持AI唇形同步
   - Product Ads：产品广告生成，支持TikTok、Instagram、Amazon内容
   - UGC ads：创建病毒式反应视频和真实UGC内容

2. **AI Avatar Generator** - 生成逼真的AI数字人
   - Photo Avatar：从单张静态图片生成动态视频
   - Public Avatar：选择现成的高质量AI数字人
   - Digital Twin：拍摄短视频生成高度逼真的数字克隆

3. **AI Translator** - AI视频翻译
   - 支持175+语言和方言
   - 自然的唇形同步和字幕
   - 语音克隆技术，保持声音一致性

4. **AI Studio** - 基于文本的视频编辑器
   - 像写文档一样创建和编辑AI视频
   - 人类优先的叙事体验
   - 速度、质量和真实性之间无需妥协

**技术特点：**
- 集成世界最强大的AI模型：Sora、Veo、Kling（视频生成）、Flux（图像生成）、ElevenLabs（语音生成）
- 企业级安全和管理员控制
- 符合GDPR、SOC 2 TYPE II、CCPA、AI ACT、DPF等全球安全和合规标准

**客户案例：**
- Miro：视频制作速度提升10倍，视频创作量提升5倍
- 被100,000+团队使用

> 来源：https://www.heygen.com/

---

##### Manus（蝴蝶效应）- 被Meta收购的通用Agent新星

**公司简介：**
- 创立时间：未知
- 总部：新加坡（2025年6月从中国迁至新加坡）
- 收购时间：2025年底
- 收购方：Meta
- 收购金额：超过20亿美元
- 现状：2026年8月11日官宣恢复独立公司身份；Meta 收购被要求撤销后，腾讯/真格等老股东从 Meta 手中回购，具体股权与治理结构未完全落槌

**核心产品与功能：**
1. **Create slides** - 创建演示文稿
2. **Build website** - 构建网站
3. **Develop apps** - 开发应用
4. **AI design** - AI设计工具
5. **AI slides** - AI幻灯片工具（Nano Banana Pro Slides）
6. **Manus browser operator** - 浏览器操作器
7. **Wide Research** - 广泛研究功能
8. **Mail Manus** - 邮件功能
9. **Slack integration** - Slack集成

**技术特点：**
- Less structure, more intelligence（更少结构，更多智能）
- Web app、桌面应用、移动应用多端支持
- API开放平台

**发展历程：**
1. 2025年6月：将总部从中国迁至新加坡
2. 2025年底：官宣被Meta以20亿美元收购
3. 2026年1月：中国商务部开始评估调查；4月27日国家发改委外资安全审查要求相关方撤销已完成的收购
4. 2026年6月：Meta 开始将 Manus 与内部系统隔离、禁止内部项目继续使用并迁移已有项目；创始团队寻找外部资金准备回购
5. 2026年7月：腾讯、真格、HSG 等老股东讨论共同接回 Manus，腾讯可能成为第一大股东但仍保持少数股权
6. 2026年8月11日：Manus 官宣恢复独立公司身份；为满足特定地区监管要求，2025-12-29（Meta 宣布收购日）后产生的部分用户数据将于 8/23-24 删除

> 来源：https://manus.im/

**2026-08 复盘：独立了，但错过了 Agent 窗口期（虎嗅）**

- 价值不在模型壁垒：Manus 建立在 Claude、Qwen 和多种开源技术之上，真正的资产是产品定义、工程整合、交付效率和率先占住的用户心智。复制技术框架不难，复制 2025 年 3 月的心智很难——这正是独立后第一个难题。
- 组织脆弱性：肖弘拥有绝对话语权、内部缺乏明确决策机制，产品高度依赖首席科学家季逸超；进入 Meta 战略体系后，产品优先级不再由用户和创始人决定（曾被要求投入精力服务 Meta 自己的 Agent 方向）。收购带走的未必是代码，但一定包括公司的命运走向。
- 迁移不等于出海：从中国长成的公司整体拔出来栽进新加坡，必须切断人员、资本和组织关系，与 Day 1 全球化的 Genspark 难度完全不同；新加坡工签名额占用后长周期难释放、工程师补充无解，内部一度只能确定未来两周的规划。
- 独立 ≠ 重见天日：公告只给了“独立”一个答案，股权回购、价格谈判和治理结构并未全部落槌；八个月窗口里基础模型持续吞噬 Agent 能力、大厂把 Agent 装进自家产品、OpenClaw 用开源降低个人 Agent 门槛，Manus 错过的不只是时间。
- 对从业者的切点：应用层 Agent 公司的护城河是交付与心智而非代码；跨境资本、核心人才、IP 与中美科技竞争是组合型高风险变量；“世界不是线性外推”——成为博弈中的重要变量，不等于能决定自己的命运。

> 来源：https://mp.weixin.qq.com/s/rZkFfUJigPgps0egR8wDJg（虎嗅，2026-08-12）

---

##### Cursor（Anysphere）- 被 SpaceX 以 600 亿美元收购（2026-08 完成）

**交易事实（已用一手/监管口径核验）：**
- 2026-08-14 交割生效，全股票交易作价 600 亿美元，是史上最大创业公司收购案；依据监管文件（SEC Form 8-K），见 [Bloomberg](https://www.bloomberg.com/news/articles/2026-08-14/spacex-completes-its-60-billion-cursor-acquisition)、[Investing.com/Yahoo Finance](https://sg.finance.yahoo.com/news/spacex-completes-record-60-billion-131311785.html)
- 时间线：2026-02 SpaceX 吸收 xAI（含 X），组成 SpaceXAI；2026-04 与 Cursor 达成合作（SpaceX 支付 100 亿美元，Cursor 使用 Colossus 算力训练模型），协议内含以 600 亿美元整体收购的选择权；2026-06 正式宣布收购；2026-08-14 完成交割
- 官方口径：Cursor 并入 SpaceXAI 团队，参与开发 Grok、Grok Build、Grok Bot、Grok API 与 Cursor 本身；可用全球最大 GPU 集群，本周已随合作发布 Grok 4.6（[Cursor 官方博客](https://cursor.com/cn/blog/joining-spacex)、[Cursor X 官宣](https://x.com/cursor_ai/status/2088249881718919393)、[9to5Mac](https://9to5mac.com/2026/08/14/spacex-lands-deal-to-likely-purchase-claude-code-and-openai-codex-competitor/)）
- 规模：5 万+ 企业客户、64% 的 Fortune 500 使用其工具（公司口径，[Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/spacex-closes-60-billion-cursor-152850252.html)）

**行业判断：**
- 中立性终结的标志：Cursor 曾以「自由切换 Claude / GPT 等顶尖模型」的中立工具定位立足，并入 SpaceXAI 后模型、算力、品牌与路线都归 xAI 生态主导；官方口径仍保留 Cursor 产品线，但新智元转述 The Information 称公司将被拆解、品牌让位 Grok——品牌存续以官方口径为准，需继续观察
- 垂直整合闭环：X 文本数据 + Tesla 路测数据 + SpaceX 工程数据 + Cursor 编程数据 / 客户 / 工作流 + Colossus 算力，编程数据成为模型训练和 agent 产品的燃料
- 对独立 AI 应用公司：中立本身不是护城河；被巨头整体买走时，真正被定价的是客户工作流、数据、品牌心智与分发
- Grok Bot（2026-08 发布、与 Cursor 联合开发）是这套整合在 agent 产品上的落点，详见「Agent ToB&ToC 产品」的 Grok Bot 小节

> 来源：新智元报道（https://mp.weixin.qq.com/s/R1-pMzAcTSbPkw_FRBR33w）为线索；交易事实已用 Cursor 官方博客、监管文件报道交叉核验

---

##### PixVerse - AI视频生成领域的重要玩家

**公司简介：**
- 创立时间：未知
- 总部：中国
- 2025年总收入：超4000万美元
- 领域：视频生成

**公司愿景：**
- Frontier AI Research and Products that Redefine the Future of Video Intelligence（重新定义视频智能未来的前沿AI研究和产品）
- The next generation AI creative studio for everyone（面向所有人的下一代AI创意工作室）
- Shape your stories, share your magic, explore the unknown（塑造你的故事，分享你的魔力，探索未知）

> 来源：https://pixverse.ai/

---

##### Perplexity - AI搜索领域的标杆

**公司简介：**
- 创立时间：未知
- 总部：美国
- ARR：5000万+
- 领域：AI搜索

**行业地位：**
- AI搜索领域的标杆公司
- Top Lean AI榜单中AI Search分类的代表企业

> 来源：Top Lean AI榜单

---

#### 完整榜单详实整理（46家公司）

> 完整整理文档：`.trae/documents/Top-Lean-AI榜单完整整理.md`

**榜单概况：**
- **公司总数：** 46家
- **数据来源：** Henry Shi 维护的 "Top Lean AI" 榜单
- **核心洞察：** AI 时代的创业公司不再比拼人数，而是比拼人均创造价值的能力

**按人均创收排名 Top 10：**

1. **Telegram** - $33,333,333/人
   - 消息应用，迪拜，30人，年营收$10亿
   - 估值$300亿，人均估值$10亿

2. **Midjourney** - $12,500,000/人
   - 图像生成，旧金山，40人，年营收$5亿
   - 估值$100亿，人均估值$2.5亿

3. **SurgeAI** - $9,090,909/人
   - AI训练数据，旧金山，110人，年营收$10亿

4. **Anysphere (Cursor)** - $5,000,000/人
   - AI代码编辑器，旧金山，20人，年营收$1亿
   - 估值$26亿，人均估值$1.3亿

5. **OpenArt** - $3,500,000/人
   - AI图像和视频，旧金山，20人，年营收$7000万

6. **Base44** - $3,500,000/人
   - AI代码生成，特拉维夫，1人，年营收$350万
   - 估值$8000万，人均估值$8000万

7. **Cal AI** - $3,000,000/人
   - AI卡路里追踪，纽约，4人，年营收$1200万

8. **Mercor** - $2,500,000/人
   - 人才市场+数据标注，旧金山，30人，年营收$7500万
   - 估值$20亿，人均估值$6667万

9. **Chai Research** - $2,500,000/人
   - 社交AI平台，帕洛阿尔托，12人，年营收$3000万
   - 估值$4.5亿，人均估值$3750万

10. **Fal.ai** - $2,375,000/人
    - 生成媒体平台，旧金山，40人，年营收$9500万

**按业务领域分类：**

**1. AI 代码编辑器 / 代码生成（5家）**
- Anysphere (Cursor)、Base44、Stackblitz (Bolt.new)、Lovable

**2. AI 语音 / 文本转语音（4家）**
- Eleven Labs、Retell AI、OpenAudio、Vapi

**3. AI 视频生成（5家）**
- Fal.ai、Higgsfield、Arcads、AKOOL

**4. AI 图像生成（3家）**
- Midjourney、OpenArt、Creati

**5. AI 搜索 / Agent（3家）**
- Perplexity、Genspark、Telegram（消息应用）

**6. AI 内容创作 / 演示（3家）**
- Gamma、Stan、Icon

**7. AI 教育 / 学习（3家）**
- Solvely.ai、Praktika.ai、BoldVoice

**8. AI 营销 / 广告（3家）**
- Markable AI、Conversion、GrowthX

**9. AI 客户支持 / 工具（3家）**
- Chatbase、Jenni.ai、FyxerAI

**10. AI 法律 / 健康 / 金融（3家）**
- Develop Health、Haven、Pump.co

**11. AI 游戏 / 自动化 / 其他（4家）**
- Latitude、SubMagic、Gumloop、Jobright

**按地区分类：**
- **美国：** 37家（旧金山最多，纽约第二多）
- **欧洲：** 6家（巴黎3家，斯德哥尔摩、特拉维夫、伦敦各1家）
- **其他：** 3家（迪拜、温哥华、远程）

**核心洞察：**
1. **人均创收才是硬道理** - Top 10人均创收都超过$200万，最高的Telegram达到$3333万/人
2. **AI 原生公司的特点** - 小团队、高产出、聚焦垂直场景、技术驱动、全球化视野
3. **中国背景公司表现突出** - Manus（蝴蝶效应）被Meta以20亿美元收购、Genspark、OpenArt、PixVerse、Lovart、HeyGen等

> 完整详细数据请参考：`.trae/documents/Top-Lean-AI榜单完整整理.md`

---

**榜单分类：

**AI Search（AI 搜索）**
- **Perplexity**：ARR 5000 万+，AI 搜索领域的标杆公司
- **Genspark**：前小度 CEO 景鲲创立，ARR 5000 万

**AI Coding（AI 编程）**
- **Cursor**：ARR 5000 万+，AI 编程领域的领军者

**Content Creation（内容创作）**
- **Runway**：ARR 5000 万+，视频生成领域
- **HeyGen**：ARR 5000 万+，视频数字人生成
- **OpenArt**：Coco Mao 创立，20 人团队实现 ARR 7000 万
- **PixVerse**：2025 年总收入超 4000 万美元，视频生成领域
- **Lovart**：2025 年 10 月 ARR 突破 3000 万美元，视频生成领域

**Legal（法律 AI）**
- **Harvey**：ARR 5000 万+，法律 AI 领域

**General Agent（通用 Agent）**
- **Manus（蝴蝶效应）：2025 年底以超过 20 亿美元被 Meta 收购，通用 Agent 领域

**核心洞察**

1. **人均创收才是硬道理**：Top Lean AI 榜单的核心不是看总营收，而是看人均创造价值的能力。这反映了 AI 时代的创业公司不再比拼人数，而是比拼每个人能创造多少价值。

2. **AI 原生公司的特点**：
   - 小团队，高产出
   - 聚焦垂直场景
   - 技术驱动
   - 全球化视野

3. **中国背景公司的表现**：
   - Manus（蝴蝶效应）：25 年底以超过 20 亿美元被 Meta 收购，后遭外资安全审查撤销，26-08 老股东回购恢复独立
   - Genspark：前小度 CEO 景鲲创立，25 年 9 月 ARR 达 5000 万美元
   - OpenArt：Coco Mao 创立，20 人团队实现 7000 万美元 ARR
   - PixVerse 与 Lovart：PixVerse 25 年总收入超 4000 万美元；Lovart 10 月 ARR 突破 3000 万美元
   - HeyGen：年营收已突破 5,000 万美元，主打视频数字人生成

### 全球化与中美之间：三个 AI 创业团队的对比

这三个团队的境遇，折射了 23 年到 25 年间，AI 竞争已彻底成为大国博弈的核心一环。它不仅关乎算法与算力，更受到市场以外的诸多因素制约。

**HeyGen**
- 年营收已突破 5,000 万美元，主打视频数字人生成
- 创立之初，曾同时在旧金山和深圳设有团队，国内主体名为"诗云科技"
- 早在 23 年 12 月，诗云科技便已申请注销
- 这是一个在 AI 浪潮还未全面破圈时，就敏锐察觉风向并早早做出抉择的例子

**Manus**
- Manus 背后的"蝴蝶效应"公司在 25 年 6 月将总部迁至新加坡
- 从地理和市场角度看，这是一个相对中庸且稳妥的折中选择
- 25 年底官宣被 Meta 以 20 亿美元收购后，26 年 1 月中国商务部开始评估、26 年 4 月发改委要求撤销交易，26 年 8 月腾讯/真格等老股东回购后恢复独立

**MiroMind 中国研发团队**
- MiroMind 是陈天桥在受 DeepSeek 启发后，出资支持成立的 AI 团队
- 当时梁文锋向陈天桥推荐了代季峰作为研发负责人，代季峰曾长期在微软亚研院和商汤工作，后任教于清华大学电子工程系
- 26 年 1 月初，团队发布了首个主打深度研究（Deep Research）的 30B 小模型 MiroThinker 1.5
- 然而，发布不到半月，代季峰便确认离职
- 由于法律合规及地缘因素，陈天桥难以继续支持国内的这部分研发力量，原中国团队不得不突然寻求独立融资或新的发展空间

**深度思考**

这是所有创业者必须直面的现实：美国也有公司不要中国市场，比如 Anthropic。

回到那些希望基于全球顶尖模型开发应用的创业者，决策基点或许在于：

1. **核心驱动力**：全球最领先的模型在未来一段时间内将由谁主导？
2. **场景匹配度**：你服务的场景需要的是最尖端的技术探索，还是极致的性价比？
3. **发展策略**：是优先追求产品性能与规模、忍受长期亏损，还是寻求阶段性盈利以自保？

**超越国界的协作**

开源社区与全球研发共同体之间依然存在着超越国界的协作。人类最重要的技术进展，很难长期被限制在某个狭小范围内。当然，这个"长期"到底是多久，将直接决定一批公司的成败与生死。

### Kimi K2.5 大模型幕后：VLM 工程师的视角

> 来源：https://www.zhihu.com/question/1999487395494588876/answer/2000362433332660070?share_code=HGYNzglkEV8h&utm_psn=2000559952910099841
> 整理时间：2026-02-23
> 技术细节见：`Notes/AI-Algorithms.md` 「多模态大语言模型」section

**什么是 "Big Model Smell"？**

训了很久小模型的人第一次 babysit 大模型时的感想：大模型可以让人相信，只要训练过基础能力 a 和基础能力 b，那么除非 overfit，否则模型得到的一定不仅仅是 a + b，而是 a × b。

**产品视角总结**

- K2.5 肯定还有很多问题，很多问题团队知道，但还没有系统性解决那些、同时又让模型还保持这样聪明的办法
- 世界上不存在完美的东西
- 但 K2.5 是真的是一个不一样的东西
- 这真的只是一个非常小的起点
- 值得去掉 VL 两个字母，以后也不会再加回来了

### YC 2026 年春季押注的 10 个 AI 创业方向

> 来源：https://www.sohu.com/a/985131498_354973/
> 整理时间：2026-02-26

近日，硅谷知名创业孵化器 Y Combinator 发布了 2026 年春季创业赛道指南（RFS）。作为全球最具影响力的创业加速器，这一传统旨在让创业者窥见 YC 希望他们解决的下一代问题。

RFS 的传统可以追溯到 2008 年左右。每年 RFS 的变化都预示着风口，很多想法直接来自 YC 内部合伙人或创始人的一线观察。比如 2021 年全是 Web3 和远程协作，2023 年是生成式 AI。

2026 年的清单不仅反映了 YC 的投资兴趣，更揭示了他们对创业本质变革的预判：AI 已经跨越了加速现有工作流的阶段，开始转向重构整个系统。因此，YC 的目光已从传统软件扩展到金融、政府、工业、能源和体力劳动，这些曾被认为对风险投资来说太慢、监管太严或过于复杂的领域。

#### 1. 产品经理的 Cursor：AI 不再只是"搬砖"，而是开始"出谋划策"

YC 的出发点非常直白：AI 已经让编写代码变得异常简单，但代码从来不是构建人们想要的产品中最难的部分。

像 Cursor 和 Claude Code 这样的工具，在目标明确的情况下，能极大地提升构建软件的效率。但在现实的商业世界里，最难的其实不是怎么把东西造出来，而是搞清楚到底该造什么。很多公司折腾了半年，最后发现做出的功能根本没人用，这才是最大的浪费。

长期以来，决定做什么这件事一直高度依赖产品经理（PM）的大脑。PM 需要从成百上千小时的用户访谈录音、乱七八糟的后台数据和堆积如山的市场反馈中，像大海捞针一样找出用户的真实痛点。然后，他们得熬夜写出长达几十页的产品需求文档，再拆成一个个任务丢给程序员。

YC 认为，这种方式现在已经过时了。

他们提出要做一个"产品管理领域的 Cursor"。用户上传客户访谈记录和产品使用数据，问一个简单的问题，比如"我们下一步该建什么？"系统给出的不仅仅是一个头脑风暴，它会输出一个真实的功能大纲，并基于客户反馈清晰地解释为什么这个功能很重要。

更酷的是，它不只是提建议，还会直接给出全套方案：新的交互逻辑长啥样、后台数据库怎么改，甚至连任务单都给你拆好了，直接对接给写代码的 AI 机器人。它帮团队从低效率的文档工作中解脱出来，把精力放在真正的价值判断上。未来的竞争，不再是谁的代码写得快，而是谁能更精准地抓住用户的心。

#### 2. AI 原生对冲基金：让 AI 像巴菲特一样思考，像机器人一样执行

这件事的本质是把金融行业的"决策大脑"彻底换成 AI。

我们可以回顾一下历史：在 20 世纪 80 年代以前，买卖股票全靠基金经理看报纸、拍脑袋。后来，像文艺复兴科技、桥水基金这些巨头出现了，他们开始用计算机跑数学模型，靠强大的计算能力收割市场。在当时，这被视为奇技淫巧，而现在，这叫"量化交易"，已经是所有大基金的标配了。

但现在的量化基金有一个瓶颈：虽然电脑算得快，但点子还得由人来出。通常是人类研究员先发现一个市场规律，然后写成代码让电脑去执行。然而，人类的精力是有限的，能处理的信息量也有天花板。

"AI 原生对冲基金"想做的，是把发现规律和制定策略的过程也全权交给 AI。现在的顶级传统基金其实非常保守，机构内部不仅有老旧的交易系统，还有极其严苛的合规流程，甚至研究员想用个 ChatGPT 都要层层审批。

YC 认为，这种缺陷创造了机会。

AI 原生基金的本质是构建一个去中心化的智能体集群，使其从底层逻辑上完全替代人类研究员和交易员的职能。这些智能体能够实时、大规模地解析非结构化数据，如 10-K 文件、财报电话会议、监管备案及法律文件，并跨领域合成人类难以察觉的复杂投资策略。

这种模式追求的是由自主算法生成的超额收益，而非对人类已有策略的优化，其目标是建立具备完全自主进化能力的金融系统。

#### 3. AI 原生代办机构：把按人头计费变成按成品收费

传统咨询、设计及法律服务代理机构受限于"按人头计费"的商业模式，存在毛利低、扩张难、交付周期长等问题。因为它们本质上是在"卖命"。如果你想多赚一倍的钱，通常就得雇多一倍的人。因为人手有限，工作进度慢、毛利低，还得天天跟客户扯皮工时，这种商业模式极难做大。

AI 打破了这个等式。

YC 的见解是，与其卖软件给客户帮他们干活，不如你自己使用软件，直接把成品卖给客户，价格甚至可以提高 100 倍。

YC 举了几个具体的例子。一家设计公司可以在签署合同之前使用 AI 生成高质量的定制设计作品，使用成品而非方案演示来赢得交易；一家广告公司可以创作精美的视频广告，而无需实地拍摄的时间、成本或物流；一家律师事务所可以在几分钟内生成法律文件，而不是几周，从而压缩了曾经定义该行业的周期。

在每个案例中，业务结构都发生了变化。这些公司不再表现得像传统的代办机构。它们开始看起来像恰好销售服务的软件公司，拥有可重复的流程、AI 驱动的生产以及高得多的利润率。

这就是服务业的软件化。未来的代办机构不再需要整层楼的员工，而是由少数核心专家带着一群 AI 智能体在工作。它们的规模不再受限于员工人数，而是取决于 AI 的算力。这种公司将拥有与软件公司一样极高的利润率，并且能像滚雪球一样，迅速吞掉那些还在靠人工慢吞吞干活的传统市场。

#### 4. 稳定币金融服务：既要银行的稳又要比特币的快

过去，金融世界被划分为两个阵营：一边是传统的银行系统，虽然安全合规，但转账慢、手续费高、收益率低得可怜；另一边是加密货币世界，虽然收益高、速度快，但缺乏监管，普通人根本不敢碰。

而随着《GENIUS》和《CLARITY》等法案的落地，稳定币已具备在合规框架内运行的法律基础。稳定币既有比特币那种瞬间转账、全球无阻的超能力，又有像银行存款一样的价格稳定。

YC 认为这开启了一整类此前无法存在的金融服务。一方面，你拥有感觉安全但收益有限的受监管金融产品；另一方面，非受监管的加密产品承诺高回报但带有真实风险。稳定币现在坐在这两个世界之间，为结合两者优势的服务创造了空间。

这可能意味着建立在稳定币之上的生息账户、获取代币化的现实世界资产，或者是能够让资金跨越国界移动得更快、更便宜且不违反合规界限的基础设施。稳定币可以弥合差距，而不是强迫企业和个人在安全和机会之间做选择。

YC 相信下一波金融科技不会来自花哨的消费者 App，而将来自让资本更高效、合规且全球可达的沉静基础设施，以稳定币作为连接纽带。

#### 5. 政务 AI 化：终结纸质办公，让政府像互联网公司一样快

在第一波 AI 浪潮里，普通人和企业已经用上了各种 AI 工具，填表、写申请书的速度快得惊人。但尴尬的是，这些飞速生成的申请提交上去后，却掉进了政府办公楼的"黑洞"里：那里的工作人员可能还在手敲录入、打印纸张、盖章流转。一边是 AI 时代的极速，一边是 20 世纪的慢节奏，这种错位让政务窗口堆积如山。

"政务 AI 化"要做的，就是把这种不对称的效率补齐。如果构建得当，这些工具不仅能防止崩溃，还能让公共服务变得更具成本效益和响应力。

YC 指向了爱沙尼亚等地，作为数字政府可以运作的早期证据。但这些例子仍然是孤立的。机遇在于采用这种模式并将其扩展到仍依赖碎片化系统和手动工作流的司法管辖区。

YC 特别提到，这类创业是勇敢者的游戏。因为卖产品给政府极其困难，流程繁琐、周期长。但这个赛道有个巨大的诱惑：政府是一个超级大客户，而且一旦他们开始依赖你的系统，就绝对不会轻易更换，合同金额往往大得惊人，稳定性极强。

这就是数字政务的全球竞赛。谁能开发出让政府既觉得安全合规、又能极大提升办事效率的 AI 工具，谁就掌握了一门极其稳固、且利国利民的长期生意。

#### 6. 现代金属加工厂：给笨重的重工业装上"数字引擎"

这件事的本质是用互联网公司的效率去降维打击传统的金属加工厂。

很多人觉得美国工厂不行是因为工人工资太高，但其实更大的问题在于操作系统的落后。现在的美国金属加工厂，很多还在用几十年前的土办法管理：你想买一批铝材，居然要等半年（8 到 30 周）才能交货。这不是因为没活干，而是因为工厂的系统极其僵化。它们只管大批量生产，一旦你想改个规格或者插个单，整个系统就乱套了。

YC 认为，现在的软件和能源技术已经足够成熟，可以重新构思整个系统。

该方向主张通过 AI 驱动的生产调度规划、实时制造执行系统以及现代化的能源管理（如现场微网发电），重构整个加工厂的运营逻辑。

通过将资深操作员的隐性经验算法化，该模式能显著降低换产停机时间和物料浪费，在劳动力萎缩的背景下，实现高精度、短交期的本地化生产，将金属加工这一传统工业领域转型为由软件驱动的高利润制造业。

#### 7. 体力劳动的 AI 导航：给工人装上"技能插件"

在《黑客帝国》中，尼奥在脑后插上一根电缆，醒来后平静地说："我会功夫了。"YC 相信体力劳动正通过实时 AI 导航变得惊人地接近这种状态。

虽然大家都在担心 AI 会取代写代码或写文章的脑力劳动，但在修水管、修电机、做手术这些需要动手的领域，AI 目前还长不出真实的手脚。但这没关系，它可以借用人类的手，充当人类的实时场外指导。

比如，一个从未修过飞机的学徒，戴上智能眼镜，AI 就能通过摄像头同步看到他眼前的零件。AI 会直接在屏幕上圈出那个坏掉的螺丝，并在耳边低声说："用 3/8 英寸的扳手拧开它，往左转。"这意味着，原本需要几年培训才能上岗的高级技工活，现在普通人戴上设备就能干。

YC 解释了为什么这在现在突然可行。三股力量交汇了：首先，多模态模型跨越了可以可靠地感知现实环境并进行推理的门槛；其次，硬件已经大规模存在，智能手机、耳机和智能眼镜；第三，技能人才短缺已使其成为经济上的必然，而非新奇事物，这有潜力为数百万人创造更高薪的工作。

YC 相信，AI 最深远的经济影响可能不是来自取代工作，而是来自压缩物理世界的技能和培训周期，将劳动力短缺转化为机遇而非约束。

#### 8. 大空间模型：让 AI 拥有"空间感"

现在的 AI 就像一个博学但没出过门的盲人。它读过全世界的书，能跟你聊宇宙爆炸，但如果你让它在 3D 软件里把一个零件翻转 90 度并插进另一个槽位，它就容易抓瞎。

这是因为现在的 AI（比如 GPT）本质上是在玩文字接龙，它并不真正理解什么是长宽高，什么是重力，什么是物理遮挡。而大空间模型要做的，就是让 AI 真正拥有立体感和几何直觉。

这种模型不仅是描述世界，它们可以对世界进行推理。它们可以设计现实世界的物体，理解物理环境，并以今天系统根本无法做到的方式操纵空间关系。YC 明确了赌注：成功者不会只是建立另一个应用层，而是将定义下一代 AI 基础模型，规模堪比 OpenAI 或 Anthropic。

YC 相信 AI 的下一个真正飞跃不会来自更好的提示词或更大的语言模型，而将来自能够对物理世界本身进行推理系统，将空间、结构和几何变为原生智能，而非事后的补丁。

#### 9. 政府反欺诈基建：基于 AI 的大规模资产回收系统

政府是地球上最大的客户，每年支出数万亿美元。它也因欺诈损失了惊人的数额，光是美国的医保系统，每年因为虚假申报、乱收医药费而损失的钱就有几百亿。

追回这些钱最有效的工具之一已经存在：根据《虚假陈述法案》的"检举"条款，私人公民可以代表政府对欺诈公共计划的公司提起诉讼。如果案件成功，举报者将获得追回资金的一定比例。

YC 则认为，现在可以利用 AI 技术去帮国家讨债，然后按比例分提成。

"政府反欺诈基建"就是要用 AI 把这个过程缩短到几天。我们需要一个超级智能系统，能自动解析海量的烂账、追踪背后复杂的空壳公司关系，并直接输出一份严丝合缝的起诉书。只要你能帮政府把这些流失的万亿巨款追回来 10%，这不仅是一门极其赚钱的硬核生意，更是用技术手段在清理社会毒瘤。

但创始人背景至关重要。YC 明确表示，强大的团队应包含至少一位经历过这个问题的创始人，前 FCA 律师、合规负责人或审计师。

#### 10. 让 LLM 训练变简单：民主化模型开发

目前的模型训练流程虽然处于技术前沿，但其底层工具链却极其低效且不稳定。即便是资深的开发团队，在实际训练扩散模型或大语言模型时，仍需耗费大量精力去处理不兼容的 SDK、频繁宕机的 GPU 算力实例以及开源工具中隐藏的重大缺陷。这种高度碎片化且易出错的现状，极大地拉低了 AI 研发的效率。

这一方向的核心诉求是构建一套标准化的基础设施，将模型训练的复杂底层逻辑进行高度抽象。

具体而言，它需要解决三个核心层面的问题：首先，提供能够屏蔽底层硬件与环境配置复杂性的 API，让开发者只需关注模型本身；其次，建立能够高效管理、检索和可视化存储 PB 级训练数据的新型数据库；最后，打造专为机器学习研发设计的集成开发环境，以替代目前拼凑而成的通用软件工具。

随着行业趋势从"训练通用大模型"转向"垂直领域专用模型"的微调与精炼，模型开发的门槛必须大幅降低。这些工具将不仅是辅助插件，而是会进化为未来软件开发的底层基石。谁能率先交付稳定、简洁且高效的训练全链路产品，谁就能掌握 AI 原生应用时代的开发定义权。

### 模思智能：从回合制问答到情境交互

> 来源：曹玮钰／投中网，[《独家｜复旦邱锡鹏终于出山，又融10个亿》](https://mp.weixin.qq.com/s/Mx2vDlhOJYBbrAwya7_BXg)，2026-10-12。已读报道导言、四个访谈板块及结尾；下文的战略与商业闭环是邱锡鹏的自述，融资、经营表现及领先性没有独立核验。

模思的目标是让 AI 持续理解现实情境并自然交互。回合制问答等待用户说完再回答，现实交流还包含打断、改口、语调、环境声音和变化中的画面。**“支持多模态”描述输入输出范围；“情境智能”还要求判断正在发生什么、何时回应以及怎样回应。**语音是入口，最终服务还要结合视觉、生成、记忆和工具调用；这不是单一 TTS 产品的定位。

| 产品层 | 访谈中的安排 | 验证边界 |
| --- | --- | --- |
| 模型／API | 将音视频理解与生成模块化，供开发者和企业组合使用 | [官网](https://www.mosi.cn/)列出音频理解、TTS、转写、视觉理解与 MOVA；列出模块不证明完整交互闭环已经成立。 |
| MOSS Live | 向智能座舱、AI 硬件提供与环境交互的产品内核 | 2026-10-12 官网仍标注“敬请期待”；不能把研发方向当成已普遍交付的能力。 |
| MOSS Create | 通过语言和多模态交互表达创作意图，降低复杂画布／工作台的操作负担 | 访谈描述了创作入口与部分落地，未试用其完整工作流、效果或成本。 |
| 企业合作 | 用头部客户的真实场景迭代能力，小客户调用模型服务 | 合作、数据回流和商业效果均为访谈自述，未核验合同、收入或留存。 |

**已公开接口与系统愿景要分开。**[MOSS-VL-Realtime 官方文档](https://platform.mosi.cn/docs/models/moss-vl-realtime/)将 `moss-vl-realtime-1.0-2026-09-09` 标为 Beta：通过 WebSocket 持续接收 JPEG／PNG／WebP 帧与文本，输出增量文本，支持静默、打断和多段回答；不支持完整视频文件、音频输入或语音输出。它是持续视觉理解的一块组件，不能据此推断原生全双工音视频交互、长程记忆或机器人行动已经实现。

邱锡鹏提出的商业闭环是：**研究 → 模型 → 产品／服务 → 用户交互轨迹 → 模型改进**。他拒绝把模思定义为靠前沿人才与成果本身变现的 NeoLab：研究领先不自动产生用户粘性，要把能力包装成用户持续需要的服务。理解与生成同时投入，则基于共享数据加工、标注与工程基础、相互促进的判断；访谈没有给出数据配比、训练目标或消融，不能据此认定某种联合训练已被验证。

可复用的产品判断：分别检查输入是否持续、状态能否跨时刻维持、回应／打断是否得当、输出是否同步，以及交互轨迹能否形成可评估的改进。这里是依据访谈提出的检查框架，并非模思公布的完整架构。它与 [Personal Agent 的四类系统职责](./AI-Agent-Engineering.md#personal-agent四类系统职责与-session-边界)相接：情境更新与行为决策不能仅用聊天轮次代替。模型方向见 [原生多模态与情境交互](./AI-Algorithms.md#原生多模态与情境交互speechgptanygpt到模思)；创业时机与团队机制见 [非技术知识](./非技术知识.md#科研创业技术先机时机与商业闭环)。

### AI 视频工作流：生成、编辑与互动内容的边界

> 线索：[虎嗅黄青春频道：剪映 Hub / ICG Studio 报道](https://mp.weixin.qq.com/s/j4BKvstNrtAxT0aHE7HewQ)（2026-10-02）。二级来源，未独立试用；下文保留产品设计问题，不将发布会测算和作者判断当作已验证结果。

报道描述了将脚本、分镜、素材生成和多轨编辑接在同一工作台的方向。可验证的产品问题是：生成结果能否直接进入可编辑时间线，局部修改能否保留已有人工编辑，以及任务是否真正减少跨工具往返。效率数字要绑定素材、输出质量、人工介入和计费口径，不能仅比较演示用时。

互动内容还增加了三层约束：分支叙事与素材一致性；存档、分支树和分发入口；素材授权、计费与分成规则。分支数量取决于分叉、合流和深度，不能只用节点数乘选项数推算完整故事路径。创作工具可降低生产成本，是否形成完整消费体验仍需作品与用户反馈验证。

## Agent Sandbox 与运行环境（已迁移）

> 内容已迁至 [AI-Agent-Engineering.md - Agent Sandbox 与运行环境](./AI-Agent-Engineering.md#agent-sandbox-与运行环境)。

## ToC 产品

### 模型能力

![image-20241218105153242](./AI-Agent-Product&PE/image-20241218105153242.png)



### 产品架构

![business_arch](./AI-Agent-Product&PE/business_arch.webp)

* 实现 Copilot 的主流架构是 **多 Agent 架构**
  * 模仿人做事，将业务拆成工作流（workflow、SOP、pipeline）
  * 每个 Agent 负责一个工作流节点

### 手机 Agent：存量博弈与场景变迁

#### 手机助手（豆包）

* 定义：面向手机厂商的系统级服务，将豆包大模型深度融入手机操作系统，实现跨应用的自动化执行与自然语言交互。
* 关键能力
  * 系统级集成与唤醒：支持专属物理按键、语音唤醒；以悬浮窗/顶部状态区域呈现，不打断当前应用。
  * 屏幕理解与问答：对屏幕内容进行理解，支持"屏幕问答""屏幕记忆"。
  * 直接操控手机：系统交互与跨应用任务自动执行（如下载、批量处理、跨APP跳转与表单操作）。
  * 后台执行：任务在后台持续运行，状态吸附于顶部区域，用户可继续使用手机。
* 产品定位：在豆包 App 基础上与手机厂商 OS 层对接，获得厂商授权以实现系统交互与控制能力。
* 参考
  * 说明与定位：http://m.toutiao.com/group/7579935469794886187/
  * 实测体验1：http://m.toutiao.com/group/7578806856575910435/
  * 实测体验2：http://m.toutiao.com/group/7578873886368924201/

#### 其他手机 Agent

* 字节跳动：豆包手机预览版（自动回微信、比价点外卖等，后被封禁）
* OpenClaw：与移动端打通，手机上发送指令驱动云端任务
* 阿里：通义千问 App，主打全场景生活助手

**OS/GUI Agent 研究**：OSCAR（ICLR 2025）将 agent 操作建模为状态机，基于 screen observation 做 state-aware reasoning 与 task-driven re-planning，GAIA Level 3 成功率 13.5%；ScaleCUA（ICLR 2026）构建覆盖 6 平台的跨平台 CUA 数据。详见 [AI-Applied-Algorithms.md - Computer Use Agent](./AI-Applied-Algorithms.md)

### OpenCode (Coding Agent)

* **Link**: [opencode.ai](https://opencode.ai/) | [GitHub](https://github.com/sst/opencode)
* **定位**: 开源 AI 编程 Agent，支持 Terminal, IDE, Desktop 多端。
* **核心数据**: 95k+ Stars (SST生态), 2.5M+ developers。
* **技术与产品特性**:
  * **LSP Integration**: 内置 LSP (Language Server Protocol) 支持，自动加载正确的语言服务，像 IDE 一样理解代码结构和上下文。
  * **Privacy First**: 隐私优先设计，不存储代码和上下文数据，适合企业环境。
  * **Model Agnostic**:
    * 支持 75+ LLM providers (via Models.dev)，包括 Claude, GPT, Gemini 等。
    * **BYO Keys/Account**: 支持接入 GitHub Copilot, ChatGPT Plus/Pro 账号。
    * 支持本地模型。
  * **Multi-session**: 支持并行多 Agent 会话，同时处理多个任务。
  * **Zen**: 提供经过 Coding 场景测评和优化的模型集合 (Validated models)。

### OpenClaw (Personal Assistant)

* **Link**: [GitHub](https://github.com/openclaw/openclaw) | [Website](https://openclaw.ai) | [Docs](https://docs.openclaw.ai)
* **参考文章**: [飞书聊天直接生视频！OpenClaw × Seedance Skill王炸组合](https://mp.weixin.qq.com/s/Mkbbqdvxh-95pVlnLv9Wig)
* **定位**: Local-first 个人 AI 助手，聚合多渠道 (Omni-channel)。
* **核心特性**:
  * **Multi-channel Inbox**: 统一管理 WhatsApp, Telegram, Slack, Discord, Google Chat, Signal, iMessage, Microsoft Teams, Matrix, Zalo, WebChat 等消息渠道。
  * **Local-first Gateway**: 控制平面运行在本地，确保数据隐私。
  * **Capabilities**:
    * **Voice**: 支持语音唤醒和实时对话 (Voice Wake + Talk Mode)。
    * **Canvas**: 支持 Live Canvas 可视化交互 (A2UI)。
    * **Multi-agent Routing**: 支持将不同渠道或任务路由给不同的 Agent 处理（workspaces + per-agent sessions）。
  * **长时间任务管理**:
    * **后台运行模式 (`background: true`)**: 对于耗时操作（如下载大模型、安装依赖、执行长时间脚本），支持后台模式运行，不阻塞用户对话
      - **配置粒度**: 每次工具调用（tool call）级别配置
      - **参数**: `background: true`（布尔值）
      - **效果**: 工具在后台执行，立即返回会话ID（sessionId），用户可随时查询进度或发送新消息
    * **进度定期报告**: 主动、定期（每10分钟）检查长时间任务进度，并向用户报告
      - **配置粒度**: 可通过规则配置报告频率
      - **默认**: 每10分钟一次
      - **进度报告内容**: 包含百分比、预估剩余时间
    * **用户消息优先**: 无论正在执行什么任务，收到用户新消息时立即回复，绝对不让任务阻塞对话
      - **优先级**: 用户消息 &gt; 后台任务进度报告 &gt; 后台任务执行
    * **后台任务管理**:
      - **会话ID**: 每个后台任务分配唯一的 sessionId
      - **操作**: 可查询（poll）、获取日志（log）、终止（kill）后台任务
      - **工具**: `process` 工具，支持 `list/poll/log/write/kill` 等操作

#### 定时任务管理 (Cron)

OpenClaw 提供完整的定时任务管理功能，通过 Gateway 调度器实现自动化任务执行。

**核心命令**:
- `openclaw cron list`: 列出所有 cron job
- `openclaw cron add`: 添加 cron job
- `openclaw cron rm`: 移除 cron job
- `openclaw cron edit`: 编辑 cron job
- `openclaw cron enable/disable`: 启用/禁用 cron job
- `openclaw cron run`: 立即运行 cron job（调试）
- `openclaw cron runs`: 查看 cron 运行历史
- `openclaw cron status`: 查看 cron 调度器状态

**常用参数**:
- `--name <name>`: 任务名称
- `--description <text>`: 任务描述
- `--cron <expr>`: cron 表达式（5字段或6字段带秒）
- `--system-event <text>`: 系统事件 payload（主会话）
- `--message <text>`: Agent 消息 payload
- `--agent <id>`: Agent ID
- `--every <duration>`: 每隔一段时间运行（如 `10m`、`1h`）
- `--at <when>`: 运行一次（ISO时间或+duration，如 `20m`）
- `--tz <iana>`: cron 表达式的时区
- `--announce`: 向聊天宣布摘要（subagent风格）
- `--session <target>`: 会话目标（main|isolated）

**使用示例**:

1. **每小时推进todo**:
```bash
openclaw cron add --name "推进todo" --description "每小时推进todo" --cron "0 * * * *" --system-event "推进todo"
```

2. **每天晚上6点监控博主**:
```bash
openclaw cron add --name "博主监控" --description "每天晚上6点监控博主更新" --cron "0 18 * * *" --system-event "Read HEARTBEAT.md if it exists (workspace context). Follow it strictly. Do not infer or repeat old tasks from prior chats. If nothing needs attention, reply HEARTBEAT_OK."
```

3. **每隔10分钟运行一次**:
```bash
openclaw cron add --name "定期检查" --description "每隔10分钟检查" --every "10m" --system-event "检查状态"
```

4. **20分钟后运行一次**:
```bash
openclaw cron add --name "一次性任务" --description "20分钟后运行" --at "+20m" --message "执行这个任务"
```

**迁移经验沉淀**:
> 来源：2026年3月27日 OpenClaw Cron 使用经验

1. **授权问题解决**:
   - 问题：首次使用 `openclaw cron` 时遇到 "gateway closed (1008): unauthorized" 错误
   - 解决：运行 `openclaw gateway install --force` + `openclaw gateway restart`
   - 注意：如果此方法失败，可以先使用系统 crontab 作为临时方案

2. **系统 crontab vs OpenClaw cron**:
   - **系统 crontab**: 简单、稳定、不依赖 OpenClaw gateway，但需要手动管理，通知需要通过其他方式
   - **OpenClaw cron**: 集成度高，可以直接通过 OpenClaw 发送通知，但需要解决授权问题
   - **推荐**: 优先使用 OpenClaw cron，因为集成度更高

3. **从系统 crontab 迁移到 OpenClaw cron**:
   - 步骤1：验证 OpenClaw cron 是否可用（解决授权问题）
   - 步骤2：使用 `openclaw cron add` 创建对应的 OpenClaw cron job
   - 步骤3：从系统 crontab 中移除旧任务（`(crontab -l | grep -v "要移除的任务") | crontab -`）
   - 步骤4：使用 `openclaw cron list` 验证新任务已创建

4. **Cron 表达式语法**:
   - 标准5字段：`分 时 日 月 周`
   - 示例：
     - `0 * * * *`: 每小时整点
     - `0 18 * * *`: 每天18:00
     - `*/10 * * * *`: 每10分钟
   - 时区：使用 `--tz` 参数指定时区（如 `Asia/Shanghai`）

5. **Payload 类型**:
   - `--system-event`: 发送系统事件到主会话（适合心跳检查、状态检查）
   - `--message`: 发送 Agent 消息（适合需要 Agent 执行具体任务）
   - 选择：如果只是触发检查流程，用 `--system-event`；如果需要 Agent 做具体事情，用 `--message`

#### OpenClaw 成本与可观测性：APMPlus + diagnostics-otel

> 来源：[你的 OpenClaw 也在偷偷烧钱吗？用 APMPlus 把成本看明白](https://mp.weixin.qq.com/s/5mDV8zscDaDG2myk6XnxcA)，火山引擎 Agent 社区，2026-02-26

这篇的价值不在 APMPlus 本身，而在它把 long-running agent 的“成本黑盒”拆成了可观测指标。典型风险是心跳检查、上下文累积、多步推理等后台机制反复发送大上下文，闲置状态也可能持续烧 token。

OpenClaw 已内置 `diagnostics-otel` 插件，可通过 OpenTelemetry 上报运行时事件到 APMPlus。值得沉淀的指标分四类：

- 模型成本：`openclaw.tokens`、`openclaw.cost.usd`、`openclaw.context.tokens`、`openclaw.run.duration_ms`。
- Webhook 集成：`openclaw.webhook.received`、`openclaw.webhook.error`、`openclaw.webhook.duration_ms`。
- 队列健康：`openclaw.message.queued`、`openclaw.message.processed`、`openclaw.queue.depth`、`openclaw.queue.wait_ms`、`openclaw.queue.lane.enqueue/dequeue`。
- 会话健康：`openclaw.session.state`、`openclaw.session.stuck`、`openclaw.session.stuck_age_ms`、`openclaw.run.attempt`。

对 Agent Harness / Agent infra 的启发：不要只记录 task success/fail。一个可长期运行的 agent runtime 至少要同时记录 `cost`、`context_size`、`queue_wait`、`stuck_age`、`retry_count`、`tool/webhook_error`，否则很难判断“能力变强”是不是靠不可接受的 token 成本和卡死风险换来的。

#### 架构设计

```
WhatsApp / Telegram / Slack / Discord / ...
               │
               ▼
┌───────────────────────────────┐
│            Gateway            │
│       (control plane)         │
│     ws://127.0.0.1:18789      │
└──────────────┬────────────────┘
               │
               ├─ Pi agent (RPC)
               ├─ CLI (openclaw …)
               ├─ WebChat UI
               ├─ macOS app
               └─ iOS / Android nodes
```

#### 核心子系统

* **Gateway WebSocket 网络**: 单一 WS 控制平面，用于客户端、工具和事件
* **Tailscale 暴露**: 为 Gateway 仪表板和 WS 提供 Serve（仅 tailnet）或 Funnel（公开）
* **浏览器控制**: openclaw 管理的 Chrome/Chromium，带 CDP 控制
* **Canvas + A2UI**: Agent 驱动的可视化工作区
* **Voice Wake + Talk Mode**: 始终在线的语音和持续对话
* **Nodes**: Canvas、相机快照/剪辑、屏幕录制、位置获取、通知

#### 安装与使用

**运行要求**: Node ≥22

```bash
npm install -g openclaw@latest
openclaw onboard --install-daemon  # 向导式安装，包含后台守护进程
openclaw gateway --port 18789 --verbose  # 启动网关
```

**核心命令**:
- `openclaw onboard`: 向导式设置（推荐）
- `openclaw gateway`: 启动网关服务
- `openclaw agent --message "..."`: 直接与 Agent 对话
- `openclaw message send --to ... --message ...`: 向指定渠道发送消息
- `openclaw doctor`: 健康检查与配置修复

#### 技能系统 (Skills)

OpenClaw 支持三种类型的技能：
1. **内置技能 (Bundled)**: 随 OpenClaw 一起打包
2. **托管技能 (Managed)**: 从 ClawHub 安装
3. **工作区技能 (Workspace)**: 用户自定义技能

技能安装位置: `~/.openclaw/workspace/skills/<skill>/`

##### 百度千帆官方 OpenClaw Skills

> 参考来源：[如何在OpenClaw调用官方工具 - 百度千帆·大模型服务及Agent开发平台](https://cloud.baidu.com/doc/qianfan/s/Mmlda41a2)

百度智能云千帆平台已将百度百科、百度搜索、百度学术检索、深度研究、智能PPT生成及视频AI笔记等能力转为 Skills 上架 ClawHub，可便捷的在 OpenClaw 中使用。

**千帆官方 Skills 列表**：

| Skill slug | Skill name | Skill 地址 | Skill描述 |
|-----------|------------|------------|-----------|
| baidu-baike-search | baidu baike search | [ClawHub](https://clawhub.ai/ide-rea/baidu-baike-data) | 百度百科千万级词条库，支持人物、事物、事件、地理、概念等全品类检索，返回结构化词条信息。为你的 Agent 提供权威中文知识底座，适用于智能问答、知识增强、内容创作等场景。 |
| ai-ppt-generator | AI PPT generator | [ClawHub](https://clawhub.ai/ide-rea/ai-ppt-generator) | 指令智能PPT生成，通过提出的问题或者观点，一键生成一个PPT文件 |
| baidu-scholar-search-skill | baidu scholar search | [ClawHub](https://clawhub.ai/ide-rea/baidu-scholar-search-skill) | 百度学术千万级论文索引库，支持按关键词、作者、期刊精准检索中英文学术论文，快速获取摘要、引用及全文链接 |
| ai-notes-ofvideo | AI Notes of the Video | [ClawHub](https://clawhub.ai/ide-rea/ai-notes-ofvideo) | 基于百度文库视频解析能力，自动提取视频核心内容并生成结构化AI笔记，支持会议录屏、在线课程、直播回放等场景，几分钟看完一小时视频。 |
| ai-picture-book | Ai Picture Book | [ClawHub](https://clawhub.ai/ide-rea/ai-picture-book) | 输入故事主题或剧情大纲，自动生成配图绘本，支持静态图文与动态视频两种模式 |
| baidu-search | Baidu Search | [ClawHub](https://clawhub.ai/ide-rea/baidu-search) | 百度实时搜索引擎，支持网页、资讯、视频、图片等全类型内容检索，为 Agent 提供时效性最强的中文互联网信息源，确保回答始终基于最新事实。 |
| deepresearch-conversation | A Conversation of deepresearch | [ClawHub](https://clawhub.ai/ide-rea/deepresearch-conversation) | 针对复杂话题发起多轮深度对话，逐步引导用户厘清需求、拆解问题，最终生成一份结构化研究报告。适用于行业分析、竞品调研、选题论证等需要深度思考的场景。 |

**Skills 安装步骤**：
1. 安装 ClawHub 工具：`npm i -g clawhub` 或 `pnpm add -g clawhub`
2. 用 GitHub 账号登录 ClawHub：`clawhub login`
3. 搜索 ClawHub 仓库已经存在的 Skills ，并安装：`clawhub search "baidu-search"` + `clawhub install baidu-search`
4. 配置 Skills：在 `~/.openclaw/openclaw.json` 配置文件中修改 Skills 的配置，启用 skill 并配置 API key
5. 完成配置后重启 openclaw gateway：`pnpm openclaw gateway restart`

**Skills 安装目录**：
- 全局 Skills 存放目录：`~/.openclaw/skills/`
- 当前工作空间下的 Skills：`~/.openclaw/workspace/skills/`

##### Seedance Video Generation Skill

* **Link**: [ClawHub](https://clawhub.ai/JackyCSer/seedance-video-generation)
* **功能**: 文生视频、图生视频（支持首帧、首尾帧、参考图 1-4 张）
* **支持模型**:

| 模型 | Model ID | 能力 |
|------|----------|------|
| Seedance 1.5 Pro | `doubao-seedance-1-5-pro-251215` | Text-to-video, Image-to-video (首帧、首尾帧), 音频支持, Draft mode |
| Seedance 1.0 Pro | `doubao-seedance-1-0-pro-250428` | Text-to-video, Image-to-video (首帧、首尾帧) |
| Seedance 1.0 Pro Fast | `doubao-seedance-1-0-pro-fast-250528` | Text-to-video, Image-to-video (仅首帧) |
| Seedance 1.0 Lite T2V | `doubao-seedance-1-0-lite-t2v-250219` | 仅 Text-to-video |
| Seedance 1.0 Lite I2V | `doubao-seedance-1-0-lite-i2v-250219` | Image-to-video (首帧、首尾帧、参考图 1-4) |

* **默认模型**: `doubao-seedance-1-5-pro-251215`（最新，支持音频）
* **切换模型**: 直接在对话中跟 OpenClaw 说即可
* **Seedance 2.0**: 火山引擎 GA 后支持，当前可在火山方舟体验中心测试

##### 安装 Seedance Skill

**前置条件**: 安装 ClawHub skill

**方式 1**: 通过 OpenClaw Web 控制台点击安装（推荐）
**方式 2**: 通过聊天安装
  ```
  帮我通过clawhub安装一下这个skill：https://clawhub.ai/JackyCSer/seedance-video-generation
  ```
**方式 3**: 下载 zip 包放到本地 skill 目录
  - 下载地址: https://clawhub.ai/JackyCSer/seedance-video-generation
  - 本地目录: `~/.openclaw/skills/`

安装完成后在 `http://127.0.0.1:18789/skills` 可查看。

##### 使用示例

- 文生视频: "帮我生成给航天飞船启动的视频，15s左右"
- 图生视频（首帧）: "基于这张参考图生成一段15s左右的主角在雨中穿过不同街区的电影镜头"
- 图生视频（多张参考图）: "我给你发了四张照片，分别是春夏秋冬。请帮我使用 SeeDance Skill 帮我生成一个视频，体验出春夏秋冬的变化，并且非常适合在抖音上发布"
- 古诗场景: "生成一个15s左右的视频，内容是一首古诗：枯藤老树昏鸦，小桥流水人家，古道西风瘦马。夕阳西下，断肠人在天涯"

#### 记忆系统设计

OpenClaw 的记忆系统是其核心亮点之一：

* **上下文与记忆的区别**：
  - **上下文**：包括静态+条件化系统提示词、AGENTS.md/SOUL.md 项目上下文、过往对话历史、当前消息
  - **记忆**：自动写入 daily logs 以 md 格式存储，人类可手动维护并提炼长期原则

* **记忆管理方式**：
  - AI 自动写 daily logs 并以 md 格式存储
  - 人类可手动维护，提炼长期原则
  - 让 AI 记忆变得可控、透明且高效

* **相关开源项目**：memsearch（抽离 OpenClaw 记忆系统核心设计，让任何 Agent 都能加上持久、透明、可控的记忆）

#### 安全模型

* **默认行为**: 工具在主机上运行，主要会话有完全访问权限
* **群组/渠道安全**: 设置 `agents.defaults.sandbox.mode: "non-main"` 可在 Docker 沙箱中运行非主会话
* **DM 配对策略**: 未知发送者会收到配对码，需通过 `openclaw pairing approve` 批准
* **Tailscale 安全**: Funnel 需要设置 `gateway.auth.mode: "password"`

#### 实际部署案例

**火山引擎一键部署**:
> 参考来源: 火山引擎OpenClaw预集成部署方案（2026-02）
- 支持飞书机器人集成
- 一键部署到 ECS
- 支持 Coding Plan API 集成
- 配置脚本:
  ```bash
  curl -fsSL https://openclaw.tos-cn-beijing.volces.com/setup.sh | bash -s -- \
      --ark-coding-plan "true" \
      --ark-api-key "your-api-key" \
      --ark-model-id "doubao-seed-code" \
      --feishu-app-id "your-feishu-app-id" \
      --feishu-app-secret "your-feishu-app-secret"
  ```

##### 火山引擎方案优势

* **适配节奏快**: 2026年2月2日后购买的服务器已支持最新版OpenClaw部署
* **飞书深度协同**: 部署模板中预集成了飞书AI助手方案，无需额外复杂配置就能实现飞书接入
* **安全保障**: 火山引擎提供三层纵深安全防护方案
  - 平台安全：访问控制、指令过滤、执行沙箱、技能准入扫描
  - AI助手安全：防范提示词注入、高危操作、敏感信息泄露
  - 供应链安全：Skills深度安全检测
* **部署便捷**: 实测部署耗时约15-25分钟，提供视频教程和数据迁移指南
* **零代码飞书配置**: 访问OpenClaw WebChat页面，输入"帮我接飞书"即可按AI指引完成配置

##### 云上OpenClaw的5种正确打开方式

> 参考来源：[云上OpenClaw的5种正确打开方式，光联网做日报就落后N个版本了](https://mp.weixin.qq.com/s/SsUraSHs8u8jUYbS3sGkDA)

**核心洞察**：光联网做日报就落后了，云上OpenClaw有更高级的打开方式。

**背景与痛点**：
- **本地版OpenClaw**：可以用自己的浏览器、所有账号，但存在安全风险
- **云上OpenClaw**：安全，但很多人装完后除了联网做日报，不知道还能干嘛
- **百度搜索和云的O计划**：提供云端OpenClaw的一键部署方案

**百度云端OpenClaw部署**：
- **配置**：2核4G4M，首月0.01元（"OpenClaw拼好饭版"）
- **部署过程**：非常小白友好，只需选OpenClaw应用镜像，选香港地区
- **平台配置**：所有需要配置的服务都固定在一个页面里
  - **模型**：ERNIE、DeepSeek、Qwen
  - **消息平台**：飞书、企微、钉钉、QQ
  - **Skills**：默认是搜索，后面在openclaw对话界面上可以自由添加Skills

**云上OpenClaw的5种正确打开方式**：
1. **多渠道聚合助手**：统一管理 WhatsApp、Telegram、Slack、Discord、飞书等多个消息渠道，不用在不同App之间切换
2. **长时间任务后台执行**：对于下载大模型、安装依赖、执行长时间脚本等耗时操作，使用后台模式运行，不阻塞对话
3. **技能生态系统**：从 ClawHub 安装各种技能（视频生成、PDF解析、语音转文字等），扩展OpenClaw的能力
4. **多Agent路由**：将不同渠道或任务路由给不同的Agent处理，实现专业化分工
5. **Canvas可视化交互**：使用Live Canvas进行可视化交互，支持A2UI（Agent to UI）模式

**进阶玩法**：
- **语音唤醒 + 实时对话**：始终在线的语音和持续对话
- **浏览器控制**：管理Chrome/Chromium，带CDP控制
- **Nodes能力**：Canvas、相机快照/剪辑、屏幕录制、位置获取、通知

##### 火山引擎部署详细教程

> 参考来源：[快速部署OpenClaw（原Moltbot），集成飞书AI助手](https://www.volcengine.com/docs/6396/2189942?lang=zh)

**版本说明**：
- 2026年02月02日21:08前购买：使用Moltbot标签对应的配置命令
- 2026年02月02日21:08后购买：使用OpenClaw标签对应的配置命令

**地域支持**：
- 暂仅支持华南1（广州）、华北2（北京）、华东2（上海）及亚太东南（雅加达）

**部署步骤**：

1. **创建ECS服务器**
   - 登录云服务器控制台
   - 应用模板选择「OpenClaw（Moltbot）」
   - 实例规格：2 vCPU、2 GiB内存及以上
   - 配置登录密码
   - 安全防护：推荐启用AI助手安全功能（防范提示词注入、敏感信息泄露、高危操作）

2. **两个场景选择**：
   - **场景一（新用户）**：购买后配置模型并集成飞书应用
     - 开通火山方舟大模型服务
     - 创建飞书企业应用
     - 在实例内完成OpenClaw与飞书集成
   - **场景二（已有资源）**：购买时配置模型并集成飞书应用
     - 已开通火山方舟大模型服务且已创建飞书企业应用
     - 购买实例时通过"高级配置"快速配置方舟模型与飞书企业应用信息

3. **多模态能力**（可选）：
   - 如需使用原生支持生图、生视频的多模态能力，请选择以下模型：
     - doubao-seedream-4-5 (251128)
     - doubao-seedance-1-5-pro (251215)

##### 火山引擎服务状态检查

**查看OpenClaw服务状态**：
```bash
systemctl --user status openclaw-gateway.service
```

**查看更完整的日志**：
```bash
# 查看完整日志（包含历史）
journalctl --user -u openclaw-gateway.service

# 实时跟踪日志
journalctl --user -u openclaw-gateway.service -f

# 查看最近N行日志
journalctl --user -u openclaw-gateway.service -n 100
```

**验证部署状态**：
- 服务状态应为 `Active: active (running)`
- WebSocket客户端应正常启动
- 如有飞书集成，应看到 `[feishu] feishu[default]: WebSocket client started` 日志

##### 飞书用户配对

**问题现象**：首次给飞书bot发消息，会收到：
```
OpenClaw: access not configured.
Your Feishu user id: ou_xxxxxxxx
Pairing code: XXXXXXXX
Ask the bot owner to approve with:
openclaw pairing approve feishu XXXXXXXX
```

**解决步骤**：
1. 登录火山引擎服务器
2. 执行配对批准命令：
   ```bash
   openclaw pairing approve feishu <配对码>
   ```
3. 配对成功后即可正常对话

##### 安全方案详情

火山引擎为OpenClaw提供以下安全保障：
- **入口层**: 默认仅绑定本地端口，减少公网暴露面，强制token/密码认证及网关鉴权
- **决策层**: 镜像预置提示词加固策略，自动识别并过滤恶意注入指令
- **执行层**: 沙箱隔离环境，防止系统破坏
- **准入层**: Skills安全扫描，避免供应链攻击

#### 飞书机器人配置步骤

1. 在飞书开放平台创建企业自建应用，添加机器人能力
   - 登录飞书账号，进入开发者后台"创建企业自建应用"
   - 选择"按能力添加" -> 添加机器人
2. 配置权限（消息读取、飞书文档读写等）
   - 在左侧目录树中找到：开发配置 -> 权限管理
   - 选择"批量导入/导出权限"，复制以下 JSON 代码进行权限导入：
     ```json
     {
       "scopes": {
         "tenant": [
           "docs:document.content:read",
           "docs:document.media:upload",
           "docs:document.subscription",
           "docs:document.subscription:read",
           "docs:permission.member:auth",
           "docs:permission.member:create",
           "docs:permission.member:delete",
           "docs:permission.member:retrieve",
           "docs:permission.member:transfer",
           "docs:permission.member:update",
           "docs:permission.setting:read",
           "docs:permission.setting:readonly",
           "docs:permission.setting:write_only",
           "docx:document.block:convert",
           "docx:document:create",
           "docx:document:readonly",
           "docx:document:write_only",
           "im:chat:read",
           "im:chat:update",
           "im:message.group_at_msg:readonly",
           "im:message.p2p_msg:readonly",
           "im:message.pins:read",
           "im:message.pins:write_only",
           "im:message.reactions:read",
           "im:message.reactions:write_only",
           "im:message:readonly",
           "im:message:recall",
           "im:message:send_as_bot",
           "im:message:send_multi_users",
           "im:message:send_sys_msg",
           "im:message:update",
           "im:resource"
         ],
         "user": [
           "contact:contact.base:readonly",
           "contact:user.employee_id:readonly",
           "docx:document.block:convert",
           "docx:document:create",
           "docx:document:readonly",
           "docx:document:write_only"
         ]
       }
     }
     ```
   - 确认权限并申请开通
   - 后续可在"开通权限"中为机器人开通更多权限
3. 配置事件与回调（使用长连接接收消息）
   - 在左侧目录树中找到"开发配置"->"事件与回调"
   - 点击"订阅方式"旁的按钮添加事件配置
   - 选择"使用 长连接 接收事件"
   - 添加事件 -> 接收消息
4. 获取 App ID 和 App Secret
   - 在机器人应用的凭证页面获取
5. 在 OpenClaw 配置中填入飞书凭证
   - 选择飞书
   - 粘贴对应的 App ID 和 App Secret
6. 发布应用并在飞书中搜索使用
   - 确保应用已发布
   - 在飞书搜索框中搜索机器人应用的名称
   - 检查应用可用范围是否包含自己的账号

#### 深度调研分析

##### 核心设计理念

1. **Local-first 优先原则**
   - 控制平面完全运行在本地，数据不经过第三方服务器
   - 确保隐私安全，所有消息、记忆、工具执行都在本地
   - Gateway 仅作为本地控制中心，绑定在 127.0.0.1:18789

2. **单一控制平面架构**
   - 单一 WebSocket 网关作为所有组件的控制中心
   - 统一管理：会话、渠道、工具、事件
   - 简化架构，降低复杂度

3. **多渠道聚合但不锁定**
   - 支持 10+ 主流消息渠道：WhatsApp、Telegram、Slack、Discord、Google Chat、Signal、iMessage、Microsoft Teams、Matrix、Zalo、WebChat
   - 用户可以用自己习惯的渠道与 AI 交互
   - 渠道是可选的，Gateway 本身就提供完整功能

##### 核心子系统深度分析

1. **Gateway 系统**
   - WebSocket 网络：单一 WS 控制平面，用于客户端、工具和事件
   - Tailscale 暴露：Serve（仅 tailnet）或 Funnel（公开）
   - Control UI + WebChat：直接从 Gateway 提供的 Web 界面

2. **会话模型**
   - 主会话（main）：直接对话
   - 群组隔离：不同群组/渠道有独立会话
   - 激活模式：mention/always
   - 队列模式：消息排队处理
   - 回复策略：reply-back

3. **工具系统**
   - 浏览器控制：专用 Chrome/Chromium，带 CDP 控制
   - Canvas + A2UI：Agent 驱动的可视化工作区
   - Nodes：相机快照/剪辑、屏幕录制、位置获取、通知
   - Cron + wakeups：定时任务
   - Webhooks + Gmail Pub/Sub：外部触发

4. **技能系统**
   - 三层架构：内置（Bundled）、托管（Managed from ClawHub）、工作区（Workspace）
   - 技能安装位置：`~/.openclaw/workspace/skills/&lt;skill&gt;/`
   - 技能配置文件：SKILL.md

5. **记忆系统**
   - 上下文与记忆分离：
     - 上下文：静态+条件化系统提示词、AGENTS.md/SOUL.md、过往对话、当前消息
     - 记忆：自动写入 daily logs，人类可手动维护并提炼长期原则
   - 相关开源项目：memsearch（抽离 OpenClaw 记忆系统）

##### 安全模型

1. **DM 配对策略**
   - 未知发送者收到配对码
   - 通过 `openclaw pairing approve &lt;channel&gt; &lt;code&gt;` 批准
   - 批准后加入本地白名单

2. **沙箱隔离**
   - 默认：主会话工具在主机上运行，完全访问
   - 非主会话：可设置 `agents.defaults.sandbox.mode: "non-main"` 在 Docker 沙箱中运行
   - 允许/拒绝列表：可精细控制每个会话的工具权限

3. **Tailscale 安全**
   - Serve：tailnet-only HTTPS，默认使用 Tailscale 身份头
   - Funnel：公开 HTTPS，必须设置 `gateway.auth.mode: "password"`
   - Gateway 始终绑定 loopback

##### 部署模式

1. **本地部署**（推荐个人使用）
   - macOS/Linux/Windows（WSL2）
   - `openclaw onboard --install-daemon` 向导式安装
   - 后台守护进程：launchd/systemd 用户服务

2. **远程网关部署**
   - Gateway 运行在小型 Linux 实例（如 ECS）
   - 客户端通过 Tailscale Serve/Funnel 或 SSH 隧道连接
   - 设备节点（macOS/iOS/Android）仍可执行本地操作

3. **火山引擎一键部署**（中国用户）
   - 支持飞书机器人集成
   - 一键部署到 ECS
   - 预置 Coding Plan API 集成

##### 多 Agent 路由（Multi Agents）

> 来源：https://docs.openclaw.ai/zh-CN/concepts/multi-agent、https://docs.openclaw.ai/zh-CN/concepts/agent-workspace
> 整理时间：2026-02-23

**核心概念：什么是"一个智能体"？**

一个 Agent 是完全独立作用域的"大脑"，拥有专属的：
- **独立工作区（Workspace）**：存储项目文件、AGENTS.md/SOUL.md 人设规则、本地笔记、工具配置等
- **独立状态目录（AgentDir）**：认证配置文件、模型注册表、每智能体专属配置，位于 `~/.openclaw/agents/<agentId>/agent`
- **独立会话存储**：聊天历史、路由状态完全隔离，位于 `~/.openclaw/agents/<agentId>/sessions`

**如何实现"多个 Workspace 同时开发多个项目"？**

Gateway 网关可以同时托管多个智能体，每个智能体绑定一个独立的工作区，实现：
- 项目隔离：不同项目的代码、文件、人设规则完全分开
- 并行处理：多个智能体可以同时响应不同请求
- 灵活配置：每个智能体可以使用不同的模型、工具集、权限策略

**快速配置步骤：**

```bash
# 创建名为 "project-a" 的智能体，自动绑定工作区
openclaw agents add project-a --workspace ~/.openclaw/workspace-project-a

# 查看所有智能体及其绑定
openclaw agents list --bindings
```

**配置示例（openclaw.json）：**

```json
{
  "agents": {
    "list": [
      {
        "id": "project-a",
        "default": true,
        "workspace": "~/.openclaw/workspace-project-a",
        "model": "ark/doubao-seed-2-0-code-preview-260215"
      },
      {
        "id": "project-b",
        "workspace": "~/.openclaw/workspace-project-b",
        "model": "anthropic/claude-opus-4-5"
      }
    ]
  },
  "bindings": [
    { "agentId": "project-a", "match": { "channel": "whatsapp", "peer": { "kind": "dm" } } },
    { "agentId": "project-b", "match": { "channel": "telegram" } }
  ]
}
```

**关键特性：**

1. **完全隔离性**
   - 工作区、会话、认证完全分离
   - 每个智能体有独立的 `auth-profiles.json`

2. **灵活的工具与权限配置**
   - 每智能体独立 Skills：工作区 `skills/` 文件夹，仅对该智能体可用
   - 共享 Skills：`~/.openclaw/skills`，所有智能体都能调用
   - 每智能体沙箱与工具限制

3. **路由规则**
   - 按渠道路由：WhatsApp 处理日常，Telegram 处理深度工作
   - 按账户路由：个人 vs 工作账户
   - 按对话对象路由：特定私信/群组路由到特定智能体

**路由优先级（最具体优先）：**
1. peer 匹配（精确私信/群组/频道 id）
2. guildId（Discord）/ teamId（Slack）
3. 渠道的 accountId 匹配
4. 渠道级匹配（accountId: "*"）
5. 回退到默认智能体

##### 对本项目的深度启发

1. **任务管理的 Omni-channel Inbox**
   - 不仅是 Git 提交，可接入 Lark/Telegram/微信等多渠道作为任务输入
   - 统一的任务 Inbox，不管从哪个渠道来的都能处理

2. **任务状态的可见性**
   - 学习 OpenClaw 的会话模型：Pending → In Progress → Completed
   - 每个任务有清晰的状态转换、执行者、开始时间

3. **技能系统的借鉴**
   - 本项目的 "snippets" 可视为 OpenClaw 的 "Skills"
   - 可建立技能目录，让 AI 能自动发现和使用

4. **记忆系统的应用**
   - 任务执行的经验沉淀到 PROGRESS.md，类似 daily logs
   - 长期原则提炼，让 AI 越来越懂用户的工作习惯

5. **远程网关的思路**
   - 本项目的 todo-sync.sh 是本地脚本，可考虑类似 Gateway 的架构
   - 支持远程触发执行，手机提交后自动在电脑端处理

##### 管理 OpenClaw 军团的要点和技巧

> 来源：创作/02.23 OpenClaw 体验与思考：从 Backlog 管理到 Proactive Agent.md
> 整理时间：2026-03-05

**背景与体验**：
- **10天体验**：和父母外出旅游期间，路上和 OpenClaw 交互，做了一个 Trivial 的 Backlog 管理玩具项目
- **381个commit**：平均每天约 40.1 个 commit，干杂活效率大幅提升
- **9亿Token消耗**：有 prefix cache，实际成本约 1760 元，改用 Coding Plan Pro 后每月约 200 元
- **20+ Skills集成**：复利效应，技能生态系统让 Agent 能力持续扩展

**观点先行：OpenClaw 的产品定位**

**OpenClaw 不算一个非常"成熟"、"完美"的产品**：
- **磨合成本高**：名义上开箱即用，但真正发挥效能严重依赖 Prompt Engineering 和记忆构建，用户需要与其进行较长时间的磨合
- **基础能力待建**：内置 Skills 较少，关键的基础能力（如联网搜索、语音转文字、PDF Parser）需要用户自行建设
- **Token 消耗大**：很容易消耗上亿 Token，个人用户不愿承受最强能力模型（如 Seed-Code 2.0）的开销，因此 KIMI 模型排在 OpenClaw 的 token 消耗榜首位
- **纯粹的能力差距**：在纯粹的代码执行任务上，目前仍不如 Claude Code 或 Trae IDE 等最强产品

**但 OpenClaw 是少数做到了"出圈"、用户数爆发式自增长的 AI Agent 产品**：
- **核心在于它赶上了模型能力的拐点**，并初次具备了完整的"五感与心智"：
  - **眼**：多模态交互能力
  - **耳/口**：各类 IM + Web Manager
  - **脑**：LLM 的推理规划能力
  - **手**：增强的 Tool/Skill 调用能力
  - **心**：Heartbeat/Cron 设计，赋予了产品自主性，使其初步具备了 Proactive Agent 的雏形
- **这种"能对话、后台自主干活的机器人"在大众视角里是有趣且具有突破性的**
- **当下模型的综合能力 & Token 价格达到某个拐点**，让大量基于记忆或 Prompt Engineering 的个性化 Agent 能力达标，从而让 OpenClaw "可用"
- **这也印证了一些资深产品专家"产品应瞄着数月或半年后的模型能力进行建设"的论断**

**有趣和能力突破，是 AI 应用出圈、达成自增长的关键**：
- Claude Code 相比 TRAE 做了更激进的 bash cli 能力，进而有更大的影响力
- OpenClaw 在自主性、完备性、易用性方面做出了突破，"能对话、后台自主干活的机器人"在大众视角里是有趣的

**OpenClaw 的火热，标志着「Agent 代理/代替 人与企业 消耗 Token」初见端倪**：
- 02.23 Agent 时代的 Viking AI 推荐 —— OpenClaw 赋能出圈新机会 探讨如何让 AI 推荐标品被 Agent 自主调用，增加推荐 Token 的消耗

**基于 Backlog 的 Proactive Agent 模式**

**模式的核心价值**：

1. **沙箱自主能力（Sandbox Autonomy）**
   - **Heartbeat 自驱动**：利用心跳机制，Proactive Agent 在后台周期性检查任务状态并推进 TODO
   - **不阻塞交互**：不需要人工实时干预，Agent 在用户睡觉时自主推进 TODO
   - **闭环自我迭代**：执行任务 → 发现新任务 → 添加新任务 → 继续执行

2. **全渠道接入（Omni-channel）**
   - 支持各种 IM（Lark/Telegram/Slack 等），让用户可以在自己习惯的渠道与 Agent 交互，降低使用门槛
   - 支持 TODOs Web Manager 管理，电脑/手机网页端也可操纵 Agent

3. **统一渠道管理技术和非技术、干活和学习的 TODOs**

**TODO 的生命周期**：
- 生成 -> 审核 Plan -> Pending -> In Progress <-> Completed (待审核) -> Archived

**人与 AI 的交互**：
- 多端异步递交 TODOs
- Review 完成的 tasks
- 给出评审意见
- 评审不通过会打回重做

**AI 和 TODOs 的交互**：
- 执行 tasks 的优先级
- HEARTBEAT 推动任务执行
  - 优先级：review 打回的任务 > In-Progress 任务 > Pending 任务，且考虑任务优先级

**人和 TODOs 的交互**：
- 依赖人的待办，单独处理和提醒

**个性化 Agent 讨论：OpenClaw 实现个性化 Agent，本质是基于 PE 和 Workflow**

**个性化 Agent 强依赖人类经验的沉淀**：

1. **单一数据源与 Todo 管理**
   - **单一数据源**：以 `.trae/todos/todos.json` 为唯一数据源
   - **Plan 机制本质化重构**：Plan 不再是独立的状态，而是 Todo 的一个字段（property）
   - **任务归档前的用户确认流程**：在将 completed 任务从 todos.json 移动到 archive 之前，必须增加一次由用户进行 check/反馈的流程
   - **Todos 管理的正确流程**：
     1. AI 执行任务，完成编码/实现部分
     2. 到了需要用户验证/确认的阶段时，自动归类到 "User 需要做的任务" section
     3. 明确标注 Assignee: User，并且提醒用户去做
     4. 等待用户完成后，再标记为完成

2. **Git 操作 SOP 与安全防线**
   - 必须使用 `snippets/todo-push.sh` 和 `snippets/todo-pull.sh` 作为标准 git 操作流程，不能直接用 git 命令
   - todo-push.sh 白名单机制：仅允许 `Notes/`、`.trae/`、`创作/` 三个文件夹
   - todo-push.sh 黑名单机制：绝对禁止 `公司项目/` 文件夹
   - 验证步骤：每次 commit 前，先执行 `git status` 检查，或直接运行 `todo-push.sh`
   - .gitignore 配置：确保 `/公司项目/` 在 .gitignore 中
   - 公司项目/ 目录规则：该目录下的所有内容永远不要 git add 到公开仓库
   - Git Push/Pull 工作流程：完成任务 → 运行 todo-push.sh → 生成 commit message → 运行 todo-push-commit.sh
   - Commit 链接：每次进行 git commit 并 push 后，必须在回复中包含对应的 GitHub commit 链接

3. **用户交互与 Proactive Agent**
   - **用户消息优先原则**：无论 AI 正在执行什么任务，收到用户的新消息时必须立即回复，绝对不能让任务阻塞对话
   - **长时间任务后台化**：对于耗时操作，必须使用后台模式（background: true）运行
   - **进度报告要求**：主动、定期（每 10 分钟）检查任务进度，向用户报告，包含百分比、预估剩余时间
   - **Intervention 定义**：只要用户和 AI 说话就算一次交互，每次交互后计数清零，在两次交互之间主动推进任务
   - **自主推进原则**：只有需要用户做选择题的时候才找用户确认，否则尽量自主推进一切事项

4. **任务交付与 E2E 落地**
   - **E2E 落地思路**：不是写了、实现了就算 done，而是要用起来、用好
   - **落地的定义**：成为了本仓库在各种交互方式下的默认 setting，并体验和效果良好，而不仅是有个设计文档和玩具代码即算落地
   - **任务交付要更侧重于更 solid 的端到端验证**，不仅仅是完成任务，更要进行 thorough 的端到端验证

5. **错误反思与持续改进**
   - **失败尝试记录原则**：遇到失败时在技术文档记录跑的命令和错误
   - **及时沉淀经验**：避免重复犯错
   - **小步快跑**：把大任务拆成多个小阶段，每个阶段都有明确的产出
   - **快速迭代**：优先实现可用的最小版本，后续再逐步完善

6. **磨合与个性化**
   - **Daily notes**：`memory/YYYY-MM-DD.md` (create `memory/` if needed) — raw logs of what happened
   - **Long-term**：`MEMORY.md` — your curated memories, like a human's long-term memory
   - **Review and update MEMORY.md**：Periodically (every few days), use a heartbeat to identify significant events, lessons, or insights worth keeping long-term, update `MEMORY.md` with distilled learnings, and remove outdated info.

**拓展：融合到任意开发项目**

**未来的核心目标是将 OpenClaw 的能力和项目解耦**，使其不仅作为独立的 Agent 存在，更能作为通用的"开发伴侣"插件，无缝融入任意开发项目（如 内部代码开发、开源代码开发 项目），从单纯的"任务执行器"进化为懂业务、有记忆的"AI 结对编程伴侣"。

**能力1：能力/记忆的"迁移"能力**

**快捷指令：迁移**

当用户说"迁移"、"打包"、"一键迁移"等类似指令时，AI应该：

1. **运行迁移脚本**：执行 `.trae/web-manager/migrate.sh`
2. **检查同步状态**：脚本会自动检查原始文件和模板的同步状态
3. **如果有更新**：智能判断 Diff 中的"通用能力"更新，将通用能力更新 apply，放弃仅适用于本项目的更新
4. **自动构建**：确认后自动运行 build.sh 打包
5. **完成迁移**：生成可迁移的压缩包

**注意**：
- 如果更新是通用的，需要手动编辑模板文件移除项目特定内容
- 详细工作流请查看 `.trae/web-manager/WORKFLOW.md`

**能力2：深度集成 Trae CLI/CLAUDE Code**

**期望**：可拓展为"个人工作、学习、生活的统一多端控制台"

**个性化 Agent 的未来路径：通用 + 个性化**

Agent 未来的发展在向两个方向的同时演进：

1. **方向一：通用能力原子化 + 个性化系统**
   - 通用能力被拆分为原子组件，每个人根据需求组装自己的 Agent
   - 优点：高度灵活，深度定制
   - 缺点：创造价值仍有不低的门槛
   - OpenClaw 的位置：目前更符合这一方向，通过高磨合成本换取高个性化价值

2. **方向二：通用系统 + 内置个性化能力**
   - 一套通用的强大系统，内置极强的自适应个性化能力，服务所有人
   - 优点：开箱即用，门槛低
   - 缺点：反馈信号不易获取（Coding Agent / 创作类产品更易获取反馈信号）
   - 趋势：可能是大模型厂商（如 Claude/OpenAI）最终追求的终局

**无论走向何方，OpenClaw 的出圈都标志着一个转折点**：我们正在从"使用工具"的时代，迈向"管理 Agent"的时代。

### dongxu 的龙虾实践：Agentic Engineering in 2026

> 来源：[Agentic Engineering in 2026.3: one 🦞 to rule them all](https://mp.weixin.qq.com/s/FQC_G26_CPSMokx_NSH6tA) - dongxu

**Skill 成为软件新形态**：`SKILLS.md` 作为壳封装 CLI + Backend Service，用户 onboarding 从"装软件"变成"给 agent 读 skill"。Skill 可自举生成、即时进化，形成"越好用→越多 Skill→越好用"的增长飞轮。账户体系和 UI 的必要性被削弱（TiDB 实验匿名数据库实例，作者已 1 个月未打开 Gmail）。

**运行环境与人类指令解耦**：Computer Use 要么全自动接管，要么人类自己用，中间形态都很别扭。龙虾体验好在于对环境完全掌控，可通过 IM 远程指挥。问题在于权限过大、安全机制薄弱、记忆过于重要且无备份。

**GitHub 作为 Agent 协同平台**：Issue 和 PR 作为 Agent 工作的 source of truth，全程无人参与（需求→写代码→Review→合并→上线）。Agent 实时交互暂不在 GitHub，但龙虾可统一调度和记忆。

**线上部署完全可由 Agent 接管**：运维本质是执行 Runbook，Agent 更不易出错、频次快一个数量级。最佳实践：先手动上线一遍，生成 Skill，让专门龙虾学习后负责部署，关闭其他权限，设置定时任务检查更新。

**组织架构变化**：瓶颈在与人沟通，耐心越来越小，能跟 AI 聊完的事就不跟人聊。实践小团队 + 无限 Token + 最强模型，作者体感 1 个月产出 = 过去 50 人/年水平。

### 产品逻辑

#### 主动服务：减少意图表达与注意力成本

> 来源：[Next Scale 讨论纪要 §6.2](https://mp.weixin.qq.com/s/dMtoHG70TbRLIAQtnY9J3Q)，2026-11-13。

Chatbot 的使用成本不只是输入字数，还包括：用户先想到有事可做、找到上下文、组织问题，再持续关注回答。即使模型有能力，任务也可能因为这一步太费注意力而没有发生。

邮件、IM 和任务变化本身就包含关注线索。助手若能从中识别待处理事项，给出一个与当前处境相关、可直接开始的下一步，就减少了“用户先来问一句”的依赖。纪要用红果等推荐产品说明主动发现需求的可能性，也指出新用户引导可以先展示具体可做之事，而非只放空白输入框。

对助手的进一步推导是：应看提醒是否被认为有用、任务是否被解决、用户是否少做了转述与催办；通知数量和观看时长不等于服务价值。主动性依赖用户授权的上下文、合适时机和可控制的干预程度。已有工程职责见[Personal Agent 的四类系统职责](./AI-Agent-Engineering.md#personal-agent四类系统职责与-session-边界)，需求发现与验证见[先用原型让潜在需求显影](#新基础能力先用原型让潜在需求显影)。

#### 产品逻辑

* 不看好的大模型公司类型
  * 打补丁：大模型做错了数学题，因此在外面加了一堆东西，目的是算对数学题；
  * 雕花：模型本来输出的格式可能不太对，给他加点后处理，它输出的格式就对了。
  * 套壳：模型上面套个界面就拿去卖，没有任何行业的积累，或者别人没有的数据，别人没有的客户，只是当成通用工具去卖。

* [有赞的 AI 实践：把决定权交给用户、Copilot 和 Agent 最重要](https://mp.weixin.qq.com/s/ItnXazO86IeGEb7yL-72gg)
  * AI 对于交互的改变： LUI+GUI 会是未来主流
    * 乔布斯对人类的两大贡献，一是将电脑引入了图形界面，二是在离世前让苹果的整个用户界面扁平化。扁平化虽然有人认为不够美观，但它的好处是让用户更加聚焦于界面内容，也让产品设计者更加聚焦于如何通过内容与用户互动，而不是修饰那些好看的渐变和边边角角。
    * CUI，也就是命令式用户界面，不仅允许用户录入文本甚至语音，还会在与用户交互过程中弹出过去的一部分图形界面表现形式，以使用户更容易操作。
  * 有赞如何落地 AI SaaS： 让用户做最终决策、Copilot最重要
    * **原则一：要控制模型含量**
    * **原则二：回到纯文本逻辑思考**
    * **原则三：能选择就不录入**
    * **原则四：直接呈现答案，再做解释**
    * **原则五：给用户交付可用的结果**
    * **原则六：让人类来按下「回车」键**。 决策不只是「客观」就够了，潜意识、情绪、偏见里面固然有不客观，但是也有梦想、喜欢、爱，有了这些才是完美的决策。
  * 变现逻辑：
    * 在有赞的业务中，我们的核心是帮助商家和品牌商进行顾客运营
    * 现在普遍一个商场店一年的客户复购率在 30% 左右，商场给的自然流量，进来的用户不到四成，每年的生意都会下降 30%。通过线上获得新的流量可能会越来越贵，因为流量就是人，人数不涨，用户时长也不涨，但掌握流量的平台它的财报要涨，肯定会从商家那挤利润。那你怎么办？从平台那获得的流量变贵，复购率也不够，自然流量也不够，那把复购率翻一倍不就好了？
    * 所以**深度运营消费者是非常划算的一件事**。有赞希望做的，就是帮助商家将复购率翻倍。目前我们的产品线已经覆盖到内容营销、消费者运营、导购运营、交易转化、线上交易转化、门店管理、进销存收银的门店数字化等环节。
      * 导购对连锁门店老顾客的运营
  * AI助力
    * **第一是 Copilot，就是助手**。它能够帮助客户快速地使用产品，更好地使用产品。
    * **第二是 Agent，自动化的能力**。自动化的发报告，自动化的预警，自动化的去完成很多事情。例如，商家可以设置库存促销规则，如还有 500 件库存时打 5 折，剩下 200 件时打 6 折，以此类推。那么用户就不需要时刻盯着去改库存，因为这些事情都可以通过自动化来完成。
    * **第三是 Insight，洞察建议能力**。它能够总结周报，告诉你做得好不好，给你建议，你可以怎么改善。
    * **第四是 AIGC，生成创意的能力**。生成营销文案，优化商品标题，设计营销推广海报，优化商品图片等等。
  * AI + SaaS
    * SaaS 有两个非常重要的特点，一个是可以在线热更新，不像单机版软件，需要重新安装才能更新；另一个是因为它是在线服务，所以会有多个用户同时使用，而不是只有一个用户使用单机版软件。因此，SaaS 面临着一个宿命，就是**必须不断地进行个性化定制，因为每个用户都觉得自己与众不同**。尤其是在中国，整个职业化体系和商业化体系还没有成熟，每个企业都觉得自己很了不起，都有自己独特的基因和个性化的需求。
    * **每增加一个功能，只能服务不到 5% 的用户，却会骚扰 95% 的用户**。
    * 一方面，如果你打开有赞给商家提供的后台，比如新零售的 CRM、导购助手或者有赞微商城的商家后台，会发现里面有几千上万个功能。我们现在的设计思路是，通过左边的导航地图，让你找到最常用和最需要的功能。另一方面，你可以唤起一个叫做智能助手的东西，通过命令式对话告诉它你想干什么，它可以一键直达某个功能，或者一键直接帮你执行你想要的自动化任务和操作。
    * **SaaS 业务的运营，其实就是在运营最佳实践的总结、传播，或者说是把最佳实践做成产品**
  * AI + 企业管理
    * 今年，我们把公司的角色分成两类，一类叫直接生产力，另一类叫非直接生产力。直接生产力是指直接面对用户的人员，包括客服、交付的客户成功、销售等。我们还规定，每 10 个直接生产力需要有一个直接生产力的运营人员。这些运营人员的职责是总结一线直接生产力面对客户时的最佳实践和最佳发现，这些最佳实践和最佳发现是最好的语料
    * 未来，有赞将从一个研发软件、销售软件的公司，变成一个给商家提供智能化消费者运营系统的公司，并从一个软件公司变成一个运营商，通过运营这套智能化系统，让直接生产力在一线看到的所有最佳实践和最佳总结变成语料来训练系统，使系统越来越懂用户，更好地传播最佳实践。这就是我们的核心思路。



* [How to build an enterprise LLM application: Lessons from GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/)。这篇文章描述了 GitHub Copilot 的产品打造哲学

  * **Find it:** Identify an impactful problem space for your LLM application

    * the "whole function" level  <- **Balance product ambition with quality**

  * **Nail it:** Create a smooth AI product experience

    * "**We have to design apps not only for models whose outputs need evaluation by humans, but also for humans who are learning how to interact with AI.**"
    * "[dogfooding](https://www.nytimes.com/2022/11/14/business/dogfooding.html)" products before-and after-they're released
    * 核心指标：acceptance rates、code retention rate
    * **Evaluate your testing tools**.
    * **Make a habit of revisiting old ideas**
    * **Avoid the sunk cost fallacy**.

  * **Scale it:** Get your LLM application ready and useable for general availability (GA)

    * **Ensure consistent results**.
      * 降低LLM随机性、cache result

    * **Take advantage of real user feedback**
      * a new guardrail metric-the percentage of suggestions that are multi-line vs. single line
    * 安全和信任
      * the GitHub Copilot team created a filter to block suggestions matching public source code in GitHub public repositories that were longer than 150 characters.
      *  [code reference tool](https://github.blog/2023-08-03-introducing-code-referencing-for-github-copilot/)
    * Develop a go-to-market strategy
      * **Launch your product with product evangelists**
      * **Get your product in front of individual users before going after businesses**

#### 变现逻辑

* 真实使用分布校准：Anthropic 实证（Claude.ai 百万对话）显示 AI 使用中 57% 是增强型协作、43% 是自动化委派，软件 + 写作类任务占大头，渗透集中在任务级而非职业级——做产品定价和 benchmark 任务池时可参考 [非技术知识.md：AI 在各经济任务中的真实使用分布](./非技术知识.md#实证ai-在各经济任务中的真实使用分布anthropic-economic-index)

* [陆奇对话高科技营销之父：从技术到市场，ChatGPT还需跨越"鸿沟"](https://mp.weixin.qq.com/s/xvWzQ73Dg0XzJ5LxwmyWsA)
  * 近期出现的真正具有颠覆性的技术，我认为一个是基因编辑，另一个就是OpenAI的ChatGPT
  * 如果我们想打造出ChatGPT这样高科技产品的市场，技术成熟远远不够，还需**将这种颠覆性创新产品社交化**，这中间还有巨大的"鸿沟"需要跨越。
  * 技术生命周期一般分为4个阶段：
    * 第一阶段是有一些技术的狂热者以及有远见者，相信技术能够成功，希望成为第一个尝试新技术的人；
      * 早期阶段的策略：等对的人主动找你
    * 第二阶段是早期大众会觉得这项技术可能是对的，但是还处于早期，需要观望一下，他们可能会看看别人会不会采用这项新技术，会跟风去使用或者拒绝使用。
    * 当一家初创公司积累了足够多的使用案例后，大家就会认为这其实是行业的基础设施建设，是我们每个人都需要的，比如云计算和Wi-Fi，人工智能等，那些观望者就会想要进入市场，追赶潮流。瞬间所有预算涌入市场，购买你的产品，我们把这种现象称为"龙卷风"。
  * 跨越"鸿沟"的关键所在就是如何让早期大众能够开始采用颠覆性的新技术，你必须要瞄准一个很小的利基市场，他们有很多痛点，需要更多新的解决方案来解决当下的问题。如果你能解决他们的问题，他们就会采用你的新技术。
  * 在早期市场，人们买的不是产品，而是**项目**。早期市场，作为一个初创企业，你的客户其实把你当成了一个咨询公司，他们可能会给你很多资金，让你按照他的想法去打造一个产品。
    * 与ToB"项目制"的联系
  * 早期市场的这些客户，我们称之为旗舰型的客户，他们一定是一群知名度很高的客户。比如美国银行、福特汽车、迪士尼或者微软，一定是大家都知道的企业。
    * 一定要找那些大型的知名企业作为你的客户，做两个项目就够了，在这之后就不要继续再做项目，而是开始重复地做相同的解决方案。
  * 我还有另外一个问题，如何去辨别一个非常小众的需求和一个有远见的需求之间的区别？
    * **摩尔：**我觉得利基市场的需求存在一个实用案例，同时也会有一个预算，**这个预算不是为你的产品，而是为了解决他们的问题**。你可能会在做项目的时候遇到这样一个问题，有远见者说这是非常重要的问题，我希望能够改变整个世界。但是在你的头脑里，你应该想到，如果别的客户也有同样的问题，我们如何解决。因为我们实际上解决不了太多问题，但是实用主义者是希望你的产品一定能解决他们的问题。
    * 核心是计算给新客户做定制化需求的代价
    * 更进一步，形成生态，寻找加盟合作。当市场越来越大时，首先是基础服务的提供商们赚钱，然后就轮到后端的软件提供商。
  * 现在可以用AI去管理数据，AI可以从海量数据中精准地找到你想要的信息，这一点比人做得更好。

* 关于开源
  * 开源可以非常迅速地渗透市场，这就像免费增值一样，如果坚持这一点，战略就会把握在更强有力的人手中。如果你卖出你模型中的一部分，你的客户竞争将升级到一定的水平，而你会继续前进，这是一种批量运营模式。
  * 我对于一家公司中的context（场景上下文）来说，开源是最佳选择，但对core（核心）而言则不是这样。核心指的是让你的产品脱颖而出，为你提供别人不具有的比较优势的东西，也就是你应该保护的有产权的知识，大家都想得到它并希望它正常运行，如果它正常运行，你不会得到任何奖励，但如果它运行故障，你却会受到惩罚，所以开源会带来网络安全和产品质量的双重风险。
  * 作为对比，关于PingCap激进的开源：
    * 这是一个典型的开源模式，他们给你SaaS或者给你分发，本质上就跟Red Hat一样定制，他们非常相信开源，相信这会让创新更快，长期客户获取的成本会降低。
    * 规模化和货币化会比较困难

* 企业业务增长的可能性
  * 现在业务规模小、赛道窄的互联网公司，有可能做起来了

* 自动做ppt
  * https://gamma.app/

* 自动画结构化的脑图
* 数据库+NLP
* ToB场景示例
  * 大模型相关的ToB场景研发成本下降

![image-20231025201548103](./AI-Agent-Product&PE/tob.png)

#### 难点

* 认知不对齐
  * [复盘大模型的一次成功落地，代替了百万年薪的人](https://mp.weixin.qq.com/s?__biz=MzAwNDk3NjUxMg==&mid=2247484174&idx=1&sn=ce1bed131385fd9bf71bc9ffa3bd5592&chksm=9b22f9e1ac5570f721ac2480d7010607139aa7ba5d95a604be44d32c790fd911d2f91bc0e21c#rd)
    * <b>成功落地大模型五要素</b>：
      * 业务人员的积极
      * 对 AI 能力的认知
      * 业务团队自带编程能力
      * 小处着手
      * 老板的耐心
    * <b>找落地场景的思路：</b>
      * 从最熟悉的领域入手
      * 尽量找能用语言描述的任务
      * 别求大而全。将任务拆解，先解决小任务、小场景
      * 让 AI 学最厉害员工的能力，再让 ta 辅助其他员工，实现降本增效

#### 天花板分析

TODO

* https://darioamodei.com/machines-of-loving-grace
* https://epoch.ai/blog/can-ai-scaling-continue-through-2030



#### 榜单

* 2025/06 AI产品周榜 https://mp.weixin.qq.com/s/QYy1aEkUOkpD8FMeuvC2hQ
  *

* 展望Killer App
  * AI暂时只是对旧场景的增强

#### 助手类 Chatbot

* 豆包

##### [对腾讯汤道生时隔一年的独家专访：元宝重兵投入这半年](https://mp.weixin.qq.com/s/jSRLLI3-nsEhYoAwL5agaQ)

* 近半年腾讯元宝的几个关键点：
  * 组织架构调整：csig（云事业部）做元宝，teg做混元
  * 元宝接入deepseek
    * 总结一下，这个决策的关键点来自于Pony发了一条群聊。

* 元宝
  * 定位：希望元宝将会成为C端搜索信息的新入口。
* 对AI Search的理解
  * LLM排序效果不错：今天做搜索和十几年前做搜索完全不一样了，我们会充分利用AI、大模型的能力来帮我们挑选最可能的信息来源、最权威的网站内容，然后再用这些信息加入到排序逻辑里。 现在初步来看，这种AI原生（AI-native）的搜索引擎能力要比传统先爬回数据，基于某些方式粗排再精排的效果更好。
  * 产品&技术细节：在产品层面，我们一直在**补能力**，比如改善搜索服务的准确性与时效性，支持更多方言的语音识别，支持更精准的图片修改，改善性能加速吐字等。
* 腾讯的AI Agent产品场景：
  * **腾讯云的营销自动化产品"企点营销云"**已服务很多零售客户，以前基于通用大数据模式，结合线上线下用户行为，建立用户画像，从新用户到首次购买、复购，再到会员的整个流程优化。我相信随着更多企业用智能体给营销加持，这类营销场景有大的提升空间。 最近我们帮一个连锁零售客户--绝味食品--做了一个营销增收项目。项目中，我们用了多个Agent来提升营销管线的不同环境，最终结果让所有人都很惊讶。对比专家组，效果达到了3倍的提升。
  * **腾讯云智能体开发平台3.0**，支持超过140个MCP插件服务，大大扩展了智能体能调用的工具能力，并支持多智能体并行协作，让智能体搭建可以更简单、更模块化。
    * 我们很多业务的MCP服务，比如地图与支付，都是对外开放的，欢迎外部的智能体调用。
* 对RAG、AI Agent的理解：
  * 过去两年，我们有很多To B智能体项目的实践经验，比如用RAG模式搭建客服系统，过程中往往发现很多企业内部数据混乱，需要企业先投入做数据治理。在企业场景下，数据治理是比较耗时的工作。
    * 如果内部文档有矛盾，就必须梳理清楚，定义好不同信息来源的权威性；
    * 如果文档有新、老版本，召回逻辑必须考虑时效性
* 腾讯的优势：
  * 要在某个场景满足用户需求，有很多周边能力需要搭配，包括搜索能力、语音理解与生成、专业数据、服务生态等--腾讯本身在各种内容与服务生态有比较强的积累，对我们是一个有利的地方。
  * 微信支持元宝的力度是前所未有的大，包括早期的广告位、新闻插件，还有视频号与公众号也可以被@元宝做点评。
  * 地图&支付等腾讯内部其它业务，开放了MCP服务，可供ToB Agent平台调用 "我们很多业务的MCP服务，比如地图与支付，都是对外开放的，欢迎外部的智能体调用。"
    * --> 字节能否用类似打法？



#### 搜索类

* [Perplexity](https://perplexity.ai)
* [秘塔 AI](https://metaso.cn/)
* [Devv](https://devv.ai/)

#### 情感陪伴类

* [Character.AI](https://character.ai)：情感陪伴与角色互动平台。2024 年 Google 取得其大模型技术的非独占许可并聘用部分员工，不是收购整家公司（[Alphabet 2024 年 Form 10-K，Note 8](https://www.sec.gov/Archives/edgar/data/1652044/000165204425000014/goog-20241231.htm)）。[2026-10-12 官方公告](https://blog.character.ai/an-update-on-character-ai/)披露启动 Chapter 11 出售程序，当时平台仍运营；Disney 的 2000 万美元起始报价针对部分知识产权许可等资产，不能视为整家公司估值。交易口径与组织分析见[明星员工：声望、外部定价与组织留存](./非技术知识.md#明星员工声望外部定价与组织留存)。
* [星野](https://www.xingyeai.com/)
* [Replika](https://replika.ai)

#### AI 生产力工具与笔记系统

##### OrbitOS 开源笔记库

> 来源：http://xhslink.com/o/9Iu2CO4g9Xz
> 整理时间：2026-02-20

OrbitOS 是一个开源的 AI 生产力笔记系统，基于 Obsidian，主打 AI 辅助的笔记管理和知识整理功能。


#### 定制Agent

* GPTs
* 扣子
* dify

#### 拍照答题

* Gauth
* Question AI

#### 英语学习

* [多邻国](https://www.duolingo.cn/)
* 有道 Hi Echo

#### 图像处理

* 美图秀秀
* [Adobe Firefly](https://www.adobe.com/products/firefly.html)

#### 办公

* Notion AI https://www.notion.com/help/guides/category/ai

- [WPS AI](https://ai.wps.cn/)
- [Copilot for Microsoft 365](https://adoption.microsoft.com/en-us/copilot/)
- [钉钉魔法棒](https://alidocs.dingtalk.com/i/p/Pl2AmoVbakq8Xdb9BpLmk7jYdkVEvm2g)
- [飞书智能伙伴](https://www.feishu.cn/product/ai_companion)
- [腾讯会议智能助手](https://meeting.tencent.com/ai/)

##### WorkBuddy：从聊天框转向高价值办公结果

> 来源：[36氪：从「聊天框」到「下战壕」——月访问量 2000 万的 WorkBuddy，跑通腾讯 AI 产品新范式](https://mp.weixin.qq.com/s/r9RdgVLqsBG56rlsf3A5mA)，2026-07-23；产品能力参考：[WorkBuddy 官方简介](https://www.workbuddy.cn/docs/workbuddy/Overview)。

WorkBuddy 把用户愿意付费、愿意验收的办公任务封装成结果工作流，价值由可交付结果而非聊天覆盖面决定。文章展示了三个高价值场景：

- **热点地图 / 趋势雷达**：汇总平台趋势与运营经验，输出选题热度、渠道选择和分发建议。用户购买的是“下一步把精力投到哪里”的判断，搜索结果只是一项原料。
- **汇报 / 产品周报**：完成数据清洗、图表生成、协作原声整理、WIP 汇总和排期风险提示。价值集中在减少跨系统的信息搬运与组织对齐成本。
- **搜索规则挖掘**：把电商标题经验拆成热词、买家场景、痛点表达和关键词位置等可复用规则。隐性经验从“老师傅带徒弟”变成可执行、可传播的工作流。

三者的共同结构是 `数据获取 + 分析框架 + 领域经验 + 交付标准`。产品入口先展示“一键做同款”的成品，再让用户替换数据和上下文，降低了从空白聊天框定义任务、调 Prompt 和判断输出质量的门槛。官方文档也把 WorkBuddy 定义为能自主拆解、操作文件并交付文档、表格、PPT、数据分析等完整成果的办公工作台。

WorkBuddy 还直接承接腾讯的团队记忆能力：TencentDB Agent Memory 仓库已提供 WorkBuddy adapter（Responses API + 记忆注入），WorkBuddy 成为团队记忆的端到端宿主入口，机制见 [TencentDB Agent Memory 小节](#tencentdb-agent-memory团队记忆的产品与工程实践)。

#### 全家桶

* Google
* Microsoft
* ByteDance

### 公司内部提效

#### 常见场景

* 营销
  - AI 做营销创意，人再加工
  - AI 批量生产营销素材
  - 多语言翻译
* 客服/销售
  - 全 AI，适合本来没人做，AI 来补位
  - 半 AI，适合本来有人做，AI 来提效
* 办公
  - 公文撰写/总结/翻译
  - 知识库
    - 内部客服
    - 辅助决策
  - 情报分析
  - BI (business intelligence)
* 产品研发
  - 创意、头脑风暴
  - IT 研发提效

#### 寻找落地场景

##### 从越界使用发现需求：CodeBuddy 到 WorkBuddy

文章披露，CodeBuddy 在腾讯内部推广期间，有超过一万名产品经理、HR、运营等非研发员工持续用它处理非代码任务。非目标用户愿意忍受编程工具的高门槛，说明需求强度已经高到足以穿透产品边界；这比“用户说自己可能需要”更接近真实行为证据。

这条产品发现路径可以压成：

`垂直工具服务核心用户 -> 非目标用户持续越界使用 -> 聚类真实任务 -> 抽取通用执行能力 -> 用结果模板降低门槛 -> 新产品承接更大人群`

关键动作是观察越界用户反复完成哪些任务，并把高频任务重构为 WorkBuddy 的办公工作流；单纯把 CodeBuddy 的聊天框开放给所有岗位无法完成这一步。热点地图、汇报和搜索规则挖掘分别对应决策、协同和经验复用，都是产出价值明确、可以验收的办公任务。

判断越界使用是否值得发展为新产品，可以看四个信号：

1. **持续性**：用户是否已经形成长期使用；
2. **摩擦承受度**：即使工具不为自己设计，用户是否仍愿意绕路完成任务；
3. **任务聚类**：不同用户是否反复出现相似的输入、步骤与交付物；
4. **结果价值**：产物能否直接支持决策、协作、获客、收入或风险控制。

这个案例说明，早期产品边界既用于聚焦，也能充当需求探针。被排除用户的稳定行为不应被简单归为误用；它可能揭示底层能力已经越过原场景，并出现了新的 product-market fit 候选。

##### 业务流程解构

- 明确目标 ：确定解构的目标是什么，是否是提升效率、降低成本，还是增强产品或服务的质量。
- 分析现有流程 ：通过与相关部门和团队沟通，了解当前的业务流程，使用流程图、价值流图等工具。
- 收集数据 ：收集与流程相关的数据，包括时间、资源、瓶颈等，识别出目前流程中的问题和改进点。
- 识别关键环节：确定每个环节对业务结果的影响，识别哪些环节最能推动价值产生，哪些是浪费或低效的环节。

##### 绘制企业价值流图

- 识别关键流程：将企业流程分为不同的关键环节，如供应链管理、生产流程、销售等。
- 标记价值增值活动：明确哪些环节增加了实际价值，哪些是纯粹的支持性或非增值活动。
- 流程中的浪费：识别流程中出现的浪费，如等待、过度处理、运输、库存、动作等。
- 时间与资源：标注每个环节的时间、资源消耗，以及这些消耗如何影响最终的交付。
- 改进方案：通过价值流图，找到需要优化的环节，提出改善措施。

##### 识别大模型应用场景

- 数据驱动的决策：大模型可以帮助企业分析大量数据，提供更精确的决策支持，示例：通过AI分析客户数据，优化市场营销策略。
- 自动化与智能化：大模型可以应用于自动化任务，如智能客服、语音识别、图像识别等，减少人工成本并提升效率。
- 个性化服务：通过大模型实现个性化推荐系统，基于用户历史行为或偏好为其推荐个性化的产品或服务，提高客户满意度和转化率。
- 预测与优化：利用大模型对历史数据进行分析，预测未来趋势，优化生产计划、库存管理等业务环节。
- 业务流程改进：利用大模型分析当前业务流程中的瓶颈和效率低下的环节，提出改进措施，优化资源配置。

#### 案例

##### Manus：用真实工作改造 Agent 与组织

> 来源：hidecloud [《用 Manus 改造 Manus，AI Native 组织改造的实践和思考》](https://mp.weixin.qq.com/s/I_hNNAf7LFBf5nJ0rEJHig)（2026-10-26）；发现入口：[meng shao 的 X 转述](https://x.com/shao__meng/status/2114676494220013822)。已核对原帖与作者可见正文；团队规模、使用成本和效率描述均为作者自述，未独立审计，视频与图片中的具体交互未核验。

这个案例把“用 Agent 做事”和“改进 Agent 产品”接成同一条反馈链。作者观察到工程师将 Slack 需求原文交给多个 Codex / Manus Session，一人同时推进十几、二十个需求。更可迁移的变化是：当执行吞吐提高后，组织需要重新安排上下文、跨岗位交接、验证与决策，不能只增加并行 Session 数。

| 场景 | 原来的瓶颈 | 工作方式怎样改变 |
| --- | --- | --- |
| 研发 | 前后端分别理解需求，接口联调与排期反复消耗时间；多仓库限制 AI 看到全局。 | 用 Manus-mono 提供跨仓入口、规范与工具，让一位负责人推进各端实现；再逐步补齐本地验证、线上排查、发布与端到端测试。Mono 并未把代码物理合并为单仓，工程细节见[统一入口与验证链](./AI-Agent-Engineering.md#manus-mono统一上下文与逐步补齐的交付能力)。 |
| 产品 | 工程吞吐提高后，高质量需求供给成为新瓶颈；PM 改完代码交给研发，仍受交接和研发视角限制。 | PM 用 Agent 调研、选型、做 Demo 与界面，人在模型选择、产品/设计评审、有发布权的研发审码三个节点作判断。规范要求模型调用与成本修改先确认，强模型审核所有代码，支付等模块有专门规则。 |
| 市场 | 邮件、合同、审批、项目表格、投放后台之间反复搬运状态。 | 从监测合作内容何时发布开始，接入数据分析、历史复盘、合同/审批完成信号与后续推进。内部站对人是看板、日历，对 AI 是可调用工具集，数字同事由此进入真实业务流程。 |

**用演示对齐结果，再保留可检查的要求。**一位 PM 先让 Manus 测试十多个语音转文字模型，选型后按现有设计规范做 Demo，逐张检查用户场景图，再做成视频，继续完成网页与桌面端界面。文中的 PRV（产品需求视频）用几分钟交代使用场景、界面、点击行为、状态、特殊情况和实现逻辑，减少上下游反复解释。视频用于形成共同理解；涉及接口、异常条件与验收的要求，仍需能被实现和核对，不能仅凭演示顺滑判断完成。作者称约一半 PM 已能独立推进需求到上线，所有 PM 都提交过代码，设计师也开始参与实现；移动团队约 7 人负责 2 个产品、4 个 App，进度与网页端基本同步。这些是该团队的案例，不能推出岗位可以普遍取消。

**数字同事需要安排注意力，也需要吸收新策略。**其主“工作台”Session 处理入口与协调，具体任务拆到其他 Session 并行；Slack 消息先判断相关性，再区分立即打断与稍后处理。负责人将新讨论转交给它“学一下”，后续执行携带更新后的知识。文中还举了未被 @ 时提醒项目阶段、主动询问新功能适用范围、审核脚本或价格时检索历史的例子；这些是作者观察，未给出通用可靠性或权限实现的证明，最后拍板仍由人负责。

**把使用摩擦变成产品改进输入。**数字同事遇到内部站能力不足时，通过反馈接口提交需求，外部通知再触发 Manus Automations 开发任务，形成“使用工具 → 暴露缺口 → 提需求 → 开发 → 后续使用”的循环。触发任务只建立开发入口，不代表新功能已通过验收或获得发布权。它与 [Codex 的 dogfooding](#codex-产品工作形态tastedogfooding-与模型时机)相通：真实使用把痛点暴露为候选产品能力，收益仍要回到结果验证。

**Session 从个人对话变成协作对象。**作者称内部同项目成员默认可查看彼此 Session，进入别人的对话发言仍需批准，权限设计尚在完善；这不是已面向全部用户发布的能力。技术、产品和设计可围绕同一过程继续工作，减少临时追问。另一个总 Session 只汇集“需要本人决定的事、背景、阻塞和推荐方案”，人据此拍板。可迁移的产品问题是分别设计过程可见、参与发言、状态流转和行动授权；共享对话不自动扩大所有人的权限。

作者用 **Human on the loop** 描述人的重心：设规则、监督多个 AI、判断关键方法与结果，必要时介入并承担后果。前提包括愿意探索边界、主动消除重复劳动、扁平且能快速传播决策的组织；它补充了[完整问题所有权与组织土壤](./非技术知识.md#ai-builder完整问题所有权与组织土壤)，并不意味着所有企业都适合照搬。

成本必须带时间与分母：作者披露 **2026 年 9 月公司 AI 开销人均超过 1 万美元，少数个人达七八万美元**，并非每人固定消费或产品报价。他将支出解释为购买时间与注意力、使用强模型探索边界，并用自有产品的内部数据发现 Token 浪费。文中“近半年未听说因问题代码合入导致线上故障”是同事转述，缺少故障定义、样本与对照；“两年后降到数百美元”是预期，不能当成已实现 ROI。迁移时应同时记录端到端交付时间、人工复核与返工、线上质量、模型/工具开销及维护成本，判断净收益。

##### 产品实现者与端到端交付

> 来源：[晚点对话魏小康](https://mp.weixin.qq.com/s/kR_M-sK6IirIxUpWqoj9eg)，2026-11-12。以下为受访者的团队实践与组织判断，完整人才市场与培养争议见 [AI 人才定价、组织规模与成长机会](./非技术知识.md#ai-人才定价组织规模与成长机会)。

魏小康设想，在产品复杂度有限的前提下，约十人的产研团队以全栈人员为主，多数人同时承担产品工作，借助多个模型完成实现。他给出的效率机制包括 AI 编程提高实现吞吐，以及一个人覆盖产品、前后端后减少交接、会议和排期；其估计十几人可承担过去约两百人的工作、支撑千万日活业务，尚缺可比较的质量、运维与成本数据。

具体案例是为改善供需匹配，联动修改 B/C 两端字段、App、搜推策略、大模型对话策略、业务流程与数据库。他称两人讨论约五分钟，由一人半天完成发布，并对照大厂四五个团队、数十人参与、耗时两个月的情况。案例提示跨端上下文和完整问题所有权可能减少等待，但没有提供同一需求的对照、测试范围或发布后质量，效率倍数仍是自述。

随着 AI 执行加快，瓶颈转到人能否持续给出有价值的任务、审阅输出并决定采用。受访者鼓励非产研岗位也学习 AI 编程，以减少对产研排期的依赖；他用每月用满两个 Max 订阅、三个以上对应更强编排能力作为招聘线索。这是其经验筛选方式，额度消耗本身缺少任务价值、浪费、失败与返工的区分，适宜结合真实交付判断能力。

增长方面，他主张先确认投入产出（ROI）为正，再扩大资源投入。组织比较也保留大厂的合规、既有结构和激励约束。迁移这类实践时，需要同时核算模型订阅或 API、工具环境、人工审阅、维护和返工成本，并检查最终交付质量；访谈没有给出完整账单、同预算对照或通用团队人数上限。

* 智能供应链与需求预测优化
  * ![image-20250506150714634](./AI-Agent-Product&PE/image-20250506150714634.png)

* 智能客服
* 智能生产线

## 应用开发

### 基础能力

* 按格式输出
* 分类
* 聚类
* 持续互动
* 技术相关问题
* [面向人的创作](#agent-创作的几个要点)：围绕稳定目标探索不同方向，组合文字、图像、视频与交互环境，通过反馈、评审与减法收敛；面向理解的表达是其中一组能力

### 产品开发

* 技能点：
  * 懂业务（客户、需求、市场、运营、商业模式），懂怎么赚钱
  * 懂AI：AI的能力边界
  * 懂编程

#### 产品探索：能力窗口、需求信号与验证阶段

> 来源：ZF 编辑部 / Z Finance [《对话 Google Labs 负责人》](https://mp.weixin.qq.com/s/NEMsCmMQ19rty4Ueyn3HEQ)，2026-10-22，Nancy Gao 编译。原节目为 Lenny Rachitsky 对谈 Josh Woodward：[节目页](https://www.lennysnewsletter.com/p/why-every-company-now-needs-to-think)，2026-10-11；[原视频](https://www.youtube.com/watch?v=3I6QYkccd3o)。已读公众号完整渲染文字，并核对节目公开介绍与主题；未听完整音视频、读取付费逐字稿或独立验证全部业务数据。下文保留受访者经验，并将应用推导单独说明。

**技术跨过可用门槛，只是产品实验的起点。**产品团队还要找到值得解决的用户问题，观察真实反应，再决定继续、转向或扩大投入。Josh 将模型基准视为能力代理指标，但强调用户最终购买和使用的是具体价值；这不等于可以取消模型与产品的质量评测。

##### 追踪“几乎可行”的体验

与其等一次头脑风暴交出突破，不如持续试用模型，记录目前差一点能完成的体验：缺的是准确性、时延、可控性、成本，还是交互。能力变化后重新试验，再与真实问题匹配。它与 [Codex 的能力窗口和 parking lot](#codex-产品工作形态tastedogfooding-与模型时机)相通：暂时不可行可以搁置重试，不能把每个新模型演示都变成立项。

访谈给出的起点包括：NotebookLM 团队将英国议会辩论记录变成双主持人音频，让原本枯燥的资料出现新的消费方式；Whisk 的图像组合与后续动态创作让 Flow 的可能性更清晰。这些是受访者回顾的产品线索，不是公开的转化率或留存实验。面向未来的预测也应保留可被推翻的条件，且要走出团队熟悉的人群寻找行为变化。

应用时可把机会压缩成一张小卡，而不是再写一份大愿景：

| 问题 | 应保留的内容 |
| --- | --- |
| 谁在什么场景遇到什么问题？ | 现有替代办法、频率、损失与完成标准 |
| 原先为什么做不到？ | 能力瓶颈及可观察的过线条件，注明模型／工具版本 |
| 现在有什么新证据？ | 可重做的任务、失败样例、质量、时延和单次成本 |
| 做什么小实验？ | 一个能产生用户反馈的体验，以及继续、转向、搁置或停止的依据 |

这是对访谈方法的操作化，不是 Google 公开的内部模板。模型升级只改变可行性条件，不能代替用户问题或自动证明商业价值。

##### 按阶段选择需求证据

Josh 在早期原型展示中看用户是否专注、前倾、主动想用。他强调的是尚无稳定使用数据时的一手反应，不是用表情取代所有指标。将这种经验与已有 [YouMind 的 PMF 与增长纪律](#增长渠道服从产品载体和-pmf-阶段)放在一起，可以形成分阶段判断：

| 阶段 | 要回答的问题 | 证据与边界 |
| --- | --- | --- |
| 0→1 探索 | 是否击中了真实问题，值得再试？ | 原型观察、用户描述、主动尝试；惊讶和好评易受新奇效应影响，只是线索 |
| 1→10 验证 | 离开展示后，用户还会不会回来、完成任务？ | 将早期兴趣推进到真实使用、重复价值与付费等验证；这些是应用推导，访谈未给统一量化门槛 |
| 10→100 扩大 | 能否稳定交付并有效增长？ | 访谈明确提及漏斗、转化与 CPA；还应结合留存、服务能力和单位经济，不能继续只展示惊艳 demo |

要爱上问题，允许方案经历多次转型。访谈中的一个具体退出案例是：某个准备上线的 Gemini 功能，在早期数据与用户反馈不支持时，由 PM 主动建议不发布，负责人支持。它说明负面证据应能改变发布决定；团队热情耗尽也值得诊断，但不能只凭疲惫判定需求不存在。

##### 用短里程碑连接长期愿景

Josh 描述的节奏是多年愿景、约六个月路线图，以及从想法到有意义里程碑的 50–100 天。重点是为每一轮定义能改变判断的进展，不是承诺所有产品百天实现 PMF。里程碑可以是一个能力瓶颈被验证、一个用户任务真实完成，或一个方案被证据否定。

前沿探索与成熟产品打磨需要不同投入节奏，组织衔接见[实验室团队：探索独立性、专业深度与业务衔接](./非技术知识.md#实验室团队探索独立性专业深度与业务衔接)。冲刺后还要保留重新试模型、观察用户和自由构建的时间；持续满负荷会消耗下一轮机会发现所需的注意力。

实验并不因为原型便宜就没有成本。建设需要可试模型的环境、真实用户接触和结果记录；持续支出包括订阅／调用、推理与存储、集成维护、评估和团队注意力。访谈没有披露可用于复制的完整预算，不能把少人数或订阅支出当成已证实的低成本优势。

##### 产品形态与价值观也属于实验

访谈提出的消费机会围绕娱乐、消息交流、节省时间与金钱，以及真实世界的共同体验展开。它们是问题空间，不是已验证的需求清单。个人助手的统一输入框、主动与个性化能力，也应视为受访者描述的方向，不据此宣称相关集成已经对所有用户可用。

“一个输入框”意在减少模式切换，不必推出所有按钮、结果视图和状态都应消失。与 [YouMind 的交互判断](#应用层可积累的是上下文评测标准与交互)对照：让熟练用户表达复杂目标，与帮助新用户发现可完成任务，是不同问题；具体采用何种组合，仍需用户验证。

一万个独立应用，还是少数统一入口加大量生成体验，访谈并无定论。应检验发现、任务完成、复杂度、专业交互与信任，不能提前押定超级应用或碎片化。AI 整理大量反馈也仍是探索方向：汇总用户说过什么，不等于已经获得顶尖 PM 对问题、机会和取舍的洞察。

产品选择会表达团队的价值观。访谈把效率优化、修复细小体验问题和探索模型边界分别纳入奖励；这提醒团队同时保护新能力、持续可用性与服务成本，而不是只奖励发布数量或模型跑分。

#### 新基础能力：先用原型让潜在需求显影

> 来源：Frank Wang 玉伯《[Jev：离开 OpenAI 后，他做了一个不跟人聊天的 AI](https://x.com/lifesinger/status/2102764610109813192)》（2026-09-23）。文章依据 Latent Space 对 TypeSafe 联合创始人兼 CEO Diogo Almeida 的访谈整理；下述创业经历、产品判断和市场反馈来自嘉宾自述，未独立核验。

**对于一种新的基础能力，需求未必会以完整、清晰的句子提前出现在用户访谈里。**用户擅长描述已经经历的问题、现有流程和替代方案；当一种能力还没有共同语言、代表作品和稳定使用范式时，用户很难回答“你会拿它做什么”。先出现可操作的原型和作品，用户才可能把新能力类比到自己的任务，认出“原来我也需要”。

Jev 把这个问题具体化了。Diogo Almeida 认为，未来大量 AI 调用会来自代码，而非人与聊天框：代码管理确定的流程，模型在分类、排序、选择和条件判断等需要语义理解的环节介入。产品发布前，试用者中有一半以上没有理解它；理解的人觉得很酷，但商业采用仍显得遥远。发布后，开发者开始做出团队未预料的用途，有人主动要求更高调用额度，甚至询问能否借 GPU。需求从抽象描述变成了资源和行动承诺。

这条需求发现路径可以写成：

```text
新的基础能力
→ 能展示结果的代表性原型
→ 用户把结果迁移到自己的任务
→ 出现复刻、集成和越界使用
→ 聚类高频且高价值的任务
→ 用持续使用、付费和流程替代验证 PMF
```

原型与用户访谈承担不同职责：

| 方法 | 更适合回答什么 | 主要盲区 |
| --- | --- | --- |
| 用户访谈 | 当前任务怎样完成、哪里痛、谁负责、已有替代方案和损失多大 | 用户未见过新能力时，容易把答案限制在旧流程内 |
| 原型 / 作品 | 新能力能产出什么，能否触发用户的识别、类比和新用法 | “很酷”只说明想象空间被打开，不说明需求足够强 |
| 行为与承诺 | 用户是否复刻、接入工作流、持续调用、申请资源、付费或替换旧方案 | 早期样本可能偏向爱尝鲜者，需要看 cohort 与任务分布 |

因此，这不是闭门造车的理由。更可靠的做法是：访谈先找现有摩擦和约束；原型扩大用户能够想象的方案空间；再用真实行为筛选用途。证据强度大致从“觉得有趣”，依次上升到主动复刻、迁移到自己的任务、持续在后台调用、申请额度或算力、付费并替换旧流程。已有产品中的非目标用户持续越界使用，则是另一种相近信号，见[从越界使用发现需求：CodeBuddy 到 WorkBuddy](#从越界使用发现需求codebuddy-到-workbuddy)。

Jev 的案例还说明，新需求往往要等能力、成本和可靠性共同跨过阈值才会出现。文章以“单位美元智力”描述目标：单次判断足够便宜、快速且稳定后，软件才会在过去不值得调用模型的环节加入语义判断，并处理因成本过高而闲置的暗数据。是否真的跨过阈值，应在客户工作流中测任务正确性、无关输入扰动下的稳定性、延迟和成本；公开跑分或发布后的短期热度不能代替这些证据。

### Agent 创作的几个要点

主要来源：[Anshu Chimala — How to turn your AI into a world-class designer](https://www.lennysnewsletter.com/p/how-to-turn-your-ai-into-a-world)，2026-09-01。原文已核对引言、Discover / Define / Deliver 与 Technique 1–6 的可见正文、prompt 和关键前后图；Technique 7 起受订阅墙限制。以下按创作问题重组；Blender、ASD-STE100 与交互学习部分另附来源或标明应用推导，不把它们归为原文方法。

把 AI 设计组织成一个过程：**先制造差异，再形成明确方向，然后反复评审，最后删掉没有必要的东西。**可操作的问题是：怎样让模型探索不同方案，同时让方案仍然围绕一个清楚的目标？

三个要点相互配合：对齐用户目标，确定创作要解决什么；多元化的创作能力，扩大可用的表现手段；抽卡与多样性探索，提供可比较的候选。**面向理解的表达属于创作能力：用语言约束减少歧义，用视觉呈现关系与过程，用交互帮助用户形成判断。**创作的收敛依赖明确取舍，不能只靠多生成几次。

#### 一、对齐用户目标

**基础长程能力**：跨轮保留用户目标、已接受方向和排除项，把反馈落实到当前作品，再检查实际结果。每轮应知道正在修改哪个版本、保留什么、解决什么问题；后续评审使用对应版本的截图或实物，避免围绕旧结果迭代。这是对创作流程的工程化归纳。

先分清两类输入：

| 输入 | 需要明确什么 | 迭代方式 |
|---|---|---|
| 任务约束 | 用户要判断什么、执行什么，哪些信息与状态必须清楚，关键操作如何完成 | 相对稳定；改变时明确原因与影响 |
| 视觉方向 | 希望有什么感受，接受和排除哪些表达，参考作品中的哪些属性 | 允许探索、比较与调整 |

任务约束相对稳定，视觉方向允许探索，可以防止每次追求新风格时，顺便把信息结构也改乱。必要的内容、操作和状态应在不同候选中保持可比较。

**Human in the loop：把人的审美转成可执行的取舍。**先让 AI 提供很多简短方向，人表达反应，最后才展开实现。过早实现完整页面，会把探索成本变成重写成本，也容易围绕第一个结果不断修补。

原文的“工业控制面板”方向经过人的反馈进一步收窄：希望有触感、机械按钮和反馈的感觉；排除夸张、卡通式的拟物；组件要一致；灰色渐变太无聊，需要纹理和适量颜色。反馈逐步形成设计 brief，再据此生成初始页面。

引用参考时也应拆开属性。例如：“喜欢它的排版密度和节奏；不喜欢配色，也不想继承它的复古装饰。”这是一种局部借鉴的表达，避免把整张参考图当作复制目标。它是方法示例，不是原文的逐字引语。

**独立评审**：原文让实现者截图，再由新上下文中的 critic 评审画面，避免实现历史和自我解释主导判断。实际应用时，可同时给出稳定的任务约束、目标风格与参考质量标准，不让 critic 只凭画面猜测产品用途；实现细节和此前为设计辩护的理由不必带入。

反馈必须指向可修改的对象。例如：

| 观察 | 下一轮可修改的对象 |
|---|---|
| 主标题、产品演示和装饰同时争夺注意力 | 主次层级、大小、位置与装饰强度 |
| 文字区域与图形区域缺少明确的比例关系 | 版面分区、留白和视觉重心 |
| 四种强调色没有不同职责 | 颜色与操作、状态、内容类别之间的对应关系 |
| “复古”主要依靠字体，其他部分仍是默认布局 | 排版、间距、组件、材质与动效的一致性 |

这些是可操作反馈的示例。评审应同时检查整体构图和细节，用参考图校准质量尺度；参考图是基准，不是照抄目标。原文以独立评分达到 9/10 作为一种停止条件，但模型评分不代表用户任务成功、可访问性或性能已经通过验收。先做一两轮，观察反馈是否收敛，再决定是否继续，避免无止境地追分。

**减法交付：卡路里应用的实际改写轨迹。**作者先要求简洁、极简，初稿仍有粉色光晕、随机高亮、冗余标签和留白，以及过度定制的控件。于是进一步要求：让食物以图片网格为中心组织；删除渐变、光晕与不必要的容器；向原生组件的克制表达靠近。

初稿：

![卡路里应用初稿：粉色背景光晕、分散的食物标签与定制控件](./AI-Agent-Product&PE/lenny-calorie-design-before.png)

减法迭代后：

![卡路里应用迭代后：食物图片网格、收紧的文字与更克制的组件](./AI-Agent-Product&PE/lenny-calorie-design-after.png)

两图来源均为上述原文 Technique 6。变化集中在视觉组织：食物图像成为浏览入口，装饰减少，文字更紧凑，控件更克制。作者接受了这个方向；这是其视觉判断及选取的前后图，没有用户任务成功率或 A/B 实验。两图中的热量数值也不是改进指标。

减法要保留任务所需的信息与入口。删除某些重复标签，不等于所有文字都多余；向原生组件靠近，也不等于所有产品都应采用同一种审美。更一般的检查是：每个元素是否帮助理解、操作或形成有意义的视觉表达，是否与其他元素争夺注意力。

#### 二、多元化的创作能力

扩大可用的表现手段，才能探索不同类型的作品。只有 coding 时，实现容易集中于布局、渐变和基本图形；增加图像、视频与三维工具后，可以在相同目标下选择不同载体。工具更多也意味着更多审校、修改和运行成本，应按需要组合。

| 能力 | 适合承担什么 | 需要核验什么 |
|---|---|---|
| 语言组织与表达约束 | 说明事实、定义术语、组织论证与操作步骤 | 对象、条件、动作与失败路径是否明确，精炼是否改变原意 |
| Coding：HTML / CSS / Canvas / Shader | 信息结构、组件、交互、规则驱动的图形与效果 | 实际操作、响应式、状态与性能 |
| [设计顾问模型：Juice-1](#设计顾问模型juice-1-的取舍评测与交付) | 生成设计方向、页面候选与可供主 Agent 采用的视觉参考 | 审美评测与真实任务质量的区别、集成成本、图片依赖与公开边界 |
| [Blender：可编辑的三维场景](#blender把三维场景变成可编辑的创作资产) | 建模、Geometry Nodes、材质、相机、动画；从同一场景生成不同机位和灯光下的视觉资产 | 场景结构、尺寸、材质、镜头及版本兼容，不能只验一张渲染图 |
| 生图 | 风格概念、插画、产品视觉和纹理等资产 | 内容与构图是否符合 brief，细节和文字是否准确 |
| 生视频 | 循环视觉元素、时间变化、关键状态间的过渡 | 跨帧一致性、首尾衔接、压缩和播放体验 |

##### 设计顾问模型：Juice-1 的取舍、评测与交付

Juice-1 把「设计判断」做成主力模型可以调用的专门能力。Pietro Schirano 在[发布帖](https://x.com/skirano/status/2128907172826288167)中称它为 design taste model；[官方宣言](https://tryjuice.ai/manifesto)明确说，目标是充当设计顾问，由其他模型在需要时调用，而不是替换日常主力模型。这里的 taste 可以理解为：在目标、内容、排版、图像与交互之间做有辨识度且一致的取舍，不能只靠增加装饰判断。

作者的论证是：设计不止像素和网格，更在于形成想法、做出选择；通用模型虽然能力提高，作品仍容易落入平均化的表达，因此需要专门训练设计判断。宣言进一步声称，Juice 训练时看过很少的设计，也在其内部评测中领先前沿模型。前者是作者对通用模型与自身训练方法的解释，后者是厂商自测；已读资料没有给出可复现的训练配方、数据构成、权重或足以独立核验「首个」的证据，不能据此确认少量数据如何产生设计能力。

**可迁移的工作方式：主 Agent 保持任务连续性，设计顾问提供候选，独立评审帮助收敛。**官方研究预览应用支持浏览社区作品、复制代码和借鉴设计；[Agent 接入文档](https://tryjuice.ai/platform/docs/agents.md)则让主 Agent 取得设计结果后继续完成用户需求。官方推荐广泛调用 Juice，是其产品使用建议；实际是否调用，应由任务是否需要视觉探索、额外成本和结果可用性决定。

例如，为社区花园制作网站，可以先固定志愿者报名、种植日历、照片浏览三项任务，再要求不同信息层级和视觉方向，比较哪种方案让报名入口更容易被找到。这是基于官方测试题的使用示例，不是已实测的产物。采用某个方向后，主 Agent 仍要接好表单、真实数据、路由和各种状态，并按前文的独立评审方法检查画面与任务；漂亮的页面参考不自动完成产品工程。

###### Slop Off 测量什么

[Slop Off](https://tryjuice.ai/slop-off) 是官方内部设计评测。slop 在这里指模式化、粗糙或缺乏判断的生成痕迹。页面称，每项都是一次生成（one-shot），没有从多次结果中择优（best-of-n），也不使用额外 skills；再由另一个模型检查这些痕迹。

- **82% 是评审模型与专家设计师在区分好页面和弱页面时的一致率。**它不是 Juice 的胜率，也不是设计任务成功率。
- 页面列出 Juice、Claude Opus 5.5、GPT-6.2 Astra、Gemini 4 Carbon、Muse Spark 1.3，并展示 14 个网站、3 个 Web 应用和 6 个 iOS 界面的题目。这 23 项是公开展示的范围，不能当作完整评测样本数。
- 已读说明未提供完整的缺陷判定规则、专家人数与一致率计算细节、置信区间、训练与测试重叠检查、跨随机种子的稳定性或等成本对照。因此，厂商的领先结论不能直接推广到全部设计任务。

一次生成的比较有助于观察默认输出，但真实工作流还包含提示词、参考图、多个候选和反复修改。内部「少 slop」评分也不等于用户能完成任务、品牌一致性、可访问性、移动端适配、性能或上线质量。本次已读评测正文和题目；图表像素、各模型实际产物与发布视频未完成视觉核验，因此不记录各模型的具体图上分数，也不把题目要求写成模型已实现的效果。

###### 接入、成本与失败恢复

以下按 2026-12-07 读取的官方文档记录，属于接入方案，未安装插件、授权账户或运行付费生成。

| 路径 | 前提与配置 | 需要承担的工作 |
|---|---|---|
| Playground | 登录官方平台，在 Playground 填写提示词并运行，不需要 API key | 人工比较与导出，适合先验证方向；重跑会创建新的生成任务 |
| 主 Agent 调用 MCP | 官方提供 Streamable HTTP 端点 `https://api.tryjuice.ai/mcp`；交互式连接走 OAuth 2.1，无人值守场景可用 `JUICE_API_KEY` | 配置客户端连接和凭据，限制何时调用，接收结果后继续实现与验收 |
| 自有程序调用 API | 服务端保存 `JUICE_API_KEY`，请求 `https://api.tryjuice.ai/v1` | 实现异步状态、幂等重试、并发控制、资产保存和预算记录；凭据不放前端 |

Playground 和 API **都扣 credits**，不需要 API key 不代表免费。[Playground 说明](https://tryjuice.ai/platform/docs/playground)已确认这一点；本次未取得可核验的固定单价、实际账单或生成耗时。费用至少受生成数量和重跑次数影响；API 的 token、图片用量字段不能自行换算成美元。`402` 错误可能返回每项设计的估算费用，但估算值也不是固定报价。多方向探索还需承担人工筛选、主模型后续实现与评审、图片归档和存储成本；没有依据估算节省多少时间或费用。

[Generations API](https://tryjuice.ai/platform/docs/generations.md) 的最小运行过程是：创建任务，等待或查询状态，完成后获取 `artifacts.html` 和 `artifacts.assets`，检查警告，再交给主 Agent。单次 `count` 为 1–4；可以附最多 4 张参考图、引用最多 5 个已有生成结果。记录实际返回的 `model`；`juice-latest` 是会变化的别名，不能只保存这个别名作为版本证据。`seed` 有助于得到近似结果，但图片不受它控制，不能保证完全复现。

状态与异常需要分开处理：

- 正常流程为 `pending → processing → completed / failed / canceled`。等待请求超时，只表示这次停止等待，不等于任务失败；官方建议每 2–5 秒查询一次，终态即停止。`wait_timeout_ms` 虽允许填写至 290,000 ms，实际受账户上限约束，默认最多等待 60,000 ms。
- HTTP `200` 可能包含 `status: failed`，必须检查任务状态；`completed` 也可能伴随截断、提前停止或部分图片仍为占位图的 `warnings`。成功拿到 HTML 不等于可交付。
- 创建请求使用 `Idempotency-Key`，网络失败或服务端错误后复用原键，避免重复建任务。`429` 按 `Retry-After` 等待；默认账户最多同时有 12 个排队或运行任务，包含 Playground。`400 / 401 / 402 / 403 / 404 / 409 / 413` 不能原样盲重试，应先修正参数、权限、余额或状态问题。
- 任务默认最长运行 60 分钟；服务中断后的重新运行最多计 4 次，超过后以 `INTERRUPTED` 失败。这是平台限制，不是承诺的常见交付时间。取消任务、删除任务、关闭公开分享是不同操作，不能互相替代。

上述恢复边界见[错误与限制](https://tryjuice.ai/platform/docs/errors-and-limits.md)。对于偶发视觉需求，可以先人工验证少量方向；只有调用频率和集成收益明确时，再承担 MCP 或 API 的持续维护。

###### HTML、图片与公开边界

官方把产物称为一个 self-contained HTML document，但图片仍由独立 URL 托管，列在 `artifacts.assets` 中。因此，**保存 HTML 并不等于保存了完整、可离线的作品**。长期保留时要下载图片，保存映射，修改页面引用，再验证布局、图片加载和交互；嵌入产品时应在受限的沙箱中预览生成页面，随后按工程规范集成。[图片与保留规则](https://tryjuice.ai/platform/docs/images-and-retention.md)

还有两层不同的公开边界：任务默认不公开分享，`share_url` 为 `null`，需要单独的 share 操作；生成图片的 URL 却是无需认证、知道地址即可访问的公开地址。公开分享链接不列入目录，并请求搜索引擎不收录，但这不构成收件人鉴权。不能把「没有分享页面」理解为「图片受账户权限保护」，也不能把授权生成推导成授权上传内部截图或公开结果。[分享规则](https://tryjuice.ai/platform/docs/generations.md#share-the-design)

任务、设计和图片默认一直保留到主动删除，`expires_at` 为 `null`。删除会移除提示词、标题、设计和图片，只留下标识、时间与用量等简短记录；已缓存图片可能继续显示最多一小时。调用日志保留 90 天，记录操作、状态、耗时、IP 与 user agent，官方称不保存请求正文。这些保留规则不能代替对训练用途、数据处理协议或企业合规要求的另行核验。

这个案例体现的能力分工是：设计顾问扩大有判断的候选空间，主 Agent 将方向落到工程实现，人或独立评审检查具体任务和质量。是否值得采用，最终仍要看同一 brief 下的可用结果、修改成本与实际费用。

##### Blender：把三维场景变成可编辑的创作资产

**Blender 为 Agent 增加的是构造、修改和渲染三维场景的能力。**作品可以保留对象、几何、材质、灯光、镜头与动画之间的关系，再从同一场景生成图片、视频或供交互引擎使用的资产。后续修改可以落到具体对象和参数：保留形状换材质，保留场景换机位，保留角色调整动作，而不必每次重新描述整幅画面。

Blender 是覆盖建模、绑定、动画、模拟、渲染与合成的三维创作软件。不同能力在同一制作流程中配合，Agent 可以组合调用；完整作品的质量仍取决于建模、构图、材质、动作和评审。[官方能力总览](https://www.blender.org/features/)

| 创作能力 | 可以直观看到什么 | 保留的可编辑对象 |
|---|---|---|
| 建模与雕刻 | 产品外形、人物、建筑、空间和局部细节 | 网格、曲线、修改器与对象变换 |
| Geometry Nodes | 改楼层数、阵列密度、分布规则，生成一组相关变体 | 节点图、输入参数与生成规则 |
| 材质与灯光 | 同一物体呈现玻璃、金属、粗糙表面，或不同环境下的观感 | 材质节点、贴图、灯光与环境 |
| 相机与渲染 | 同一场景生成多个机位、景深与构图版本 | 相机、镜头、渲染设置 |
| 绑定与动画 | 角色动作、表情、机械运动、镜头运动 | 骨骼、关键帧、约束、驱动器与形态键 |
| 模拟 | 布料、刚体碰撞、烟火、流体等随时间变化的效果 | 初始状态、模拟参数与缓存 |
| Grease Pencil、合成与剪辑 | 在三维空间组织二维绘画，叠加图层、效果与镜头 | 笔画、图层、合成节点和剪辑序列 |

例如，约束可以让一个对象跟随另一个对象；驱动器可以让一个属性随其他属性或表达式变化；形态键用于控制形变。它们把动作关系留在场景里，便于连续修改。[动画与绑定](https://www.blender.org/features/animation/)、[模拟](https://www.blender.org/features/simulation/)、[Grease Pencil](https://www.blender.org/features/story-artist/)

**《Charge》：从成片反看完整的创作流程。**[官方项目页](https://studio.blender.org/projects/charge/)把它定位为 Blender Studio 第 14 部开放电影，一部约三分钟、受游戏过场与实时演示启发的动作短片，目标包括写实表现和交互式 PBR 工作流。PBR 指基于物理的材质与光照表达，并不意味着画面中的所有运动或剧情都经过物理验证。

![Blender Studio《Charge》项目页：人物、机械结构、雾、光照与镜头共同构成场景](./AI-Agent-Product&PE/blender-charge-project.png)

图为官方项目页截图。复杂机械结构、人物尺度、雾与局部亮光共同建立了空间感；这类结果来自几何、材质、灯光、相机和后期的配合。公开图库目录还列出机器人建模转台、材质测试、Eevee 灯光测试、动画过程、参考与成片对照，以及基于 Geometry Nodes 的烟火效果。图库为理解中间产物提供了入口；本次核对了项目介绍与目录，没有据此声称完整观看成片或读取订阅制作文件，更不能将专业团队的成片当作 Agent 自动完成同等作品的证据。

**场景是有关系的数据，不只是一张图。**可以用下面的对象关系理解 `.blend` 创作源文件：

| 对象 | 承担什么 | 修改举例 |
|---|---|---|
| Scene、Collection、Object | 组织场景、对象及其位置、旋转、缩放等关系 | 把产品与背景分组，只移动产品 |
| Mesh / Curve 等数据 | 定义形状；对象可引用这些数据 | 修改瓶身轮廓，或复用同一窗户模型 |
| Material、Texture、节点图 | 定义表面与着色关系 | 保留几何，将瓶身改为磨砂玻璃 |
| Light、World、Camera | 定义照明、环境与观察方式 | 改主光方向、焦距或相机位置 |
| 动画数据、约束、驱动器 | 定义属性怎样随时间或其他状态变化 | 让镜头环绕产品，让门围绕铰链转动 |

这种组织使“模型＋生成规则＋镜头”成为可重复修改的创作资产。同一建筑的楼层数可以由规则改变，材质与灯光可以独立调整。渲染把选定时间、机位和设置下的场景计算成图像；源场景保留了继续修改这些条件的能力。

**Geometry Nodes：把生成方式留成规则。**[官方 Fields 文档](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/fields.html)区分了传递／改变几何的数据流，与在几何元素上求值的 field。field 可以理解为待求值的函数：接到实际使用它的节点后，才根据对应几何、点／面等属性域取得输入并逐元素计算。

![Geometry Nodes 官方示例：Position 和 Index 组成 field，由 Set Position 在几何上下文中求值](./AI-Agent-Product&PE/blender-geometry-nodes-fields.png)

图中，上方几何流从 Group Input 经 Set Position 到 Group Output；下方 Position 与 Index 经 Scale 计算，接到 Set Position 的 Position 输入。它描述“怎样计算每个点的位置”，并非预先列出所有点的最终坐标。同一 field 在不同几何上下文中可能得到不同结果，不能只看节点名字就认定输出相同。

建筑生成器可以把楼层数、开间、窗户和阳台规则暴露为参数，再据此重复与分布几何。Agent 因而可以调整一组有含义的输入，生成可比较变体；这需要先有相应节点图或生成逻辑，不是 Blender 自动理解任意自然语言就会出现这些参数。

**一次实际参数迭代：建筑变体与灯光切换。**[创作者演示](https://proceduralbuildings.chirostudio.xyz/)将 Blender Geometry Nodes 的建筑生成逻辑与资产移植到 Three.js；[读取版本的移植说明](https://github.com/achrefelouafi/ProceduralBuildingsThreeJS/blob/6c19f1b1f14408353989ad26cda27f1e1ede5e91/README.md)说明了工程路径。以下记录来自实际操作网页演示，运行环境是移植后的 Three.js 页面。

该版本的 README 区分两条路径：法式建筑把模块网格导出为 `kit.glb`，再用 TypeScript 实现四个生成图；纽约与中式建筑导出节点图，由专门实现的浏览器求值器执行。材质仍有省略或近似项。这说明跨工具组合还需要资产、生成规则与运行时实现配合，不能只传一个模型文件就期待保留所有控制。实现范围与一致性是作者说明，本次实际操作覆盖法式建筑的楼层与灯光参数。

| 状态／操作 | 实际读回与可见结果 | 能说明什么 |
|---|---|---|
| 初始 `floors=3`、`Architectural` 灯光，自动环绕开启 | 生成建筑，界面显示相应参数 | 初始场景与参数可对应 |
| 关闭自动环绕，把 `floors` 改为 `2` | 界面读回 `2`，建筑重复楼层减少 | 几何可以按显式参数更新 |
| 尝试把 `floors` 改为 `1` | 界面仍读回 `2` | 当前演示对输入有限制，不能把请求值当作已接受状态 |
| 保持 `floors=2`，灯光改为 `Midnight Noir` | 参数仍为 `2`，照明与环境观感变化 | 形状参数与照明可以分别控制 |

`floors=3` 与修改后的 `floors=2`：

| 初始参数 | 修改后 |
|---|---|
| ![Three.js 移植演示，floors 为 3](./AI-Agent-Product&PE/blender-building-floors3.png) | ![同一演示，floors 为 2，自动环绕已关闭](./AI-Agent-Product&PE/blender-building-floors2.png) |

继续切换到夜间灯光：

![保持 floors 为 2，灯光预设切换为 Midnight Noir](./AI-Agent-Product&PE/blender-building-midnight.png)

三图均为上述演示的实际截图。初始截图仍在自动环绕，前后机位有差异，不能把全部像素变化都归因于楼层参数；界面读回与楼层重复结构提供了直接观察。这些操作没有构成性能基准，也没有验证任意 `.blend` 文件可以直接在浏览器运行。

**Agent 如何操控：先读对象，再改参数，再看结果。**Blender 的 [Python Quickstart](https://github.com/blender/blender/blob/3f4216e1bad1e76e9c2d4a00b4a9d09954593f47/doc/python_api/rst/info_quickstart.rst)给出三类需要分清的接口：

| 接口 | 用途 | 操作时需要明确什么 |
|---|---|---|
| `bpy.data` | 访问对象、场景、网格、材质等数据块 | 修改哪一个已命名对象或数据，是否共享该数据 |
| `bpy.context` | 读取当前场景、活动对象、选择等上下文 | 当前上下文是否与任务预期一致，不能把选择状态当作固定事实 |
| `bpy.ops` | 调用界面工具对应的操作 | 当前模式、区域与对象是否满足操作条件；`poll()` 不通过时操作会失败 |

Agent 可以通过在 Blender 内执行 Python 来读写场景、构造节点、设置材质与镜头，并触发保存或渲染。脚本要使用明确的对象与参数，必要时核对上下文；“没有报错”只说明执行结果的一部分，不能代替观察画面和检查资产。

下面是应用到 Agent 创作的流程推导，并非《Charge》的实际自动化流程：

```text
明确目标、审美、交付格式和预算
  → 载入或建立场景，记录对象与可调参数
  → 用简化模型和低成本预览检查轮廓、比例、镜头
  → 根据画面反馈修改几何、材质、灯光或动作
  → 检查多机位与关键帧，保留通过评审的版本
  → 提高所需的渲染质量，导出并检查最终产物
```

例如，目标是展示产品结构时，先验收部件关系与镜头可见性，再投入材质与灯光；目标是角色动作时，还要检查动作连续性与穿插。每轮反馈应落到具体对象或参数，保留版本、设置和预览，避免只靠重新描述目标反复生成。

**与生图、生视频和网页组合：明确控制留在哪一层。**

| 交付方式 | 保留的控制 | 适合怎么组合 |
|---|---|---|
| 保留 Blender 源场景 | 继续修改几何、材质、灯光、镜头、动画等 | 生图辅助概念与纹理，Blender 承担空间、机位与一致的对象关系 |
| 渲染图片／视频 | 成品保留已选定的机位、光照与时间轨迹 | 网页展示、产品视觉、固定镜头、循环片段或视频进度交互 |
| 导出到实时引擎／网页 | 控制取决于导出内容、目标格式与运行时实现 | 代码承担交互；需要实时改变的生成规则另行移植，不能假定整个 Blender 场景逻辑都随资产导出 |

预渲染视频适合固定动态片段，但改背景、任意机位或光照通常需要重新制作。实时场景可以把部分控制交给用户，同时增加资源体积、渲染性能与兼容性要求。前述 Three.js 案例证明了一条具体移植路径，不能推广为自动加载任意 Blender 工程。

**成本与验收：源场景、画面、交付环境一起检查。**[官方渲染说明](https://www.blender.org/features/rendering/)将 Cycles 定位为基于路径追踪的制作渲染器，并介绍 EEVEE 的实时预览用途；两者的画面和支持边界不应假定完全一致。复杂几何、模拟、采样、分辨率和帧数都会影响计算与等待成本，适合先预览、后投入最终质量。

交付时既检查构图、比例、材质、遮挡、动画连续性，也检查场景能否重新打开、资源是否齐全、目标环境是否能正确使用。`.blend` 可以引用外部贴图与其他资源；[Pack Resources](https://docs.blender.org/manual/en/latest/files/blend/packed_data.html)能打包符合条件的资源，但不能打包所有外部文件。版本、依赖和模拟缓存等也应随实际工程核对，不能只交一张好看的渲染图就认为可编辑资产已验收。

本节依据官方功能页、Fields 文档、固定 commit 的 Python Quickstart、《Charge》公开项目页与图库目录，以及实际操作的建筑网页演示整理。未在本机安装或运行 Blender，未独立复现完整制作流程，也未核验作者关于移植一致性或性能的全部主张。

##### 面向理解的表达：按目标选择形式

Agent 的表达能力包括三件事：**把话说清楚，把关系与过程呈现出来，让用户通过操作理解机制。**它们属于同一套交付设计，可以组合使用；选择依据是用户需要理解什么，而不是生成工具支持什么。

| 表达方式 | 适合解决的问题 | 交付形态 | 验收重点 |
|---|---|---|---|
| 精炼语言 | 结论、条件、步骤容易被长句与术语淹没 | 简明说明、操作步骤、对比表 | 用户能复述结论，知道适用条件与下一步 |
| 寓言与隐喻 | 抽象概念的关系与因果难以形成直觉 | 故事中呈现机制，临近结尾揭示概念，再解释映射 | 情节保留关键条件，隐喻边界明确；模板见[用寓言解释研究生水平概念](#用寓言解释研究生水平概念) |
| 生图／生视频 | 空间关系、结构或时间变化难以仅靠文字想象 | 示意图、分镜、过程演示 | 标签、方向、顺序与事实一致，示意和实测有明确区别 |
| HTML / Game / Mini-World | 用户需要尝试选择、改变变量、观察后果 | 交互页面、规则游戏、小型模拟环境 | 用户能先预测、再操作、解释结果，并迁移到新情境 |

##### 表达约束：用 ASD-STE100 减少读者猜测

**作者少一点表达自由，读者就少一点猜测。**对 Agent 创作来说，可以把“约束表达，使读者可理解”视为一种原子能力：先明确事实与术语，再约束用词和句法，最后检查歧义与技术含义是否保留。它可与生成、评审和改写组合使用。

[ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/about_STE.html) 是面向英文技术文档的受控自然语言标准，由写作规则与受控词典组成。Issue 9 发布于 2025-01-15，包含 **53 条写作规则，分为九类；词典列有 875 个批准词、1274 个不批准词条及其替代表达**。九类分别涉及词语、名词组合、动词、句子、操作说明、描述性写作、安全说明、标点与词数、写作实践。875 个词是通用表达的基础词汇，专业内容另有技术名词、技术动词的受管理使用路径，并非只能用这 875 个词解释一切。参见[标准原文](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf)、[官方 FAQ](https://www.asd-ste100.org/STE_faq.html)。

技术操作说明尤其需要消除四种猜测：

- 同一个部件，前后是不是用了同一个名字？
- 这句话是在说明一种可能，还是要求读者执行操作？
- 条件限制的是前一个动作，还是整个步骤？
- 应该先做什么，出现异常后又该做什么？

STE 的取舍是：**宁可重复正确的名称，也不要让读者判断两个名称是否指向同一对象。**这种重复有助于执行与核对。

**词汇约束：批准的是“词＋词性＋含义”。**通用词在词典中出现，并不表示它的所有日常用法都获准。要逐项检查批准状态、所用词性、具体含义。词典同时给出批准含义或替代词、STE 例句、非 STE 例句，不能只截取第一列当作简单词表。

例如，`test` 获准作为名词，不能据此把它当一般动词使用；可采用 `do a test` 这样的结构。`AGENT` 的批准含义是执行某种用途的一类材料，例如清洁剂，并不自动覆盖“AI 智能体”。AI agent 需按领域技术名词的规则处理。[词典说明，PDF 第 131–147 页](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf#page=131)

| 用词路径 | 检查与管理方式 |
|---|---|
| 通用词 | 查词典 → 查批准状态 → 查词性 → 查具体含义 |
| 技术术语 | 确认符合技术名词或技术动词类别 → 纳入项目术语表 → 保持含义和使用方式一致 |

![ASD-STE100 选词流程：检查词典、批准状态、词性与词义；技术术语进入项目术语表，替代词可能要求重写句子](./AI-Agent-Product&PE/asd-ste100-word-selection.png)

图源：[Issue 9，PDF 第 144 页，印刷页 2-0-16](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf#page=144)。绿色路径表示满足条件后可以使用；红色路径表示当前用法不可直接采用；技术名词／动词有独立检查与术语表路径。图中的替代过程也有分支：替代词与原词词性相同时，可以在保持含义的前提下替换；词性不同时，需要改变句子结构。改写不总是逐词替换。

**句法约束：减少需要同时判断的对象、条件和动作。**

| 文本用途 | 标准中的典型要求 |
|---|---|
| 操作说明 | 每句最多 20 个词；使用命令形式；通常一句一项指令，同时发生的动作有例外 |
| 描述性文字 | 每句最多 25 个词；每段一个主题，最多六句 |
| 名词组合 | 通常不超过三个词；较长的正式技术名称有专门处理方法 |

前提条件应紧邻它约束的动作，执行顺序要清楚。必要的冠词、连接词和限定信息必须保留，不能为满足词数把句子压成电报式短语；具体词数还需按标准的计数规则核对。[操作说明规则，PDF 第 87 页起](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf#page=87)

下面是软件操作的教学例子，不是标准原句：

> After validating the export, remove the temporary files and restart the service if necessary.

读者仍需猜测：由谁验证、验证什么，`if necessary` 约束重启还是也约束删除，何时算“必要”，验证失败后怎么办。拆短句只能解决一部分问题，还要补齐条件和执行标准。**“需要时重启”即使只有五个字，也仍然可能是一条不完整的指令。**

**语义约束：简化语法必须保留技术含义。**STE 要求使用主动语态，但在描述性文字中，施事者未知时允许被动语态。标准给出的例子是：

> During transmission, the data was corrupted.

这句话只说明数据在传输期间损坏。若改成：

> Transmission corrupted the data.

就把时间背景改成了因果判断，断言“传输导致损坏”。原句没有提供这个原因。AI 改写也不能为了流畅、直接，就补出未经确认的主体、原因或责任归属。[原例，PDF 第 72 页](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf#page=72)

复杂动词结构与 `-ing` 形式同样需要按功能判断；标准允许特定技术名词与修饰结构，不能扫描到字符就一律删除。表达约束的验收包括“原有含义是否保持”，不只是词句是否变短。

**信息职责：步骤、备注和安全提示各自承担明确任务。**备注不能承载操作指令、要求或限制。例如，“只有备份验证通过后，才允许删除原始数据”决定操作是否有效，应进入正式步骤或相应安全说明，不能只放在备注里。

一个可直接用于审查的方法是：**遮住所有备注，重新读步骤，检查是否仍能正确执行。**如果不能，就把缺失的必要信息提升到对应步骤，再检查一次。安全提示也要说明具体的避险动作及违反要求的后果；“小心操作”仍把判断留给了读者。[备注检查方法，PDF 第 93 页](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf#page=93)

**完整改写：把业务规则变成可执行说明。**假设规则已经明确：导出成功且数据核对一致时，删除源文件；任意失败都保留源文件并停止操作。

含糊的写法：“导出并检查文件后清理源文件。必要时保留原始数据，详见备注。”其中“检查”“清理”“必要时”均没有给出足够的执行标准。

可改为：

1. 导出文件。
2. 如果导出失败，保留源文件并停止操作。
3. 比较导出文件与源文件中的数据。
4. 如果无法完成比较或数据不一致，保留源文件并停止操作。
5. 如果数据一致，删除源文件。

对应的英文结构如下。条件内的多个动作明确归入同一分支，避免把 `Stop the procedure` 写成无条件执行。此例展示表达结构，未逐词做完整 STE 合规认证。

```text
1. Export the file.
2. If the export fails, do these steps:
   a. Keep the source file.
   b. Stop the procedure.
3. Compare the data in the exported file with the source file.
4. If you cannot complete the comparison or the data is different, do these steps:
   a. Keep the source file.
   b. Stop the procedure.
5. If the data is the same, delete the source file.
```

改进包括：把“清理”落实为“删除”，把“检查”展开为明确的比较对象；条件靠近受约束动作，失败路径进入步骤，源文件与导出文件始终使用稳定名称。真实系统仍需定义数据一致性的判断方法，例如逐条比较、校验值或指定字段比较。语言规范无法替技术作者决定判据。

**应用到 Agent 文档：术语、执行信息、正确性分别检查。**

| 检查对象 | 在 skill、AGENTS.md、CLI 文档中的应用推导 |
|---|---|
| 术语一致性 | `candidate`、`ranked`、`published`、`completed` 若表示不同状态，就分别定义；同一状态始终使用同一名称，不能因“已发布”推断“用户已读完” |
| 执行信息完整性 | 写清执行者、前提、操作对象、成功判据与失败处理；操作按顺序写，关键限制在执行路径上直接可见 |
| 表达与技术正确性 | 先检查词义、句法和术语，再核验操作、权限与因果证据；表达受控不代表技术正确，STE 本身也不定义 Agent 权限或生命周期 |

面向中文创作，可以借鉴：一句承载一个主要判断或动作，首次出现时解释术语，用具体动词替代套话，先给结论再给必要依据，把条件、例外和不确定性放在对应结论旁。精炼时保留限制条件、单位、关键证据和失败处理。英文的 20／25 词限制不能直接换成中文字数；要求英文符合 STE 时，也必须按规则、词典与领域术语逐项检查，一句“使用 ASD-STE100”不能替代合规校验。

例如，“在业务流量持续高位运行、资源侧未获得有效扩充的情况下，可能产生一定程度的请求积压”，可改为：“如果请求持续到达，且到达速度超过处理速度，等待队列就会增长。”这是简化模型下的中文示例，不是 STE 合规样例；实际系统还需交代队列容量、拒绝和超时规则。写作者提前消除歧义，读者才能把注意力用于执行和理解技术内容。

本节核对了 Issue 9 的引言、九类规则清单及上述机制的详细说明、词典使用指南与选取词条，未穷举审查全部词条。中文改写及 Agent 文档应用是基于标准的推导。

##### 生图与生视频：让结构可见，让过程可追踪

**图像侧重同一时刻的关系，视频侧重随时间发生的变化。**解释组成、位置和比较时，可用结构图、剖面图或并排对照；解释操作、运动和状态演变时，可用分镜或短视频。精确的数据图表、公式和流程图优先用可核验的绘图工具制作，生成式图像适合辅助场景呈现与形象化解释。

生成前先确定要传达的事实、对象关系和关键帧，再选择工具。生成后检查文字、数值、箭头、比例与跨帧一致性。教学画面中的装饰不能改变因果关系；生成的示意或模拟不能冒充实验记录。视频保留字幕、暂停与关键帧说明，用户应能回看关键变化。

Lenny 原文 Technique 5 给出两种视频用法：

1. **循环的局部视觉元素。**让玻璃物体分裂、旋转，去掉背景后叠到页面上。作者先按页面背景颜色生成玻璃效果，再移除背景，以保留更贴合该背景的折射观感。部分环境关系已经烘焙在视频中；之后随意换背景可能不匹配，也不会像真实三维场景一样响应任意光照。
2. **连接界面状态，并让用户控制播放进度。**先生成初始画面，再生成通往下一状态的视频，用上一段末帧衔接下一段。原文以行李箱“悬浮→落地打开→物品落入”为例，把滚动或手势进度映射到视频时间。用户控制的是预生成轨迹中的位置；任意新动作和分支仍需另行实现。此次核对了文字与示例图，未完整播放验证视频轨迹。

图像、视频、三维和代码可以组合：图像承担风格或纹理，Blender 负责空间与镜头，代码组织信息和交互，视频承担固定的动态片段。每种手段保留各自的控制范围；换用更复杂的工具之前，先确认它补上了什么表达缺口。

##### HTML / Game / Mini-World：让用户通过操作理解

这里把三者作为表达设计的工作划分，而非统一的技术标准：

- **HTML 交互页面**：让用户调变量、切换条件、比较结果，适合探索局部关系。页面能点击不等于已经形成学习任务。
- **Game**：给出目标、规则、约束与反馈，让用户在选择中练习判断。得分应对应目标能力，不能只奖励反复点击或记住答案。
- **Mini-World**：构造范围有限的模拟世界，明确状态、可用动作、状态转移与结果。用户可观察一串决策的后果，也可重置、回放并比较另一条路径；模型假设与现实边界应可见。

以“为什么会排队”为例：文字说明到达与处理速度的关系；图像标出入口、队列和服务台；视频展示队列如何增长。交互页面允许调整到达速度与服务台数量；Game 要求在预算内控制等待时间；Mini-World 再加入高峰、故障与不同分流规则，观察连续决策。后三者共用明确的排队规则，不能为了展示预期答案而随意改变模拟结果。这是设计示例，尚不构成学习效果的实验证据。

##### 选择、成本与共同验收

先明确用户是要知道事实、看懂过程，还是练习决策，再选择足以完成目标的形式。文字需要维护术语与事实；生成图像／视频还需承担生成、重试、审校和修改成本，实际费用与延迟取决于工具、时长和质量要求。交互环境增加建模、开发、边界用例、移动端与无障碍验证，以及后续依赖维护；纯本地页面主要消耗设备资源，接入模型 API 或托管服务才会增加相应的持续调用或运行成本。独立学习产物通常不需要定时运行，实时数据才需要另行设计更新机制。

**共同验收**：不同形式应共享同一组事实、术语、假设与来源，并保留简明文字说明。验收看用户能否解释机制、预测变化、完成目标任务；点击量、动画流畅或生成成功只能证明交付的一部分。交互需有明确初始状态、可辨识反馈和重置入口，让用户少学界面，把注意力留给内容。

#### 三、抽卡与多样性探索

抽卡的价值是低成本暴露不同候选，帮助人形成偏好。应当改变可探索的维度，同时保留共同的任务目标与比较标准。仅反复说“再独特一点”，可能仍得到同一套构图的表面变化。

**画风随机性：给探索一个额外起点。**结合稳定任务约束，可把原文 Technique 1 整理成以下探索过程：

```yaml
探索过程:
  - 用 shell 生成随机字母数字字符串
  - 模型从字符串中寻找联想与子模式
  - 据此确定配色、字体、布局等创作方向
  - 在共同任务约束下实现页面
  - 比较结果，保留有价值的方向
```

随机字符串只作为灵感输入，不展示在成品中。它改变模型获得的上下文，让不同运行有机会从不同联想出发；并不保证方向有用、候选均匀覆盖设计空间，或固定字符串就能精确复现画面。需要回放时，还应保留 brief、模型和版本、prompt、代码、资产与截图。

原文把这一做法关联到 Sakana 的[String Seed of Thought](https://pub.sakana.ai/ssot/)，但两者不能混同：本文示例由 shell 提供外部随机字符串，Sakana 方法在模型内部生成字符串，官方说明仍使用随机解码。不能据此断言模型完全没有随机性，或外部 seed 总能改善质量。

**原子能力的不同组合**提供另一类多样性：同样展示一个产品，可以用文字与照片、交互三维模型、可滚动的视频过渡，或由代码控制的图形系统。组合探索包括表现载体与生成方式，不能只换一组颜色。先以低成本草案比较，再展开有前景的方案；不必穷举所有组合。

有可编辑的三维场景时，几何、材质、灯光、镜头与动作还可以成为各自独立的探索维度。比较某一维度时，应尽量固定其他条件并记录参数；例如比较灯光方向时保留机位与模型，避免把机位变化或随机采样噪声误判为风格改进。参见[Blender 的场景与参数迭代](#blender把三维场景变成可编辑的创作资产)。

收敛时，人的偏好和独立评审使用同一份目标与排除项：保留有效差异，淘汰偏离任务的方案，再对选中的方向做细化和减法。多样性负责提供选择，最终取舍仍需解释它如何服务用户。

### Agent 应用技术架构、系统设计（已迁移）

> 该节全部内容（agent loop / runtime / harness 工程笔记，含“主流 Agent-Loop 实现调研：多模态能力”）已迁至 [AI-Agent-Engineering.md - Agent 应用技术架构、系统设计](./AI-Agent-Engineering.md#agent-应用技术架构系统设计)。

### 大模型技术选型

* 基础模型选型，合规和安全是首要考量因素。

| 需求             | 国外闭源大模型 | 国产闭源大模型 | 开源大模型 |
| ---------------- | -------------- | -------------- | ---------- |
| 国内 2C          | 🛑             | ✅             | ✅         |
| 国内 2G          | 🛑             | ✅             | ✅         |
| 国内 2B          | ✅             | ✅             | ✅         |
| 出海             | ✅             | ✅             | ✅         |
| 数据安全特别重要 | 🛑             | 🛑             | ✅         |

#### BYOK：模型接入的身份、计费与数据边界

> 来源：[GitHub Copilot app support for BYOK](https://github.blog/changelog/2026-06-23-github-copilot-app-support-for-byok/)（2026-06-23）、[Adding LLM models to the GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/use-byok-models)。后者在本次整理时仍将该能力标为 public preview。

BYOK（Bring Your Own Key）是把 Agent 产品与模型账户拆开：产品继续提供项目、Session、工具、工作区和交互界面，用户连接自己的模型供应商账户，模型调用消耗该账户的额度，并受其区域、账单与数据条款约束。

| 边界 | 主要责任 |
| --- | --- |
| 产品账户 | 用户与组织身份、项目 / 仓库、Session、工具、团队策略和交付物 |
| Provider 账户 | 可用模型、Endpoint、配额、账单、区域与模型侧数据条款 |
| Credential store | 保存 Provider 密钥；Session 只引用凭据，不应把密钥写进 prompt、轨迹或工作区 |
| Session 配置 | 明确本轮使用的 Provider、模型与 fallback policy，供成本、故障和结果追溯 |

GitHub Copilot app 是一个具体实现：用户仍需登录 GitHub，但只使用自有 Provider 时不需要 Copilot 订阅；已有订阅的用户可以在同一应用里混用 GitHub 托管模型与 BYOK 模型。它支持 OpenAI、Azure OpenAI、Microsoft Foundry、Anthropic、Ollama、Foundry Local、LM Studio 和 OpenAI-compatible HTTP endpoint。Provider 配好后，模型进入统一 model picker，由用户按 Session 选择；凭据保存在操作系统 credential store，UI 不再回显。个人本机配置与组织 / Enterprise 的 custom model 管理是两套入口，企业策略仍然生效。

BYOK 改变了三类产品约束：

1. **成本归属**：模型 token、限额和 Provider 折扣归用户账户，产品可以把价值集中在 harness、工具、工作区和协作层；但排障会横跨产品与 Provider 两个账单和限流系统。
2. **模型选择**：同一产品可以按任务选择 frontier、私有部署或本地模型。产品需要维护能力矩阵，因为“OpenAI-compatible”通常只保证请求协议相似，tool calling、structured output、streaming、reasoning、上下文长度和错误语义仍可能不同。
3. **企业控制**：推理可以经过企业自己的云租户或内部 gateway，沿用既有区域、审计和数据处理合同。这个结论只覆盖模型推理路径；仓库上下文、工具结果、遥测、会话存储和插件仍可能经过产品控制面，需分别核验。

实现和评审 BYOK 时，应至少记录以下信息：

```yaml
provider_profile:
  endpoint_ref: "不含密钥的端点标识"
  credential_ref: "指向安全存储的句柄"
  billing_owner: "user | organization"
  region_and_data_policy: "适用区域与条款"
session:
  provider_profile_id: "本轮实际使用的配置"
  model_id_and_version: "可追溯的模型标识"
  fallback_policy: "是否允许、允许切到哪里"
```

自动 fallback 可能同时改变模型能力、费用归属和数据边界，不能只当成普通重试。密钥过期、配额耗尽、Provider 故障和模型下线也需要可区分的错误与更新入口。密钥应留在独立凭据通道，由运行时在授权后使用，不交给模型生成的代码或普通插件；更完整的凭据隔离机制见 [Muse Secure VM 与 Sentinel](./AI-Agent-Engineering.md#muse-secure-vm-与-sentinel独立行动授权边界)。

个人实际接入还需分别解决邮箱与恢复、所在地/产品资格、支付和客户端网络，见[跨境数字服务接入](./跨境数字服务接入.md)。BYOK 配置成功并不代表这些条件已经满足。API 中转可以把维护原生订阅账号的负担交给供应商，但会新增供给、账单与数据处理边界；网络代理只改变连接路径，两者不能混称为“换个出口”。具体渠道、社区反例与小额验收见[账号封禁与中转断供](./跨境数字服务接入.md#claude账号封禁与中转断供是两种问题)。

##### Provider 账户的反滥用风险：不要把民间风控总结当规则表

> 来源：[make claude 对 Claude 封号机制的社区总结](https://x.com/make_claude/status/2115501814090969583)（2026-10-29）；官方边界见 [Anthropic Consumer Terms](https://www.anthropic.com/legal/consumer-terms#2-account-creation-and-access)、[Use of our Services](https://www.anthropic.com/legal/consumer-terms#3-use-of-our-services) 与 [Termination](https://www.anthropic.com/legal/consumer-terms#12-general-terms)。原帖没有公开样本、实验设计、日志和阈值，以下只把它视为社区经验，不视为 Anthropic 已确认的内部机制。

原帖用“积分制”解释封号：注册时获得初始分，注册与支付方式、网络和设备稳定性、使用强度、账号年龄等行为持续加减分，接近阈值时进入观察期，继续恶化后封号。这个模型可以帮助理解**风控通常会联合多类信号判断风险**，但不能据此断言 Anthropic 内部真的维护一项可加减的总分。

| 信息 | 应怎样理解 |
| --- | --- |
| 注册、支付、网络 / 设备、使用模式和账号历史可能共同影响风险 | 合理的反滥用系统抽象，但原帖没有证明各信号的真实权重和因果关系 |
| “某邮箱权重更高”“Linux 扣分”“开启记忆加分”“升级 Max 会进入观察期”等具体说法 | 只有社区转述，缺少对照实验；不能写成操作规则 |
| 不共享账号、不绕过保护措施、Consumer 服务原则上不得由 bot / script 自动访问 | Anthropic Consumer Terms 明确写出的边界；自动化工作负载应使用 API key 或获得明确许可的入口 |
| 账号可因违反条款或法律要求被暂停或终止 | 官方条款明确；Provider 账号状态应被视为外部依赖，而不是永久可用的本地资源 |

对 Agent 产品更有用的结论不是研究怎样“养号”，而是把 Provider 风险纳入系统边界：

1. Consumer 订阅不是可轮转的 API 容量池。生产自动化使用对应的 API / Commercial Terms，不通过共享账号、多账号轮换或频繁切换环境绕过限额。
2. 工作区、记忆、skills 和交付物应能够独立导出；Provider 账号受限时，不能连长期状态一起丢失。
3. 运行时需要区分配额耗尽、支付失败、凭据失效、区域限制、策略拒绝和账号暂停，不能全部折叠成一次普通请求失败。
4. fallback 不只更换模型，还会改变身份、计费、区域和数据条款；这些边界应随 `provider_profile` 一起记录和审计。
5. 账号受限时应走官方支持与申诉流程。继续更换 IP、设备或支付方式既不能证明解除原因，也可能制造更多异常信号。

* 不要依赖榜单
  * 榜单已被应试教育污染。唯一值得相信的榜单：[LMSYS Chatbot Arena Leaderboard](https://chat.lmsys.org/?leaderboard)
  * 榜单体现的是整体能力。放到一件具体事情上，排名低的可能反倒更好
  * 榜单体现不出成本差异
* **GPTs 现状：**
  * 界面不可定制，不能集成进自己的产品
  * 只有 ChatGPT Plus/Team/Enterprise 用户才能访问
  * 未来开发者可以根据使用量获得报酬，北美先开始
  * 承诺会推出 Team/Enterprise 版的组织内部专属 GPTs

* **适合使用 Assistants API 的场景：**
  * 定制界面，或和自己的产品集成
  * 需要传大量文件
  * 服务国外用户，或国内 B 端客户
  * 数据保密性要求不高
  * 不差钱

* **适合使用原生 API 的场景：**
  * 需要极致调优
  * 追求性价比
  * 服务国外用户，或国内 B 端客户
  * 数据保密性要求不高

* **适合使用国产或开源大模型的场景：**
  * 服务国内用户
  * 数据保密性要求高
  * 压缩长期成本
  * 需要极致调优

* Notes
  * 国产大模型在 agent和function calling方面表现一般，明显不如OpenAI

### Prompting

* https://learnprompting.org/docs/category/-basics TODO
* [23 prompt rules](https://lifearchitect.ai/sparrow/)

### Agent

* HuggingGPT： 缝合怪
  * https://beebom.com/how-use-microsoft-jarvis-hugginggpt/

### 更多方向

* 决策大模型
* 对ToG的影响
  * Geoffrey Moore：我觉得中国的模型可能跟美国的模型完全不一样。就美国来说，我觉得政府需要去为一些研究提供资金，他们就像风投者一样。我们公共服务的三个方面，如社会的安全网、医疗和教育都陷入了困境，他们都想去提供下一代的服务，但是一来没有合适的人才，二来用人成本太高，所以他们真正需要的是合适的软件来解决他们的问题（数字转型），这就带来了跨越"鸿沟"的机会。（但很难做）
* 游戏 AI Npc
  * https://foresightnews.pro/article/detail/30224




## Agent ToB&ToC 产品

Personal Agent 可按四类系统职责比较：后台演化个人状态上下文、依据状态与更新做行为决策、后台长程工作、前台结合 prompt / memory 与前两者输出进行用户互动。Session 等层面的复用或解耦取决于效果与效率；具体框架见 [四类系统职责与 Session 边界](./AI-Agent-Engineering.md#personal-agent四类系统职责与-session-边界)。

**从 Chat 入口到委派闭环**：Grok Bot 与 Muse 把持久环境、记忆、后台执行、协作、审批和结果返回接成连续体验。产品竞争要看用户交出去以后，还要承担多少转述、催办、冲突处理和决策整理，而不只是模型能力或功能数量。以下依据 2026-09-20 读取的官方产品文档与工程说明；属于文档调研，未经实际试用或源码审计。

| 观察面 | Grok Bot | Muse / Muse Code |
|---|---|---|
| 用户如何组织工作 | 有名字、角色和记忆的多个 Bot，直接聊天或群内交接 | Muse 以主对话为中心，side chats 分话题，Goals 跟踪目标与计划 |
| 不在场时如何推进 | 云端电脑、定时 / 事件 routines、异步 Bot 消息 | Muse 按计划 / 事件后台推进，筛选值得通知的变化；Muse Code workflow 后台执行并回传完成结果 |
| 如何控制行动 | Auto Review、动作审批、网络规则与企业策略 | Muse 的 Sentinel 独立授权；Muse Code 的 workflow 另有运行控制与工作区隔离 |
| 如何延续工作 | Bot 记忆、共享电脑文件、routine 运行记录 | Muse 的记忆 / Goals；Muse Code 的脚本与 retained records 支持有条件恢复 |
| 不能直接推出什么 | 多 Bot 屏幕不等于权限隔离；可见交接不证明事务性接单 | Muse 产品能力不能自动套到 Muse Code；脚本恢复不等于任意外部副作用 exactly-once |

Lorca 补充了另一条路线：**用户自己的电脑执行，手机控制，加密中继负责跨端传递**。比较这类工作台，还要分别看执行位置、设备在线要求、同步内容、密钥持有者和操作权限；“跨端可用”不等于“云端持续执行”，见下文 [Lorca](#lorca本地运行手机操控的个人-agent-工作台)。

Tutti 也属于这一类 agent workspace 产品，但它的主贡献更偏 **shared workbench / workspace reference / local daemon**，详见 [AI-Agent-Engineering.md - Tutti](./AI-Agent-Engineering.md#tutti把多-agent-协作从-summary-handoff-变成-shared-workspace)。按产品谱系看，它介于 ego lite 的 browser runtime、Raft 的 human-agent collaboration workspace、Flowith Matrix 的 agent organization 之间：先解决一个人和多个本地 agent / app 的上下文共享，再通过 Tutti VM 扩展到多人 Room。

Comma（AFK）是这条轴上的另一种切法：把**主动性**与**身份隔离**同时当做一等设计——Proactive Loop 不随对话窗口关闭而停止，敏感的身份与支付动作则回到用户自己的设备完成（Cloud for work, your device for identity）。它把「App 不再是入口、Intent 才是」推到产品层，见下文 [Comma](#commaafk永不下班的-personal-agent)。

小豆展示了既有消费应用生态的切法：从豆包中的部分记忆和用户授权的应用连接出发，承接变化提醒、推荐与持续跟进。应分别核对记忆来源、连接范围、动作确认和任务停止，而不能由生态接入推断全部权限已经打通，见下文 [小豆](#小豆基于应用生态的记忆主动服务与持续跟进)。

### 企业 Agent：组织上下文、决策记录与结果交付

> 来源：[Next Scale 讨论纪要 §4、§6.1](https://mp.weixin.qq.com/s/dMtoHG70TbRLIAQtnY9J3Q)，2026-11-13。流程建议为依据讨论的归纳，匿名企业案例没有独立效果评估。

#### 从个人资料走到组织如何做事

今天许多用户仍在充当接线员：读邮件 → 找资料贴给 AI → 把答案复制回业务系统 → 联系下一位同事。模型答得更好，只改善了其中一环。

Embedding 或知识图谱可以帮助连接资料，企业执行还需要另一层信息：谁负责、依赖谁、谁能批准、业务判断依据什么、跨系统怎样交接、什么算完成。单个软件掌握自身领域的数据，并不天然掌握这份跨部门的组织上下文。能委派多长的流程，取决于上下文、权限、信任与验收共同支持到哪里。

因此，多 Agent 的收益应表现为任务上限提高、总资源下降或人类中转减少。仅增加角色和通信，也可能引入重复劳动与额外交接。

#### 连续决策记录比最终文档多了什么

纪要用 Coding 解释高质量轨迹的来源：GitHub 这类 system of record（权威过程记录系统）保存问题、版本、review 理由、失败和修复，比单独一份最终代码更容易恢复“为什么这样改”。法律合同的红线、批注、双方修订，财务金融的审核与版本链，也具有相似条件。

这些工作过程之所以可能成为学习材料，是因为它们把情境、选择、纠正与结果连起来。专业知识并不只在最后一份 PDF 中；但有记录不保证反馈可靠，还要识别版本、约束、评价者和实际结果，见[数据回流与能力改善的区别](./AI-Algorithms.md#数据回流新-token-不等于新知识)。

会上称部分网络安全轨迹比类似 coding 数据贵几十个百分点至近一倍，是采购经验，价格仍依赖数据规格；EDA、影视和 3D 只被列为延伸方向，未给商业测算。所谓“渗透率仅 1%，还有百倍收入空间”也跳过了采用比例、可替代工作量、单价和部署成本这些不同分母。

另一个匿名案例是员工每天向 Agent 汇报，Agent 生成周报、工作画像并参与绩效评分。这说明 Agent 已能进入管理流程，不证明评分更客观：若输入仍是员工自述，自动汇总并没有消除选择性呈现，也不等于独立观察到真实贡献。

#### FDE 与按结果交付

FDE（Forward Deployed Engineer，前线部署工程师）进入客户现场或业务流程，把能力接到实际工作中。纪要以 Palantir 为例：先选高价值客户和场景，再接管足够长的流程、完成任务，才可能获得超过单次 API 调用的溢价。

标准工作台有复制优势，但不同行业、甚至同行业公司的流程也不同；只装工作台可能用得很浅。实施团队可通过流程改造与托管运行扩大交付范围。一个可操作的顺序是：选定可验收任务 → 连接所需资料与业务系统 → 跑通样例并暴露交接缺口 → 验证质量、节省的人工和持续成本 → 再决定订阅、服务或结果收费。

原型成本下降后，确有团队先展示结果再谈合同；这不是所有项目都应免预付款的规则。纪要还转述 Labs 使用未公开服务的大教师模型辅助 FDE，具体配置未经确认。模型提速不消除组织审批、数据接入与物理执行所需时间。产品价值最终来自接住了多少真实工作，以及为此承担的交付责任，见[按成品收费的代办机构](#3-ai-原生代办机构把按人头计费变成按成品收费)。

### Grok Bot：xAI 的 AI teammate 产品（2026-08 发布）

> 来源：[CNET - SpaceXAI Joins the AI Agent Game With Grok Bot](https://www.cnet.com/tech/services-and-software/spacexai-ai-agent-grok-bot/)、[Yahoo Tech](https://tech.yahoo.com/ai/articles/spacexai-joins-ai-agent-game-222324976.html)

- 定位：SpaceXAI 推出的 AI agent 平台，与 Cursor 联合开发；可访问用户授权的应用、网站和邮箱，端到端执行任务。云端电脑的粒度按下文官方说明修正为「每账户一台共享电脑、每 Bot 独立屏幕」。
- 协作形态：Bot 之间可互相发消息、传递任务、共享上下文并指派 owner；可以设一个「首席幕僚」Bot 管理其他 Bot。
- 学习机制：Bot 跟随用户工作流学习做事方式，下次可「不用重新解释」直接自主执行，官方宣称会越来越主动。
- 发布时分发：2026-08 报道为 beta，向 SuperGrok Heavy / Cursor Ultra / Cursor Teams Premium 订阅用户开放（桌面 + iOS），企业版 waitlist；这是历史发布口径，当前范围以下文官方 overview 为准。
- 格局：本质是「持久化云端电脑 + 多 Agent 协作 + 编程能力 + 算力」的组合，对标 Claude Cowork / ChatGPT Work / Hermes Agent；也说明巨头把 coding 入口当作 agent 生态入口的打法。
- 待观察：多步长任务可靠性、跨部门审批复杂度、企业部署与权限边界；专家观点提醒 agent 一旦中途掉链子，用户信任会很快流失。

与「头部 AI 产品与公司」的 Cursor 收购小节是同一套组合拳：Grok Bot 由 Cursor 交付，Cursor 收购为它提供编程能力与算力底座。

**官方文档补充：长期队友如何组成工作系统（2026-09-20）**

> 来源：[Overview](https://docs.x.ai/grok-bot/overview)、[Bots](https://docs.x.ai/grok-bot/bots)、[Computer and apps](https://docs.x.ai/grok-bot/computer-and-apps)、[Chat and collaboration](https://docs.x.ai/grok-bot/chat-and-collaboration)、[Skills, routines and automations](https://docs.x.ai/grok-bot/skills-routines-and-automations)、[Security](https://docs.x.ai/grok-bot/security)。

| 原语 | 已披露行为与边界 |
|---|---|
| Bot 身份与记忆 | 每个 Bot 有独立对话、角色与 learned memory，保留偏好、稳定事实和工作摘要；涉及重要决定仍须重读当前权威来源。复制 Bot 复制配置、skills、routines 等，不复制对话、记忆和附件 |
| 持久电脑 | 同账户 Bots 共用文件、浏览器登录 / cookies、CLI credentials 和账户 connectors；每个 Bot 有自己的屏幕，同一屏幕一次只执行一个 computer-use 任务，其他推理 / connector / 文件工作可并行。屏幕是工作面，不是安全边界 |
| 异步协作 | Bot 消息会唤醒接收方，接收方随后处理并回复；交接在聊天中可见。群创建时可选 2–6 个 Bots，按 @ 指定对象；Bot 向群交接目前限文本，图片需直接发给 Bot。可指定每阶段 owner，但不能据此推断底层存在 claim / lease 协议 |
| Skill 与 Routine | Skill 规定可复用方法：输入、步骤、验证、产物、审批边界；Routine 规定何时由哪个 Bot 执行：时区 / 定时或受支持事件、数据源、输出位置、失败与审批规则。演示学习产生的是待验证 skill 草稿，不能直接等同于可靠自动化 |
| 后台与运行记录 | 电脑关闭后 routines 仍可执行；每 Bot 最多 50 个 routines，每项保留最近 20 次记录，长期不活跃可能暂停。Test run 会执行真实动作，不是无副作用预览 |
| 人工接续 | Connector 优先，网页补足未覆盖路径；登录、2FA、CAPTCHA 可以人工接管后继续。直接消息可调整正在执行的工作；停止不撤销已发生的副作用 |

持久性也有层次：`/workspace` 是持久工作目录，临时目录、手工装包和未保存应用状态不能同等依赖；恢复到最近已存快照可能损失未同步工作。隐藏 Bot 不暂停它或其 routines；删除 Bot 不会清空共享电脑中的文件与浏览器会话。复制 / 分享 Bot 配置也不等于把发送者的登录授权交给接收者。

安全机制同时包含判断与强制边界：独立 Auto Review 模型审查 shell、插件、computer-use、自动化写入与委派等动作，给出 allow / ask / deny；它不覆盖全部副作用，例如部分记忆 / 设置写入。动作审批、网络策略和用户隔离是补充，不能把 review model 当成唯一防线。Bot 通常沿用成员身份，不是独立账号主体；connector tokens 留在 Cursor 后端，不下发到 Bot / 电脑，但浏览器与 CLI 登录凭据属于共享电脑的另一条路径。强制 Auto Review、网络 allowlist、审计等多项管理能力限 Enterprise；没有网络策略时默认允许网络访问，禁 connector 也不等于禁其网站。

当前 overview 已列 macOS、Windows、Linux、iOS、Android，订阅覆盖较发布时扩大；具体资格应回查实时页面。部署是云端托管，不提供 on-prem / 自带镜像；不能把模型品牌推成每一步均使用同一模型。官方尚未披露内部调度、持久接单与结果 outbox 的实现，长任务可靠性仍需实测。

产品判断：它把「说清任务 → Bot 分工 → 共享环境执行 → 必要时审批 → 返回结果 → routine 再次推进」做成一条用户路径。最小化 Chat 是入口；减少用户充当消息路由器、操作员和催办人的次数，才是这条路径的价值。

### Lorca：本地运行、手机操控的个人 Agent 工作台

> 来源：[作者发布帖](https://x.com/localhost_4173/status/2103454978220470708)、[官网下载页](https://lorca.app/zh/download)、[README](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/README.md)。2026-09-25 定向调研，核对官网、文档与部分代码，未安装试用。

作者称其为“开源 Grok bot”，实际是独立项目 **Lorca**，按 [GPL-3.0](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/LICENSE) 发布，不是 xAI 的 Grok Bot 开源。它面向一个人管理多个 Bot、模型与自己的设备；群聊主要是人与多个 Bot 的协作，不能据此推成多人团队权限系统。

**使用方式**：电脑创建身份、接入自己的模型账号，把 Bot 分配给某台电脑；手机扫码配对后，可以聊天、派任务和答复审批。执行仍发生在所属电脑，回复和状态经加密中继同步。默认的 Chef 是负责协调的普通 Bot，没有特殊权限。

| 能力 | 机制与取舍 |
|---|---|
| 多端入口 | macOS 为 AppKit 客户端，调用随 App 打包的 Rust CLI；移动端为 Expo / React Native，复用 Rust Device core。手机是控制端，不运行 Agent loop |
| 多模型 | API key 接入 DeepSeek、Anthropic、OpenCode；订阅登录接入 ChatGPT、Grok。每个 Bot 可选模型，凭据按账户在配对设备间加密同步，不局限于 Grok |
| 群聊与交接 | 群内 1–6 个 Bot 依次发言，@ 的成员优先，可静默 `PASS`；无新发言或达到四轮就结束。群外 Bot 消息最多连续八跳，限制互相唤醒循环 |
| 长期记忆 | 每个 Bot 在所属 Runner 保存 `MEMORY.md`、主题笔记与日记；部分记忆随每轮载入，其余按需搜索。聊天同步不代表记忆和工作目录已完整备份 |
| 定时任务 | Routine 在 Runner 的本地时间运行，最短间隔五分钟；电脑睡眠期间不能执行，到期工作待唤醒后处理。用户七天未发消息时，到期任务会自动暂停；无人值守时需询问的动作被拒绝 |
| 工具与行动控制 | 本机 shell、文件操作和 MCP 插件配合 Auto-review / 审批卡。允许后的命令以当前用户权限运行，工作目录不是沙箱 |

机制参考：[群聊](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/web/content/docs/group-chats.mdx)、[交接](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/web/content/docs/chats.mdx#bots-that-message-each-other)、[记忆](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/web/content/docs/memory.mdx)、[Routine](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/web/content/docs/routines.mdx)。加密、配对与权限边界见[工程笔记](./AI-Agent-Engineering.md#lorca设备配对加密中继与执行权限)。

**发布状态与证据边界**：读取时官网提供 macOS 1.0.6（Apple 芯片、macOS 14+）和 iOS / iPadOS TestFlight；GitHub 有 [CLI 0.1.6 release](https://github.com/egoist/lorca/releases/tag/cli-v0.1.6)，README 覆盖 macOS / Linux / Windows CLI。Android 实现已在仓库中，不能等同于已经正式分发。本文机制按固定的 main commit 阅读，[CHANGELOG](https://github.com/egoist/lorca/blob/1db14e1df960d54635870aaacce7a59867e858a5/CHANGELOG.md) 还有 Unreleased 项，不能把 main 的全部行为当成下载包保证。

**产品判断**：值得关注的是把多模型、本机工具、跨端审批和可编辑记忆装进统一的个人工作台。它减少遥控电脑和切换工具的负担，也把持续运行、机器备份和凭据信任交给用户自己的设备。当前材料足以理解设计，尚不能证明长任务成功率、故障恢复质量或优于 Grok Bot 的整体体验；无须仅凭发布帖切换主力工具。

### Muse：以目标与注意力组织持续委派

> 来源：[How We Designed Muse](https://introducing.muse.ai/)、[Muse 安全工程](https://research.meta.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse)、[Muse Code Workflows](https://dev.meta.ai/docs/muse-code/workflows)。读取时间：2026-09-20。产品故事用于理解设计，不当作自主任务成功率的测量。

Muse 把一个持续的主对话作为关系入口，side chats 提供话题上下文；用户可以打断它、连续派发多个任务，不必等待上一轮回答。跨会话记忆可延续背景，Memory files 可由用户查看和编辑。其云端电脑提供文件系统、terminal 和浏览器，允许写代码、创建工具、操作网站与交付 artifacts。

真正值得拆解的是如何组织用户注意力：

- **Goals 与 activity 分层**：Goals 显示正在追踪的长期目标及行动计划；头像下的状态摘要、完整 activity log 与已授予权限回答「现在在做什么」。动作很多不代表目标有进展，两种视图不能互相替代。
- **后台工作与通知分层**：按计划或相关事件继续执行，App 关闭也可工作；完成后台步骤后再判断结果是否有实质新信息、是否需要人介入，然后决定通知。主动性可调，不能把每次运行都变成消息。
- **聊天与确定性控件分层**：主对话表达意图；关键动作使用明确 accept / reject 的审批卡，凭据走安全存储。常规浏览保持顺畅，难以撤销的动作增加确认，降低无差别弹窗导致的 banner blindness。
- **对话与产物分层**：行程应是 itinerary，持续财务观察可以是 dashboard；文档、PDF、网页和交互 artifacts 经聊天送达，也能独立存在。交付形态取决于用途，不必全部压成长回答。
- **能力发现与执行分层**：onboarding tips、Ideas 与基于 Goals 的建议帮助用户发现可委派任务；会执行很多工具，不代表用户知道该交给它什么。

Muse 的控制并不限于 UI：Sentinel 位于执行 cell 之外，是 connector 动作和网络出口的唯一授权者；审批请求与答复直接在 Sentinel 和客户端间传递，模型不能用聊天文本替代授权。组件与请求链详见 [Muse Secure VM 与 Sentinel](./AI-Agent-Engineering.md#muse-secure-vm-与-sentinel独立行动授权边界)。

2026-09，Shopify 与 Tobi Lütke 官宣 Shop Pay 成为 Muse 的钱包，并称覆盖 Shopify stores；同一时期 Amazon 阻止 Muse 继续代用户浏览和下单。两者共同说明购物 Agent 已开始争夺发现、结账与客户关系，但核心分界是商家是否同意接入、Agent 是否明确身份和授权，而不是简单的“支持 / 反对 AI”。详见[购物 Agent：入口权、商家许可与协议化交易](#购物-agent入口权商家许可与协议化交易)。

Muse Code 则把编码协作进一步产品化为「多 Agent 编排脚本 + 后台运行面板 + 可保存 / 分享的方法 + 有条件的失败恢复」，会挤压仅包装 spawn / wait 的通用 Harness 空间。但必须区分产品和发布状态：workflow 同时依赖 engine-enabled build 与灰度开关，当前官方文档明确公开 Apple Silicon 包尚未包含引擎；恢复也依赖保留脚本与记录。机制见 [Muse Code Workflows](./AI-Agent-Engineering.md#muse-code-workflows脚本编排与有条件恢复)。

**产品比较的落脚点**：不能仅用「对方做 runtime，我们做 control plane」判断互补关系。Grok Bot / Muse 已覆盖一部分调度、授权、状态、通知与恢复；独立控制面仍需证明跨运行时治理、可复核证据与恢复语义的增量，并把这些能力转成更少的人工协调。对 LoopX 一类系统，可用五个场景验收：委派后关掉客户端；中途出现新信息；遇到审批；worker 失败 / 进程重启；多任务同时完成。每次记录结果是否推进、是否重复副作用、用户转述 / 催办次数、必要决策等待时间与无行动价值的通知数。这是从材料提出的评估方法，不是两家已公布的 benchmark。

### 小豆：基于应用生态的记忆、主动服务与持续跟进

> 来源：[智猩猩AI：字节版Muse来了！豆包个人Agent公测，最高年费6088元](https://mp.weixin.qq.com/s/ReVkaWudW2kYpwHaKaSgng)（2026-11-24，整理：智猩猩AI，编辑：林夕）、[小豆官网](https://www.doubao.com/xiaodou/)、[中国区 App Store](https://apps.apple.com/cn/app/id6815582077)。核验日期：2026-11-24。已读三处可见正文，核对原文主动服务、应用连接及内购三张关键截图；视频、其余图片未完整查看，未实际运行任务。媒体体验、官网说明与实际运行效果分开记录。

小豆将个人助理的入口放在持续委派：用户交代一件事后，由它留意变化、后台跟进，再在合适时机提醒或请求确认。原文报道它当日以独立 App 开启邀请制公测，提供 iOS / Android 版本及一定免费额度，邀请奖励以活动页为准；相关能力未来逐步进入豆包主端，不能写成已全量上线。

官网将主动服务分成三类：**主动消息**依据聊过的事和已连接应用留意变化；**猜你想要**依据兴趣及“在豆包里的部分记忆”推荐资讯、去处和商品；**帮你跟进**按约定节奏执行每日简报、降价提醒、运动目标等，支持随时修改或停止。“部分记忆”不等于导入全部聊天历史，也没有说明其存储架构、更新策略或跨应用共享范围。

这三类体验可以按“个人上下文 → 变化判断 → 持续任务 → 用户互动”理解，但这是产品职责的拆解，不是小豆公开的内部架构。几个场景能把边界讲清：

| 场景 | 材料展示的连续过程 | 需要分开的事实 |
| --- | --- | --- |
| 猫粮补货 | 记住拆封情况，按用量估算余量，主动询问；用户确认后下单，再设下月提醒 | 演示包含购买确认；不能由此推断所有交易都已具备相同确认、退款或防重复机制 |
| 购物与本地生活 | 对照已购团购券与当前价格、到价提醒、到期提醒；致电餐厅询问座位、餐费和停车费 | 比价不等于交易；原文称代打电话限餐厅、酒店、门店等，不支持境外与私人电话 |
| 办公 | 整理飞书文档为会前清单、查询工作信息、每周从纪要提炼成果与待办；演示还包括定时发送最终资料 | 体验者提及处理消息和创建/修改多维表格，尚未逐项验证其权限、发送确认和组织管理要求 |
| 长期跟进 | 行业新闻及政策公告提醒、快递/售后、喝水/用药/运动提醒；把“3个月减8公斤”拆成每日记录与步数提醒 | 这是材料列举的目标与任务形态，不是健康效果证据；任务页的进行中、暂停、已完成也不证明底层取消和恢复语义 |

官网明确列出抖音、飞书、日历、健康、地理位置等连接，举例为读取抖音收藏推荐餐厅、整理飞书文档、按日程提醒出门，连接或断开由用户决定。原文公开体验还提及高德、Wind、自如、百度网盘，属于媒体所见入口，不能据此认定所有用户都能调用其全部能力。**连接授权、具体写操作和用户确认是不同层次**；断开后既有记忆是否删除、进行中任务是否停止、数据是否跨应用流转仍需核验。

App Store 的开发者隐私披露列出了可能用于追踪的标识符，以及可能与身份关联的健康与健身、位置、联系人、用户内容等数据。这是开发者声明，不等于独立审计或每次都会收集全部数据。持续感知带来更好的时机判断，也增加了数据最小化、可撤回授权与历史清理的要求。

价格要区分连续订阅与单次购买。下表前两列来自当日 App Store 的订阅声明，后一列来自原文内购截图，单位均为人民币：

| 档位 | 连续包月 | 连续包年 | 单月 / 单年（原文截图） |
| --- | ---: | ---: | ---: |
| 标准 | 68 元/月 | 688 元/年 | 80 / 828 元 |
| 加强 | 200 元/月 | 2048 元/年 | 240 / 2488 元 |
| 高级 | 500 元/月 | 5088 元/年 | 599 / 6088 元 |

标题中的 6088 元对应截图中的高级单年购买，不能与连续包年 5088 元混用。商店声明会在当前周期到期前 24 小时内自动续费，管理或关闭自动续订走 Apple 账户设置；各档具体额度、任务/电话权益与超额费用未核验，不能仅凭订阅价推算单位任务成本。原文转引 QuestMobile 的豆包 2026-09-30 日活 1.81 亿、9 月月活 4.19 亿，本次未追核原报告；这些是母端规模，也不是小豆活跃、付费或留存数据。

与 [Muse](#muse以目标与注意力组织持续委派) 比较，有意义的是记忆、主动服务、长期目标和确认控件如何接成连续体验。Muse 上述文档描述了云端电脑与独立 Sentinel 授权，小豆目前核验的是应用连接、官网说明和演示流程；“字节版 Muse”是媒体类比，不能据此推断相同的执行环境、权限隔离或失败恢复机制。字节已有内容、电商与办公入口可能降低连接和任务发现的门槛，但推荐是否受商业关系影响、跨业务交付是否顺畅，仍需按[平台边界与利益一致性](#个人-agent-的平台边界与利益一致性)检查。产品价值最终应看完成质量、用户补做与催办成本、无效打断、失败恢复及持续付费，而非连接数量。

### Comma（AFK）：永不下班的 Personal Agent

> 来源：[AI 决定永不下班：Comma 发布，想要掀翻 Personal Agent 牌桌！](https://mp.weixin.qq.com/s/pEsNgHwJRxD3XjcGlQAD3A)（公众号「特工宇宙」，2026-09-30，约 4300 字）。**二级来源**：内容来自厂商演示与采访口径，我未定位到官方站点或开源仓库，也未安装试用；下文机制按媒体转述记录，一手核验项见文末。

**定位**：AFK 推出的 Personal Agent，主张「持续在线、主动推进、长期运行」。用户给一个长期目标后可以离开键盘（Away From Keyboard），它继续 24h 推进、主动发起提醒，并把长期目标组织成 Task / Project。作者把它与现有 Work Agent 的差别概括为：现有产品是为「短期任务」设计的实习生，Comma 想对标的是「积极主动、独当一面」的一线大头兵。

**三条产品主张**：

- **消灭三件事**：不需要管理 Session、不需要选择 Agent、不需要管理任务如何执行。用户只提出目标状态，其余交给它；Conversation 只是交互方式，Task 才是持续存在的执行状态。
- **内部复杂、外部单一**：自述包含 Cloud Computer、Agent Harness、长期记忆、Personal Context 与 Proactive Loop；复杂任务在后台自动拆解、由 Agent Swarm 调度多个 worker，但用户始终只面对一个 Agent。
- **控制权**：自称开源并支持 self-hosting / BYOK，数据与长期记忆归用户。

**核心机制：Prompt → Response 变成 Context → Reason → Action**

- 传统对话式 AI 是「你说一句、它回一句、你不说它就停」；Comma 围绕一个未完成的 Goal 持续运行，自己判断什么还没做完、什么条件发生了变化、什么时候该再次行动。
- Proactive Loop 不因关闭对话窗口而停止，一直转到目标完成。作者的推论是：订阅的云算力 / token 额度会被 Agent 主动消耗，算力不再闲置。
- 原文明确拿它跟 [龙虾 / OpenClaw](#dongxu-的龙虾实践agentic-engineering-in-2026) 对比：从能力上看，Codex、Workbuddy 这类主流产品与龙虾的差别已经不大，差别在稳定性——龙虾「实现不稳定」，出现过 Agent 错误判断导致用户核心信息泄漏、重要邮件被代操作的问题，因此很多人提到 Personal Agent 就从内心恐惧。这也是本文把信任设计单独拿出来讲的原因。

**信任设计：Cloud for work, your device for identity**（本文最值得记录的一点）

- 把工作环境与身份环境物理隔离：搜索、研究、处理文件、等待、沟通都在云端完成，不占用用户设备；一旦走到身份鉴权、支付这类敏感边界，就切回用户自己的电脑或手机，用已有登录态完成最后一步。
- 例子：点咖啡时云端完成找店、比价、选品、填单，付款不把银行卡信息复制进 Cloud Computer，而是进入手机、用已有支付环境收尾。两个环境被连成同一个连续 Agent Runtime，但敏感身份始终留在用户自己手里。
- 作者由此推出一条行业判断：拦住 Personal Agent 大规模落地的不是能力，而是**身份、鉴权与支付基础设施还没有为 Agent 建好**——验证码、人脸识别、短信确认这些机制默认操作者是人类；谁先解决「让 Agent 安全地代表我」，谁才真正拿到入场券。

**交互范式判断：App 不再是入口，Intent 才是**

- 今天软件的本质是让人通过 UI 去操作数据库和服务——想通知团队不发版要打开 Slack 找频道打字，想看任务进度要打开 Linear 点进 Board；当 Computer Use 足够强，这些操作可以交给 AI，用户不再需要知道「这件事该打开哪个 App」。
- 原文的说法是：应用不会一夜消失，但「打开 App、学 UI、点按钮」这条路径的价值正在被压缩，App 退化成 Agent 调用的后端服务；对应出现从 Prompt / Context / Loop / Harness Engineer 到 **Intent Engineer** 的角色迁移。

**能力演示清单**（均为产品方口径）：打通手机 / 电脑 / IoT；可在微信内直接使用；控制 NAS、智能音箱、空调、灯；叫车与支付；在 Slack 里与团队 Agent 沟通；可直接与它打电话（作者类比豆包语音，差别是「豆包只能帮你答疑，Comma 可以帮你更好地管理你的世界」）。

**证据边界与待验证项**：

- 「开源、self-hosting、BYOK」以及 Cloud Computer / Agent Swarm / Proactive Loop 的内部实现，目前全部是厂商口径，未核一手来源。
- 「没有多个 Agent、没有 Session」是界面层承诺，不等于底层没有会话边界与调度状态；要对照 Grok Bot 的「多 Bot + 共享电脑」与 Lorca 的「一台电脑 + 多 Bot」，看它把 loop 与身份放在哪一层。
- 跨设备最后一跳（敏感动作回到用户设备）在工程上等价于一个 action relay：授权粒度、凭据是否确实留在用户设备、支付动作如何避免重复副作用与审计，均未披露。
- 24h 主动推进的成本、触发频率与打扰控制没有公开口径（对照 Muse「先判断结果是否有实质新信息再决定通知」）。

**与相邻产品的关系**：Grok Bot / Muse 的公开材料展示了「持久环境 + 后台执行 + 审批 + 结果返回」的产品方向；媒体所述 Comma 的主张是把**主动性**（不等用户开启新一轮对话）与**身份隔离**（敏感动作回到用户设备）同时做成一等设计，而 Lorca 走的是相反分工（执行留在用户电脑、手机只做控制端）。三者回答的是同一组问题——loop 放在哪、身份放在哪、控制权交给谁——但答案不同。

### Muse Gadgets：把 Muse 接到 ESP32 与 Linux 设备（2026-10 开源）

> 来源：Alexandr Wang 的公告推文 [@alexandr_wang](https://x.com/alexandr_wang/status/2106113742266089526)（2026-10-02，配图见下）；一手代码与文档 [facebookincubator/muse-gadget-sdk](https://github.com/facebookincubator/muse-gadget-sdk)（Apache-2.0，2026-10-02 建库）。2026-10-09 核对固定 commit `86cf33f` 的 [README](https://github.com/facebookincubator/muse-gadget-sdk/blob/86cf33fb4092ba700b4dc33928966d1bcb31556d/README.md)、[Linux SDK](https://github.com/facebookincubator/muse-gadget-sdk/blob/86cf33fb4092ba700b4dc33928966d1bcb31556d/linux/README.md)、[命令执行器](https://github.com/facebookincubator/muse-gadget-sdk/blob/86cf33fb4092ba700b4dc33928966d1bcb31556d/linux/src/musegadget/executor.py)与 [ESP32 SDK](https://github.com/facebookincubator/muse-gadget-sdk/blob/86cf33fb4092ba700b4dc33928966d1bcb31556d/esp32/README.md)。`gadgets.muse.ai` 站点未直读；公告长帖正文截断于「smart devices (TV, …」，Home Link 的完整规格未核实。

![Muse Gadgets 公告配图：ESP32、Home Link、树莓派与墨水屏设备](./AI-Agent-Product&PE/muse-gadgets-announcement-20261002.jpg)

- **两套 SDK**：① **ESP32 Device SDK** —— 刷到任意 ESP32 板把 Muse 接进家庭 Wi-Fi，带 **home-network tunnel** 的板子可以让 Muse 访问你已有的设备、以及任何提供本地 HTTP API 的东西；② **Linux Device SDK** —— 把树莓派或 Linux 机器变成 Muse gadget，让 Muse 能在机器上跑命令、读写文件。
- **Meta 自家硬件**：公告同时发布 **Muse Home Link**，让 Muse 操作智能设备（电视等）。它在仓库 hero 图里与 Waveshare AMOLED、M5Stack StickS3、树莓派、Seeed 墨水屏并列，仓库中对应 `link_*` 系列实现与测试（配对、设备发现、OTA、墨水屏状态、VM API）。
- **接入方式（产品侧）**：需从 `gadgets.muse.ai` 申请 **SDK token**（`mgst_…`；每个 gadget 都要一个，自己给自己做的也要）并先读 Gadget SDK Terms；用手机 Muse app 配对——Settings > Devices 打开 **Developer mode**，添加 `MuseGadgetXXXXXX`，app 会提示这是 community device。
- **Linux 侧 Muse 到底能做什么（权限面最关键）**：只暴露四个命令——`system.run`（跑 shell，返回输出与退出码）、`file.read`（每次 64 KB）、`file.write`（每次 64 KB，完整写入才替换）、`device.health`（uptime / load / memory / disk / temperature）；**以安装时指定的账号身份运行，拥有该账号的全部权限——该账号能用 sudo，Muse 就能用**。官方示例包括「找出 Pi 上占满磁盘的是什么」「在我 Pi 上装 Home Assistant」「每天早上 7 点检查备份有没有跑」。
- **可扩展方式**：机器上任何程序都能无凭据地向 Muse 推消息（`musegadget send-user-msg`，`--session-id` 可投到 side chat；示例 `examples/pebble_ring_bridge.py` 把 Pebble 戒指的每条通知转进自己的 Muse 聊天）；命令定义在 `src/musegadget/executor.py` 的 `COMMAND_SPECS`；`install.sh --run-as someone` 可把权限降到无 sudo 的账号；SDK token 存在 `/var/lib/musegadget/sdk_token`（仅 root 可读）。
- **ESP32 侧**：仓库列出多款支持的开发板（默认 ESP32-C5 DevKitC-1；其余含 Seeed SenseCAP Indicator / Watcher、reTerminal E1001 墨水屏、Home Assistant Voice PE、Waveshare AMOLED 1.75C / 1.75、M5Stack StickS3 / StopWatch / StickC Plus2 / Cardputer ADV、AIPI Lite、ESP32-S3-BOX-3 等）；各板的网络隧道、图像、UI、语音、传感器与电量能力须按板卡文档核对，部分新板卡仍标 experimental；构建固定 **ESP-IDF v6.0.1**。
- **给 agent 的入口**：每个目录都带 `README.md` + **`AGENTS.md`**；官方推荐直接用 **Muse Code**（`muse --disable-sandbox`）读 AGENTS.md 完成装工具链、按板编译、刷机、读串口日志，并说明任何会读 AGENTS.md 的 coding agent 都能做，只是刷机需要 USB 串口权限、沙箱内要放行。
- **安全边界（官方自述，建议单独记）**：配对窗口 10 分钟、每次建立新的加密会话、配对只能在机器上执行 `musegadget pair` 或跑安装脚本时开启；但文档明确写 **community device 没有厂商验证、无法防止主动中间人攻击**，要「在可信网络上设置」。落到权限上：**你把机器交给 Muse 的深度取决于安装账号，而不是设备本身**；旁注同时提醒刷固件可能变砖、失保修。
- **许可与例外**：整体 Apache-2.0，但 `esp32/components/minimp3`（CC0）与 `esp32/main/pixel_font.c`（Adafruit 字体，BSD-2-Clause）保留上游许可，**Jollybot avatar 不在 Apache 授权范围内**。

### Raft（原 Slock）：human-agent 协作空间

> 来源：[slock.ai](https://slock.ai/)（已跳转到 [raft.build](https://raft.build/)）、[Introducing Raft](https://raft.build/resources/blog/introducing-raft-where-humans-and-agents-build-together/)、[Raft use cases](https://raft.build/resources/use-cases/)、第三方 setup guide [CodePick: Slock Setup Guide](https://codepick.dev/en/guides/slock-setup/)、npm 包 [`@slock-ai/daemon`](https://www.npmjs.com/package/%40slock-ai/daemon)（2026-06-15 `npm view` 显示已 renamed to `@botiverse/raft-daemon`）

**定位**：Raft 不是模型，也不是 IDE，而是一个 Slack-like 的 human-agent collaboration workspace。它把人和 AI agent 放进同一个 server / channel / DM 里协作，产品口径是 “not as tools, as teammates”。官网给出的核心差异是：agent 有跨 session persistent memory，人和 agent 在同一条 conversation 中协作，agent 通过本机 lightweight daemon 跑在用户自己的电脑上。

**基本工作流**：

1. 创建 server。
2. 连接电脑：`npx @slock-ai/daemon`。
3. Spawn agents。
4. 在 channel / DM 中协作。

官网 use case 给了四类 team pattern：investment research team、engineering team、job-hunting team、growth team。这里最有代表性的是 engineering team：PM、engineer、reviewer 三个 agent 在一个 channel 里围绕同一个 change 合作。

**产品洞察**：

- **入口从 IDE 退到协作空间**：Raft 的核心不是把一个 agent 做得更强，而是把多 agent 协作的默认 UI 设成 channel / thread / DM。它竞争的不是 Claude Code / Codex CLI 本身，而是 agent host / task control plane。
- **控制面和执行面分离**：web console 负责 server、channel、message、agent roster；本机 daemon 负责拉起本地 agent CLI。这个设计把代码和 credentials 尽量留在用户机器上，同时保留云端协作体验。
- **agent identity 是产品原语**：blog 里说 one agent is one session，强调连续 identity 和长期共享 context。这比“每次新开一个 chat”更接近长期同事，但也要求 memory 写入、遗忘、权限、审计足够稳。
- **协议约束优于口头提醒**：第三方 setup guide 提到 task claim 机制：agent 开工前先 claim task，冲突时后来的 agent back off。这个点比“让多个 agent 自觉别改同一处”靠谱，说明 multi-agent 产品需要 hard coordination primitive。
- **local daemon 是信任与风险的同时来源**：优点是隐私和本地执行；风险是 daemon 能看到本机 PATH、agent CLI、项目目录和可能的 credential。产品要做大，需要权限边界、审计日志、最小授权、secret redaction 和 kill switch。

**对 Agent Harness / OpenClaw 的启发**：

- 可以把 `agent` 视为有名字、角色、memory、lease 的 workspace member，而不是一次性 worker。
- 长程任务控制面不一定只靠 backlog / goal state，也可以有 channel/thread 作为“人和 agent 共同读写的运行界面”。
- `task claim / lease / owner` 应该成为多 agent 并行的底层协议，避免靠 prompt 约束并发冲突。
- 本地 daemon + 云端控制面是一个强模式：云端管 coordination，本地管 execution；但必须把 permission、audit、dirty workspace、secret boundary 做成一等公民。

**待观察**：

- 2026-09-25 更新：平台源码已按 FSL-1.1-ALv2 公开，包含 server、web 与本地组件，并提供 `raftdev` 本地启动说明；公开仓库是发布快照镜像，暂不接收 PR。这证明源码与本地运行入口已开放，生产级 self-host / enterprise 支持仍需另行确认。见 [README](https://github.com/botiverse/raft-source/blob/05f7d8fd77d2535f993d5d90b85118438bc18216/README.md)；贡献机制与我的评论见[意图、实现与验证](./Software-开源项目成功之道.md#agent-时代的贡献接口意图实现与验证我的拓展)。
- task claim 是否只是第三方 guide 描述，还是官方稳定 protocol；需要以后通过实际试用或官方文档核验。
- memory 是普通 `MEMORY.md` 文件、产品内存储，还是和 channel history / task history 联动；这决定它是轻量协作工具，还是能成长为长期 agent organization。
- brand 从 Slock 到 Raft 的迁移是否稳定；包名兼容说明仍在快速迭代期。

### Flowith Matrix：从 agent workspace 到 agent company

> 来源：[小红书：dereknee 预告 Matrix](http://xhslink.com/o/2elvcbajJUl)、[flowith X：from NEO to MATRIX](https://x.com/flowith/status/2069076821891780797)、[Flowith docs - About Agent Neo](https://doc.flowith.io/agent-mode-neo/about-agent-neo)、[Current Capabilities Supported by Neo](https://doc.flowith.io/agent-mode-neo/current-capabilities-supported-by-neo)

Flowith 在 2026-06-23 预告 Matrix，把它定义为“0 人公司运行器”和 “agent company”：不是替代 Claude Code / Codex 的单点 coding agent，而是把多个 agents 组织起来长期运行，面向 solo founder 从创意到可交付项目 / 事业的闭环。已有 Neo 文档显示，flowith 的上一代底座强调 dynamic recipe、dispatcher / tool allocation、context & memory manager、self-correction；Matrix 更像是在 Neo 的“单 agent 动态执行”之上，再叠一层 company-level control plane。

**产品洞察**：

- **叙事从 AI worker 变成 agent organization**：用户不再只是 prompt operator 或 task owner，而被放在 CEO / allocator 的位置；产品卖点也从一次输出转向长期业务 outcome。
- **和 Claude Code / Codex 互补，而不是替代**：如果 Matrix 能把 coding、research、content、growth 等 specialized agents 编排起来，它竞争的是 agent host / control plane；如果不能稳定调用外部 agent 和真实工具，就会退化成又一个封闭 general agent。
- **agent company 需要硬协议**：至少要有 role / agent identity、task claim / lease / owner、按角色隔离的 memory / filesystem、共享 company state、budget / cost / audit / evaluation。否则“多 Agent 公司”只是多开几个会话。
- **信任边界比普通 Agent 更重**：一旦进入公司运行器，产品会碰到域名、邮箱、支付、账号、客户数据、法律和财务动作。权限审批、secret boundary、action log、kill switch 必须是一等公民。

**待观察**：小红书原帖提到 Matrix 仍处 Beta Preview，计划未来一周全量发布，并宣称 benchmark SOTA 与帮助多个 solo founder 起项目；这些属于产品方声明，后续需要用公开 demo、官方文档、benchmark 名称 / 结果、真实用户案例验证。

Claude Tag（Anthropic 的 Slack AI Coworker）的产品分析与 LoopX 能力验证见 [AI-Agent-Engineering.md - Claude Tag](./AI-Agent-Engineering.md#claude-tagai-coworker-的范式精华与-loopx-的验证)。

### 个人 Agent 的平台边界与利益一致性

> 线索：[Z Finance：个人 Agent 行业观察](https://mp.weixin.qq.com/s/-5dmi750MahvSkJrgFSWTw)（2026-10-01）。二级来源；这里仅讨论通用产品约束，不采用未经官方确认的人员、组织分工、代号和发布计划。

个人 Agent 可以从现有应用、持续在线的云端环境或独立客户端切入。三条路线分别受到既有交互习惯、环境维护成本和身份授权的约束；产品入口改变，不会自动解决长程记忆、失败恢复、跨设备执行与敏感动作确认。

“平台 Agent”还要回答利益一致性：推荐、排序与代办究竟受用户意图、平台商业目标还是二者共同驱动？可检查的设计包括结果来源与排序理由、商业关系披露、可替换服务、授权范围和用户撤回控制。不能由个人助理的命名推断它已经完全代表用户利益。

与 [Comma](#commaafk永不下班的-personal-agent) 的对照重点是执行与身份分别放在哪一层、主动推进何时触发、失败后怎样恢复、成本和通知是否有界。终端感知可能提供更多上下文，也会增加持续授权与数据最小化要求；“必然走向某种硬件”仍是行业假设。

#### 意图入口、部门墙与 IAA / IAP

关于阿里做 Personal Agent 的讨论判断（2026-11-12）：**缺少意图入口，有部门墙。**这条判断尚待具体产品与跨业务案例验证。可沿需求承接、组织协作和商业化三方面展开。

- **意图入口**：用户是否习惯把完整需求交给这个 Agent，例如“安排一次周末出行”，并让它持续澄清偏好、比较方案、完成预订和处理变更。单个业务入口通常只承接其中一段需求。这里的“缺少”关注跨场景完整意图的承接与使用习惯，具体覆盖范围需要逐条验证。
- **部门墙**：一个完整需求可能跨越多个业务，各自拥有数据、接口、授权、流量和收入目标。即使功能能够连接，还要协调谁负责最终交付、失败后谁处理、收入与成本如何归属。若各业务优先优化自身指标，统一 Agent 的选择与执行就可能受到限制。这是对组织约束的机制分析，阿里的实际协作情况仍需案例支持。
- **IAA / IAP**：此处按移动应用常用含义理解，IAA（In-App Advertising）为应用内广告变现，IAP（In-App Purchase）为应用内购买，例如购买功能、额度或会员权益。两者可以混合使用，术语定义与混合模式见 [Google AdMob 官方说明](https://admob.google.com/home/resources/what-is-admob/)。

将这两种模式用于 Personal Agent 分析时，需要追问收入与用户目标如何关联。广告收入可能使推荐与排序受到商业关系影响，需要披露赞助与选择依据。内购让用户直接为能力付费，也需要用完成质量、持续使用和付费价值检验激励是否一致。跨业务交易还可能有佣金或导流收入，应单独分析，不能直接等同于 IAP。

这三个问题相互关联。意图入口决定 Agent 能接到什么需求，组织协作决定需求能否跨业务完成，商业化影响方案选择与交付激励。验证时可跟踪一条完整任务，观察需求从哪里进入、在哪次业务交接中断、用户是否需要重新描述，以及最终结果和收益分别由谁承担与获得。

### 个人 Agent 的三层形态：手机 / 专业电脑 / 企业 IT 系统（indigo，2026-10）

> 来源：[indigo (@indigox) 推文](https://x.com/indigox/status/2105924545354100937)（2026-10-02）。第二、三层来自配图，本次已逐列核对；原图保存在本笔记资源目录。同一天的引用帖是该推文作者预告的个人 Agent 直播（讨论 Grok Bot / Muse / ChatGPT dots 的体验）：[引用帖](https://x.com/indigox/status/2105914048651125046)。

![个人 Agent 的三层形态：普通用户、专业用户与企业用户](./AI-Agent-Product&PE/indigo-agent-three-layers-20261002.jpg)

- **第一层（推文正文原文）**：普通用户 ≈ 手机，拥有一个 Personal Agent——帮你管日程、整理信息、安排出行、调用生活服务；手机、眼镜、手表都只是入口，背后是同一个 Agent；它主要跑在云端、调用云端模型，一台小 VPS 就能承载。
- **第二、三层（只在图中）**：配图是一张三层对照表，可辨认的骨架为——用户类型 **普通用户 Consumer / 专业用户 Pro User / 企业用户 Enterprise**；设备形态 **手机与可穿戴设备 / 专业电脑 / 企业 IT 系统**；部署形态（手机 · 眼镜 · 手表 / 本地 · 云端 / 云端 · 私有环境）；Agent 形态 **个人 Agent / Agent 组合 / Agent 基础设施**；目标 **处理日常事务 / 形成工作闭环 / 支撑组织流程**。
- **读取边界**：推文可见正文在配图处截断；上面的第二、三层来自图中标签与箭头关系。配图没有展开各层的实现规格，不据此推断硬件必需性、企业部署细节或能力成熟度。
- **对主线的信号**：这张图的价值是把 personal agent 的讨论从「某个产品好不好用」提升为**按用户类型分层**的坐标——同一套能力在消费级是「一个 Agent、多入口」，到专业用户要变成「Agent 组合 + 本地 / 云端协同的工作闭环」，到企业则成为「Agent 基础设施 + 私有环境」。与本节其它条目互为参照：[Comma](#commaafk永不下班的-personal-agent) 是消费级的完整样本，[Grok Bot / Muse](#agent-tobtoc-产品) 覆盖「专业用户」那一层的多 Bot 与工作台形态，[Raft](#raft原-slockhuman-agent-协作空间) 与 [Flowith Matrix](#flowith-matrix从-agent-workspace-到-agent-company) 更接近「组织」那一层。
- 作者预告的 Personal Agent 直播发布后，可用来校准这张分层图；本次未读取直播内容。

## Agent 领域概述

从需求端观察，目前 Agent 领域存在三条明显主线：
1. **以 Coding 能力为核心支撑的 General Agent（通用智能体）**
2. **垂类 Agent**
3. **Agent organization / company runner**：把多个 agents 编成团队、部门或公司，核心竞争从单次模型能力转向 control plane、权限、记忆、预算、审计和结果交付。

ICLR 2025/2026 Agent 方向论文的综合启示：Agent 系统设计应以 protocol/schema 为底座、以 workflow 和 benchmark 为驱动、以 artifact/memory/recover 为核心运行能力。优先收敛 workflow 显式定义、benchmark runner、schema/protocol 层、memory update policy，而非过早扩张复杂多 Agent 协作。

产品层还要检查**委派成本**：持久记忆、后台执行、审批、恢复与结果返回是否接成连续体验，是否减少用户的人工路由和重复决策。Grok Bot 与 Muse 表明 runtime 与 control plane 的能力会重叠，竞争边界应按交付结果与控制语义判断，见上文 [Agent ToB&ToC 产品](#agent-tobtoc-产品)。

Multi-agent 的产品形态也可以按 sharing model 切：全量 shared workspace、mailbox + task / event ledger、session-to-session dialogue。Tutti 更像 shared workspace，Claude Code Agent Teams 主要是 mailbox + dialogue，LoopX 的短中期价值是把 mailbox + ledger 做成可恢复的 state kernel。概念层整理见 [SubAgent / Agent-as-Tool / MultiAgent](./AI-Applied-Algorithms.md#subagent--agent-as-tool--multiagent从多开模型到上下文与证据控制)。

OpenAI ICML Q&A 图文线索给出的产品侧判断是：下一阶段 agent 产品不会只拼“单次回答更聪明”，而会拼长程运行、动态环境、可信 eval、样本效率、系统可靠性、个性化、可解释性和 human control。编码仍是最先商业化的入口，但更大的产品形态会走向交互式创作、完整项目代理、企业系统连接、AI for Science 和按任务 / 结果 / 成本节省定价。技术层整理见 [OpenAI ICML Q&A 图文线索](./AI-Applied-Algorithms.md#openai-icml-qa-图文线索下一阶段竞争从单次推理转向长程系统能力)。

个人 Agent 还需明确平台利益、跨设备身份与执行边界，见 [平台边界与利益一致性](#个人-agent-的平台边界与利益一致性)。

### Agent Scaling 与群体智能

#### 核心概念

Agent Scaling 指的是通过多个 Agent 协作来完成复杂任务，而非依赖单个 Agent。这一方向与 OpenClaw 的多 Agent 路由架构高度相关。

#### 典型案例

1. **Generative Agents（斯坦福大学 & Google Research）**
   - **论文**：Generative Agents: Interactive Simulacra of Human Behavior
   - **来源**：https://arxiv.org/abs/2304.03442
   - **定位**：生成式智能体——模拟可信人类行为的计算软件代理
   - **核心架构**：
     - **Memory Stream（记忆流）**：长期记忆模块，用自然语言记录代理的完整经历
     - **Reflection（反思）**：随着时间推移将记忆综合成更高层次的反思
     - **Planning（规划）**：将结论和当前环境转化为高级行动计划
   - **实验环境**：Smallville——类似 The Sims 的沙盒环境，25 个代理
   - **涌现的社会行为**：
     - **信息传播**：代理之间通过对话传播信息（如选举候选人消息）
     - **关系记忆**：代理形成新关系并记住与其他代理的互动
     - **协调**：从单一用户指定的"举办情人节派对"意图开始，代理自主传播邀请、认识新朋友、相约参加派对、协调准时到达
   - **技术亮点**：
     - 记忆检索模型结合相关性、时效性和重要性
     - 反思和规划反馈到记忆流中，影响未来行为
     - 通过消融实验验证观察、规划、反思三个组件对行为可信度的关键作用

2. **Moltbook（AI 版 Facebook）**
   - 定位："群体智能"的实验
   - 特点：模拟社交媒体环境，多个 Agent 互动协作

3. **Minibook**
   - 背景：黄东旭受 Moltbook 启发开发
   - 机制：通过三个不同角色的 Agent 分工协作
4. **内容生产领域的多 Agent 协作**
   - **动画制作 Agent OiiOii**
   - **影视制作 Agent MovieFlow**
   - 特点：基于内容生产流程的角色分工，将复杂工作流拆解为多个专业化 Agent
5. **"明日新程"：多智能体 Agent 框架**
   - 定位：通用的多 Agent 协作框架
   - 特点：支持复杂任务的拆解与协同

#### Stripe 总裁约翰·科里森：今年会出现一定规模 Agents 之间交易

> 参考来源：[对话Stripe总裁约翰·科里森：今年会出现一定规模Agents之间交易｜甲子光年](https://m.thepaper.cn/newsDetail_forward_32659759)、[Stripe 联合创始人:区块链可能需要每秒 10 亿次交易才能满足未来 AI agent 的需求](https://finance.sina.com.cn/blockchain/roll/2026-02-26/doc-inhpcqkn4385037.shtml)

Stripe 总裁约翰·科里森在年度公开信中表示，随着 AI Agent 逐步成为互联网交易的主要执行者，我们正在进入一个"商业系统正在从'以人为操作中心'，转向'为智能体设计'的新阶段"。

**核心观点**：

* **AI Agent 开始大规模参与商业活动**：虽然现在大家都在讨论这个趋势，但目前还没看到这类交易大规模爆发，不过这一天已经非常近了
* **今年会出现一定规模 Agents 之间交易**：看看大家对 OpenAI 和 Anthropic 相关产品的巨大热情就知道，我们已经能看到 AI Agent 在无人监督的情况下代表人类采取行动了
* **区块链基础设施的扩容需求**：随着 AI Agent 逐步成为互联网交易的主要执行者，链上交易需求可能大幅增长，未来区块链网络或需支持超过 100 万 TPS，甚至达到 10 亿 TPS才能满足
* **Stripe 正在思考当 AI Agent 开始大规模参与商业活动时会发生什么**：作为一家可编程金融服务公司，Stripe 正在为这个未来做准备

#### 技术架构要点

多 Agent 系统的关键技术挑战：
- **角色定义与分工**：如何为不同 Agent 定义清晰的角色和职责边界
- **通信协议**：Agent 之间如何高效传递信息和协调动作
- **任务拆解与分配**：如何将复杂任务自动拆解为子任务并分配给合适的 Agent
- **状态同步**：多个 Agent 如何共享和同步全局状态
- **冲突解决**：当 Agent 之间产生冲突时的决策机制
- **可观测性**：如何让多 Agent 的协作过程可追踪、可调试

**IoA（ICLR 2025）** 的启示：多 Agent 协作不能只靠"多开几个 agent"，真正关键的是协议、路由、编组与会话控制。详见 [AI-Applied-Algorithms.md - Agent Overview](./AI-Applied-Algorithms.md)

#### 与 OpenClaw 的关联

OpenClaw 的设计已经体现了多 Agent 的思想：
- **Multi-agent Routing**：支持将不同渠道或任务路由给不同的 Agent 处理
- **Workspaces + Per-agent sessions**：不同工作区隔离，每个 Agent 独立会话
- 这为进一步扩展群体智能能力提供了良好的基础架构

#### 未来研究方向

- **自组织协作**：Agent 能够自动发现并组织协作，无需人工预设角色
- **学习与进化**：多 Agent 系统能够从协作经验中学习，持续优化协作策略
- **大规模协作**：成百上千个 Agent 同时协作，解决超大规模问题
- **人机混合协作**：人类与 Agent 无缝协作，发挥各自优势

#### 深度访谈：YouWare 创始人明超平谈 AI Coding 与多 Agent 协作

&gt; 来源：[晚点对话明超平：他们不信 AI coding 会是新的创作方式，我很开心](https://mp.weixin.qq.com/s?__biz=MzU3Mjk1OTQ0Ng==&amp;mid=2247526325&amp;idx=1&amp;sn=79eb15c91d4368f2227ef469a4634af9)

**核心观点**：

1. **未来会有两种 Agent**：
   - **调度型 Agent**：本质上像一个 OS（操作系统），直接面向用户
   - **被调度的 Agent**：按需被调用来完成具体任务
   - 类比：用户说"我想做一个设计"，调度型 Agent 会分解需求、匹配工具，在调用列表里可能有 100 个可选的设计 Agent

2. **Agents 网络的三重网络效应**：
   - 人和人之间
   - 人和 Agent 之间
   - Agent 和 Agent 之间
   - 网络价值和节点数的平方成正比，Agent 之间的通讯带宽远超人类

3. **Agent Rank**：
   - 搜索里的 page rank 可能会变成 Agent Rank
   - 早期用户是谁、沉淀了什么数据--这是品位、偏好和差异化的能力

4. **Less Structure, More Intelligence**：
   - 不要追求可控，把产品做成 20% 的 AI + 80% 的结构或工程，这样能被模型杠杆的部分就相对少
   - 好的公司必须被一个技术周期里最主流的趋势赋能
   - 判断 AI 产品价值：看它对 token 消耗是在加速还是放缓？是不是在最大化利用智能红利？

5. **Value per Token**：
   - 把智能转换成代码，是 token 价值最大化的路径
   - 代码可复用，且本身是高价值商品
   - 代码信息熵低、表达标准统一、验证成本低
   - 社区进一步放大单 token 的价值：一个 vibe coding 作品被放到社区，不仅能被复用，还能激发其他人的创作和消费

6. **未来的创作方式**：
   - 终极 coding 不再是人在写代码，而是人在做挑选
   - 创作行为变化：未来每个人可能有点像导演，摄影师、剪辑师把东西给你，你选就好了
   - 人的创意反而会得到更大激发，诞生更有意义的创作方式

7. **冷启动与社区调性**：
   - 可以不喜欢某种内容，不推荐它，但不该用平台价值观去直接评判它
   - 社区调性、文化是通过一系列小选择一点点长出来的
   - 人会对环境做出反应：进入一个社区，看到的是创意类作品，还是搞笑段子，还是擦边内容，会直接影响后续行为

**产品洞察**：
- Instagram 的启发：抓住手机摄像头普及、"手机摄影师"诞生的浪潮，用"滤镜"功能让照片更好看，给了大家一个分享照片的社区
- 此刻的 vibe coding 也是一样：Anthropic 一马当先，OpenAI 和 Google Gemini 也跟着卷，但更大的机会可能在于谁来承接这波新创作者
- 新机会是为新一批创作者设计一种新分享方式：不是让你贴一段 HTML 把程序跑在本地，而是用一个 URL 链接让别人也能体验你的作品

**创业哲学**：
- 两个核心追求：要好玩，也得足够大
- 如果有两条路：一条成功率为 1%，但不够好玩、不够大；另一条成功率只有 0.001%，但足够好玩、足够有想象力--一定选后者
- Think Different：为了不同而不同，真正做出不一样的东西很难，只有极致强调"不一样"，才可能得到有意思的解法
- Trust Default：默认信任，公司没有年假上限，也不审批请假
- 中国团队也可以做自己：有自己的品位、审美、偏好，而且完全有能力、资源和人才去实现这些东西



### PAHF（Personalized Agents from Human Feedback）

> 来源：[Meta最新研究：让AI真正读懂你的心](http://xhslink.com/o/6la6P9x5WsL)
> 整理时间：2026-02-26

随着 OpenClaw 的流行，相信会有越来越多个人助理的研究 paper。

#### 核心痛点

现在的 AI 智能体虽然聪明，但往往不懂用户。主要问题有两个：

1. 遇到新用户时，因为没有历史数据，AI 不知道该怎么做。
2. 用户的喜好是会变的（比如以前爱喝可乐，现在爱喝茶），但 AI 往往只记住了旧习惯，无法适应变化。

#### 解决方案：PAHF（Personalized Agents from Human Feedback）

Meta 和普林斯顿等机构提出了一种新框架：PAHF（Personalized Agents from Human Feedback）。它不再依赖死板的历史数据，而是像人一样，在互动中"持续学习"。

PAHF 通过一个"三步循环"来通过反馈不断进化：

1. **行动前询问（Pre-Action）**
   - 如果 AI 发现指令模糊或不确定你的喜好，它会先开口问（例如："你想要哪种饮料？"）。这解决了"新用户"没有数据的问题。

2. **执行行动（Action）**
   - 结合你的回答和它记忆库里的信息，去执行任务。

3. **行动后反馈（Post-Action）**
   - 这是最关键的一步。如果 AI 做错了（比如它以为你还喜欢可乐，但其实你现在喜欢茶），用户给出纠正反馈。AI 会立刻更新自己的"显式记忆"，覆盖掉旧的喜好。这解决了"喜好变迁"的问题。

研究证明，单纯靠"行动前问"或"行动后改"都不够完美：

- **只靠问**：一旦 AI 觉得自己懂了（哪怕是旧知识），它就不问了，导致一直做错。
- **只靠改**：前期试错成本太高，总得做错一次才能学会。

PAHF 把两者结合，既能快速上手新用户，又能灵敏捕捉用户的喜好变化。

未来的 AI 助理不会再是一个固执的机器，而是一个能听懂纠正、能记住你最新习惯的"养成系"伙伴。

   - 价值：展示了角色化多 Agent 协作的可行性

### Teamo

> 知友夕小瑶团队推出 Agent 产品 Teamo，主打超级搜写功能，有哪些亮点？ - 从不毒舌可达鸭的回答 - 知乎
> https://www.zhihu.com/question/1915818280955897431/answer/1916251134655443682

### Manus

https://manus.im/app

*   **2025-2026 行业回顾与 Manus 访谈**：
    *   **R1 爆火原因**：开源、思考过程可见 (CoT)、以及一个（至今为止都）非常简陋的 APP。
    *   **关于"套壳" (Wrapper)**：
        *   **安迪比尔定律 (Andy and Bill's Law)**：硬件提高的性能，很快被软件消耗掉。套壳本身毫无问题，是商业和技术最正常的行为。
        *   **分工与价值**：微软不用自己造 CPU（Intel），NV 不用亲自去无尘间操作光刻机（台积电）。Claude 也没涉足 IDE，但这不妨碍 Cursor 成为值得尊敬的公司。
        *   **核心**：商业模式的本质在于创造价值，而非必须全栈自研。

### τ-bench / τ²-bench：Tool-use Agent 评测

> 来源：[τ-bench 论文](https://arxiv.org/abs/2406.12045)、[τ²-bench 论文](https://arxiv.org/abs/2506.07982)、[tau2-bench GitHub](https://github.com/sierra-research/tau2-bench)、用户截图。

**核心定位**：τ-bench 系列不是静态问答 benchmark，而是模拟真实 customer support 场景下的 tool-use agent 评测。Agent 需要在多轮对话中遵守 policy、调用领域 API，并让最终数据库状态满足任务目标。

- **τ-bench**：用户由语言模型模拟，agent 拥有工具和 policy，评测主要看最终 DB state 是否和目标一致。它强调“真实业务规则 + 工具调用 + 多轮交互”。
- **τ²-bench**：进一步引入 dual-control setting，用户也能通过工具改变共享环境状态。它更接近真实技术支持：agent 不只是自己调工具，还要和会操作设备/环境的用户协作。
- **对 Agent Harness 的价值**：tau2 适合做 procedure memory / OpenViking context injection 的 eval substrate，因为它能观察 memory 是否改变了 tool sequence、DB diff、用户协作效率和最终 task outcome。

**pass^k 指标**：

- `pass^k` 不是“第 k 轮 repeat 的平均分”，也不是代码 benchmark 常见的 `pass@k`（k 次里至少一次成功）。它衡量的是：同一个 task 重复试验中，随机抽 k 次，这 k 次全部成功的概率。
- 对单个 task，如果一共跑了 `n` 次 trial，其中 `c` 次 reward=1，则：

$$
\mathrm{pass}^{k}(\mathrm{task}) = \frac{\binom{c}{k}}{\binom{n}{k}}
$$

- 最终指标是对所有 task 的 `pass^k(task)` 取平均，再乘 100。若 `c < k`，该 task 的 `pass^k` 为 0。
- 这个指标比 `pass@k` 更严格：`pass@k` 关心“多试几次总有一次成功”，`pass^k` 关心“同类任务反复出现时是否每次都稳定成功”。对 customer support / tool-use agent 来说，它更接近生产可靠性，而不只是单次能力上限。

### OpenViking：AI Agents 上下文数据库

> 来源：[OpenViking 官网](https://openviking.ai/)、[OpenViking GitHub](https://github.com/volcengine/OpenViking)、[Golang 集成实践](https://blog.csdn.net/shaobingj126/article/details/157869295)、[多仓库代码语义检索实战](https://mp.weixin.qq.com/s/atv7FQON8X-qmsB0PnZlVw)。以下为基于公开文档和开源代码的分析，不包含内部设计文档链接。

**核心定位**：OpenViking 不是传统“向量库 + RAG”包装，而是面向 Agent 的上下文数据库。它用 `viking://` 文件系统范式组织资源、记忆、技能和会话归档，让 Agent 可以按 URI 检索、浏览、读取、更新上下文，而不是把所有材料压成扁平 embedding 池。

**关键机制**：

- **分层上下文**：L0 摘要用于快速召回，L1 overview 用于定位和导航，L2 detail 按需读取原文。核心价值是把“先粗召回、再导航、最后取细节”做成上下文协议，降低 token 浪费。
- **目录递归检索**：先全局找相关目录，再在子目录里精搜；比单次向量 top-k 更适合多仓库、多文档、多层级知识库。
- **内容与索引分离**：VikingFS / AGFS / VectorDB 分层，分别处理 URI 抽象、内容存储和向量/元数据索引。
- **记忆生命周期**：从源码看，OpenViking 已经有 session archive、summary、memory extraction、dedup、merge、delete、vectorize、diff update，而不只是 recall。

**API 设计重点**：

- 核心抽象不是 `search(query)` 单点能力，而是一组上下文文件系统动词：`add_resource` / `search` / `read` / `ls` / `overview` / `put_context` / `get_context`。
- `add_resource` 负责把 GitHub repo、本地目录、文档等外部资源接入 `viking://` 空间；`search` 负责语义召回；`ls` / `overview` 负责让 Agent 像浏览目录一样收窄范围；`read` 负责按需取 L2 细节。
- `PutContext` / `GetContext` 的意义更大：它把“记忆写入/读取”做成显式 API，而不是隐藏在聊天历史或向量库副作用里。这为 session commit、memory extraction、diff update、回放评估提供了稳定边界。
- 对 Agent 来说，这套 API 把上下文从“塞进 prompt 的文本”变成“可寻址、可导航、可增量更新的外部状态”。这是 OpenViking 比普通 RAG 更像 Agent runtime substrate 的地方。

**版本化 memory 与 time-travel policy view**：

- OpenViking discussion #2277 进一步把 memory 文件做成版本化状态：正文保存 latest content，`VERSION_HISTORY` 保存 reverse diff 链，`read/search(data_version=X)` 可以还原某个历史版本下的 memory view。
- 这个设计的核心不是审计，而是避免 future knowledge 污染历史归因：一次 task 执行时看到的是当时的 `policy view`，而不是事后被更新过的 latest memory。
- 一期方案采用最新向量索引召回，再把候选文件 materialize 到目标 `data_version`。这降低了多版本向量存储成本，但历史检索只是近似；若要严格复现过去某次 memory consumption，还需要记录当时的 query、candidate set、index version、score 和 injection trace。
- 更通用的系统设计解释见 `Software-Engineering.md` 的 `Event Sourcing：用事件日志重建系统状态`。一句话：OpenViking 的 latest memory file 是 projection，版本链和 memory event 才是可回放、可归因的状态历史。

**多仓库代码问答实战**：

- 文章在 157 个真实代码仓库上选取 10 个代表性问题，对比三种方式：本地 workspace 检索、OpenCode + OpenViking 插件、原生 VikingBot。
- 在统一使用 GLM 4.7 的前提下，“较好”比例从本地检索的 4/10 提升到 OpenViking 插件的 8/10、VikingBot 的 9/10；“较差”比例从 3/10 降到 1/10 和 0/10。
- token 成本也下降：总输入 token 从 625,183 降到 323,294 和 216,331；中位数从 486,128 降到 292,722 和 213,863。
- 结论不是“语义检索更聪明”这么简单，而是：多仓库代码理解需要一个可持续更新的上下文数据库，否则 Agent 只能在当前 workspace 里盲搜，容易漏掉跨仓依赖、业务链路和历史约束。

**OpenClaw 记忆插件 2.0**：

- 新插件基于 OpenClaw 的 ContextEngine，要求 OpenClaw `>= v2026.3.7`。
- 新插件名为 `openviking`，替代旧的 `memory-openviking`；旧插件只支持 OpenClaw `2.10.x` 到 `2026.3.6`，在 3.7 以上可能导致 Agent 无响应或卡住。
- 2.0 的重点是降低安装部署门槛，并补齐写入、读取、安装成功的验证路径。

**开源实现补充：Session 能否承载一次任务 trajectory**：

- 公开文档里的 Session 更像“会话级工作记忆 + 归档 + 记忆抽取”容器，而不是天然的 RL trajectory schema。它提供 `add_message`、`ContextPart`、`ToolPart`、`used(contexts, skill)` 和 `commit()`：可以记录消息、上下文注入、工具调用、实际使用的 context / skill，并在 commit 后归档与抽取长期记忆。
- 因此，一个可行映射是：把一次 agent task run / episode 当成一个 OpenViking session。task instruction、observation、agent response 进入 messages；tool call 进入 `ToolPart`；被注入的 memory / resource / skill 进入 `ContextPart` 或 `used()`；任务结束后 `commit()` 形成 archive / overview / memory extraction。
- 但这只能作为 coarse trajectory 容器。Agent Harness 仍应自己保存细粒度 replay/eval 事件：`step_id`、环境状态、DB diff、tool correctness、reward / evaluator delta、memory exposure id、paired replay branch、token/latency cost。否则只能复盘“这次会话用了哪些上下文”，很难训练 `should_retrieve`、query generator 或 memory reranker。
- 更合理的边界是：OpenViking session 负责可寻址上下文、会话归档和长期记忆抽取；Agent Harness 负责 step-level trace、counterfactual replay、outcome feedback 和 label 生成。两者之间通过 session id / context URI / memory exposure id 对齐。

**开源实现补充：索引结构**：

- 从公开源码看，当前 OpenViking 更接近“统一 context collection + 逻辑类型隔离”，而不是三套完全独立的 memory / resource / skill 物理索引。
- `CollectionSchemas.context_collection()` 定义了统一 schema：`id`、`uri`、`type`、`context_type`、`vector`、`sparse_vector`、`level`、`abstract`、`active_count`、owner/account 字段等。`context_type` 用于区分 `resource`、`memory`、`skill`。
- 类型隔离主要发生在 URI 和检索层：memory 位于 `viking://user/memories` / `viking://agent/memories`，resource 位于 `viking://resources`，skill 位于 `viking://agent/skills`；`find()` 会基于 target URI 推断 context type，`search()` 可结合 session context 做 intent analysis，生成 typed queries 后分别检索 memory / resource / skill。
- `HierarchicalRetriever` 的根目录选择也体现了这一点：`ContextType.MEMORY` 对应 user/agent memories，`RESOURCE` 对应 resources，`SKILL` 对应 agent skills。也就是说，早期“memory/resource/ability 独立索引”的设计直觉，在开源实现里更像是统一索引上的 type-aware routing / filtering / rerank。

公开源码参考：[Session 文档](https://github.com/volcengine/OpenViking/blob/main/docs/zh/concepts/08-session.md)、[Storage 文档](https://github.com/volcengine/OpenViking/blob/main/docs/zh/concepts/05-storage.md)、[Retrieval 文档](https://github.com/volcengine/OpenViking/blob/main/docs/zh/concepts/07-retrieval.md)、[`collection_schemas.py`](https://github.com/volcengine/OpenViking/blob/main/openviking/storage/collection_schemas.py)。

**对当前 Agent Harness / OpenViking 主线的启发**：

- 记忆和上下文主线应优先对齐 OpenViking，而不是自造重型 memory stack。演进路径：trivial memory demo -> OpenViking integration -> OpenViking feature extension。
- worker-specific memory view 不应另起一套存储，先做成 retrieval policy：共享 OpenViking substrate，按 role / task / context_type 做 recall、filter、rerank、context packing。
- Harness 的 `procedure memory injection replay` 可以借 OpenViking 承载上下文读写，但评估必须独立：比较无 memory / 有 memory 下的 task outcome、tool sequence、error class 和 token cost。
- 如果要利用 OpenViking session 维护 task trajectory，建议先做最小对齐实验：一条 tau2 run 写入一个 session，同时在 Agent Harness trace 里记录 `session_id`、`context_uri`、`memory_exposure_id` 和 evaluator delta；不要把 OpenViking session 本身误当成完整 replay substrate。
- 多仓库代码问答结果说明，OpenViking 适合做 AI infra open-source contribution loop 的 substrate：让 Agent 自动研究 vLLM / SGLang / verl / Ray 等仓库时，不再局限单 repo workspace，而是构建可更新的 repo context database。

### TencentDB Agent Memory：团队记忆的产品与工程实践

> 来源：[腾讯技术工程：任何错误只犯一次——TencentDB Agent Memory 的团队记忆实践](https://mp.weixin.qq.com/s/-ghlUNmB8HvzX9cFYXlDKg)，2026-08-18；开源仓库 [TencentCloud/TencentDB-Agent-Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory)（MIT，2026-08 约 2.37 万 star）；WorkBuddy 接入见 [agent-adapters/workbuddy.ts](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/97f94654280b2932c35ba4806a491999ed244cc9/MemoryProxy/src/agent-adapters/workbuddy.ts) 与 [workbuddyHandler.ts](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/97f94654280b2932c35ba4806a491999ed244cc9/MemoryProxy/src/workbuddyHandler.ts)。

**定位**：腾讯把“团队记忆”定义为把团队在真实任务中产生的背景、知识、代码关系和工作方法，转成可检索、可组合、可追溯、可授权、可持续更新的 Agent 资产，并在后续任务中按需装配。它不是无限保存聊天记录，也不是给知识库加一个向量索引；它管理的是信息从产生、抽象、审核、调用到失效的完整生命周期，回答“这条信息属于谁、在哪个版本成立、谁有权使用、应该装配给哪个 Agent、用后如何修正”。

**产品链路**：Memory Hub（治理和调度）→ Memory Pack（进入人和 Agent 的任务现场）→ 四类资产（Chat Memory / Wiki / CodeGraph / Skill）。资产跟 Team 走，而不是跟某个 Agent 或框架走；框架中立不是为兼容更多工具，而是让记忆真正属于团队，不随账号、会话或宿主迁移而清零。

**关键机制**：

- **L0→L3 渐进提炼**：Conversation → Atom → Scenario → Core/Persona。上层降低阅读量，下层保留原始证据，任何抽象都能沿来源锚点回到 L1/L0，防止多轮总结后失真。
- **路由不是一次全库相似度搜索**：先身份/ACL 缩小范围，再做固定绑定，再浮动召回（BM25 精确检索 + 向量 + RRF 融合），最后按角色、优先级、版本和 Token 预算装配 Memory Pack。
- **渐进式暴露**：Prompt 只告诉 Agent“有什么、为什么可能有用”，细节通过 `/v3/tools/list` 发现、`/v3/tools/call` 按需读取，避免把整库塞进上下文。
- **资产形成四步**：证据切分 → 候选抽取 → 作用域绑定 → 验证后升级；未验证轨迹先作低权重背景，测试/提交/Review 支持后才进入稳定记忆或共享 Skill。负反馈可以降权、撤回、过期。

**证据与边界**：

- 2,600 Session → 5,081 Task → 48,114 候选 Pair → 22,361 canonical Relation，其中只有 231 条三类强关系；这组数据说明“相关”远多于“可复用”，资产必须有强/弱/背景参考的置信分层。
- 2,203 个卡点里 1,350 个是逻辑返工（远多于 269 个缺少上下文），所以团队记忆不能只做“找资料”，还要保存决策理由、失败路径、适用条件和验证方式。
- SWE-bench 相关 Case 上完成率 60% → 80%；Top-50 超长难任务通过率 17% → 20%，成本 887.64 → 717.78 美元，turn 数降约 19%。
- 边界：内部自动化分析不是人工金标、没有置信区间；结果是四类资产组合后的整体结果，不展开单资产；不能外推成“所有研发任务提升 20 个点”。

**六条设计原则**（可直接沉淀为 memory contract）：记忆目的不是保存历史而是继承状态；资产价值是降低下一次任务的不确定性；抽象与证据必须同时保留；资产要原子化、可组合、按任务装配；必须有生命周期（新增/Review/发布/Fork/合并/降权/锁定/过期/删除）和负反馈；必须与模型和 Agent 框架解耦。

**对当前主线的启发**：

- 与 OpenViking 对照：两者都做分层、可追溯、可装配的记忆；TencentDB 更强调 Team/ACL/审核/版本/生命周期这类企业治理，OpenViking 更像 agent 上下文文件系统。若 LoopX 要做团队记忆，缺的往往不是 recall，而是 role / scope / version / review / fork / rollback 这层治理。
- WorkBuddy 是这套记忆的端到端宿主入口：仓库已有 WorkBuddy adapter（Responses API + 四段 memory 占位注入），说明团队记忆先做成框架中立资产层，再由 WorkBuddy / CodeBuddy / OpenClaw / Hermes 各自消费。
- 腾讯作为后来者选的是“团队记忆”这个在 memory 领域竞争较少、但企业价值明确的点，再用 CodeGraph / Wiki 这类实用增量降低冷启动；开源优先的战略意图是先把记忆资产层做成事实标准并吸收生态贡献，WorkBuddy 等端到端产品负责商业化变现。

### MemPalace：AI 记忆系统的"宫殿范式"

> [https://github.com/milla-jovovich/mempalace](https://github.com/milla-jovovich/mempalace)
>
> 一个启发是，它能提供相比文件跳转，更灵活的路径关系（图路径）

**核心理念**：Store everything, then make it findable（存储一切，然后让它可被发现）。与其他记忆系统让 AI 决定什么值得记住不同，MemPalace 存储所有对话，再通过结构化组织使其可检索。

**设计哲学**：

1. **The Palace 结构（宫殿范式）**
   - **Wings（翼）**：人员和项目
   - **Halls（厅）**：记忆类型
   - **Rooms（室）**：具体想法
   - 灵感来自古希腊记忆术——将想法放置在虚拟建筑的房间中，通过"走遍建筑"来回忆
   - 结构化组织本身提升检索效率 34%

2. **AAAK 压缩方言**
   - 面向 AI Agent 的无损压缩方言
   - 30x 压缩率，零信息损失
   - ~170 tokens 加载数月上下文
   - 纯文本结构，无需解码器/微调/云 API，兼容任何文本模型

3. **本地优先**
   - 完全本地运行，无外部 API 调用
   - ChromaDB 本地存储
   - 数据隐私和成本控制

**基准测试**：
- LongMemEval R@5：96.6%（零 API 调用）
- LongMemEval R@5：100%（配合 Haiku rerank）

**三种挖掘模式**：
- **Projects**：代码、文档、笔记
- **Convos**：Claude、ChatGPT、Slack 导出对话
- **General**：自动分类为决策、偏好、里程碑、问题、情感上下文

**与 OpenViking 的对比**：

| 维度 | OpenViking | MemPalace |
|------|-----------|-----------|
| 组织范式 | 文件系统（viking://） | 宫殿（wings/halls/rooms） |
| 核心能力 | 分层加载（L0/L1/L2） | AAAK 压缩（30x） |
| 设计哲学 | 按需加载，优化 Token | 存储一切，结构检索 |
| 技术栈 | VikingFS + VectorDB | ChromaDB + AAAK |
| 适用场景 | 长周期任务、上下文管理 | 对话记忆、经验沉淀 |

**快速开始**：
```bash
pip install mempalace
mempalace init ~/projects/myapp
mempalace mine ~/projects/myapp
mempalace search "why did we switch to GraphQL"
```

**对本项目的启发**：
1. **存储策略**：可考虑"存储一切"而非"选择性存储"，避免信息丢失
2. **结构化组织**：宫殿范式提供了一种直观的记忆组织方式，适合人类理解和导航
3. **压缩技术**：AAAK 的无损压缩思路值得借鉴，特别是对长对话历史的处理
4. **本地优先**：强调数据隐私和成本控制，适合企业级部署




### HiAgent

![image-20250616205439328](./AI-Agent-Product&PE/image-20250616205439328.png)

### 火山引擎 AI知识管理

![image-20250617213353090](./AI-Agent-Product&PE/image-20250617213353090.png)

![image-20250617213524820](./AI-Agent-Product&PE/image-20250617213524820.png)

### **腾讯云的营销自动化产品"企点营销云"**

* 已服务很多零售客户，以前基于通用大数据模式，结合线上线下用户行为，建立用户画像，从新用户到首次购买、复购，再到会员的整个流程优化。我相信随着更多企业用智能体给营销加持，这类营销场景有大的提升空间。 最近我们帮一个连锁零售客户--绝味食品--做了一个营销增收项目。项目中，我们用了多个Agent来提升营销管线的不同环境，最终结果让所有人都很惊讶。对比专家组，效果达到了3倍的提升。



### 语鲸

https://lingowhale.com/topics



### 微舆

一个学生基于vibe coding做的开源项目，冲到github start增长第一。做的事情是搜集国内外30+主流媒体和评论得到报告，类似深度研究，体现了AI在信息获取与整合方面的潜力。

### 万物追踪

在小红书传播很快的ToC产品（后因未找到盈利路径下线）。核心功能是，输入一个想关注的事，比如"Agent技术"，会每天基于网络信息给与总结。其亮点在于用户可以主动定义追踪的主题，满足了个性化的信息聚合需求。






### 行业思考 & 文化

*   **做技术的人，谦逊而不谦卑 (Humble but not Submissive)**
    *   **圈层文化差异**：
        *   **Infra 圈**：倾向于"低声下气"，多为自嘲。
        *   **应用圈**：倾向于"趾高气昂"，往往过度肯定自己。
        *   **理想状态**：保持谦逊（Humble）但不谦卑，避免自欺欺人。
    *   **Agent 领域的反思**：
        *   **拒绝 Overclaim**：学术界/工业界部分 Agent 工作存在严重的 Overclaim 现象（"在学校挂几面旗旗，让大家看看世界上最没用的研究是什么样的"）。
        *   **信任与崩塌**：在 AI 时代，实现和验证 Idea 的速度极快。一个团队建立信任很难，但一次 Overclaim 就可能导致信任崩塌。
        *   **标准**：**Humble, Modest, and Love**. Do not overclaim yourself.

## 本地开发

### OpenAI API

* https://openaicto.com/ 不被拦截的中文版文档

* chat API和completion API

  * **Completion API**：续写文本，多用于补全场景。https://platform.openai.com/docs/api-reference/completions/create
  * **Chat API**：多轮对话，但可以用对话逻辑完成任何任务，包括续写文本。https://platform.openai.com/docs/api-reference/chat/create

  * 说明：
    * Chat 是主流，有的大模型只提供 Chat
    * 背后的模型可以认为是一样的，但也不完全一样
    * Chat 模型是纯生成式模型做指令微调之后的结果，更多才多艺，更听话
  * Temperature 参数很关键
    * 执行任务用 0，文本生成用 0.7-0.9
    * 无特殊需要，不建议超过 1

```python
def get_chat_completion(session, user_prompt, model="gpt-3.5-turbo"):
    session.append({"role": "user", "content": user_prompt})
    response = client.chat.completions.create(
        model=model,
        messages=session,
        # 以下默认值都是官方默认值
        temperature=1,          # 生成结果的多样性。取值 0~2 之间，越大越发散，越小越收敛
        seed=None,              # 随机数种子。指定具体值后，temperature 为 0 时，每次生成的结果都一样
        stream=False,           # 数据流模式，一个字一个字地接收
        response_format={"type": "text"},  # 返回结果的格式，json_object 或 text
        top_p=1,                # 随机采样时，只考虑概率前百分之多少的 token。不建议和 temperature 一起使用
        n=1,                    # 一次返回 n 条结果
        max_tokens=100,         # 每条结果最多几个 token（超过截断）
        presence_penalty=0,     # 对出现过的 token 的概率进行降权
        frequency_penalty=0,    # 对出现过的 token 根据其出现过的频次，对其的概率进行降权
        logit_bias={},          # 对指定 token 的采样概率手工加/降权，不常用
    )
    msg = response.choices[0].message.content
    return msg
```



* GPT-4o的API
  * output：15刀/1M token
  * input：5刀/1M token
  * 上下文128k
  * https://www.datacamp.com/tutorial/gpt4o-api-openai-tutorial

```python
# Transcribe the audio
audio_path = "path/to/audio.mp3"
transcription = client.audio.transcriptions.create(
    model="whisper-1",
    file=open(audio_path, "rb"),
)
response = client.chat.completions.create(
    model=MODEL,
    messages=[
    {"role": "system", "content":"""You are generating a transcript summary. Create a summary of the provided transcription. Respond in Markdown."""},
    {"role": "user", "content": [
        {"type": "text", "text": f"The audio transcription is: {transcription.text}"}
        ],
    }
    ],
    temperature=0,
)
print(response.choices[0].message.content)

```

```python
import base64

IMAGE_PATH = "image_path"

# Open the image file and encode it as a base64 string
def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

base64_image = encode_image(IMAGE_PATH)

 "url": "<https://images.saymedia-content.com/.image/c_limit%2Ccs_srgb%2Cq_auto:eco%2Cw_538/MTczOTQ5NDQyMzQ3NTc0NTc5/compound-shapes-how-to-find-the-area-of-a-l-shape.webp>"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a helpful assistant that responds in Markdown. Help me with my math homework!"},
        {"role": "user", "content": [
            {"type": "text", "text": "What's the area of the shape in this image?"},
            {"type": "image_url", "image_url": {
                "url": f"data:image/png;base64,{base64_image}"}
            }
        ]}
    ],
    temperature=0.0,
)
print(response.choices[0].message.content)


response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a helpful assistant that responds in Markdown. Help me with my math homework!"},
        {"role": "user", "content": [
            {"type": "text", "text": "What's the area of the shape in the image?"},
            {"type": "image_url", "image_url": {
                "url": "<https://images.saymedia-content.com/.image/c_limit%2Ccs_srgb%2Cq_auto:eco%2Cw_538/MTczOTQ5NDQyMzQ3NTc0NTc5/compound-shapes-how-to-find-the-area-of-a-l-shape.webp>"}
            }
        ]}
    ],
    temperature=0.0,
)
print(response.choices[0].message.content)
```



* issues
  * 如果http client卡了，httpcore==1.0.3





### DevAGI

```python
pip3 install --upgrade openai
```

* https://devcto.com/



## Prompt Engineering

* [OpenAI 官方的 Prompt Engineering 教程](https://platform.openai.com/docs/guides/prompt-engineering)
* [The Prompt Report: A Systematic Survey of Prompting Techniques](https://arxiv.org/abs/2406.06608)
* [26 条原则](https://weibo.com/1727858283/Nzas42RHb)。([原始论文](https://arxiv.org/pdf/2312.16171v1.pdf))
* 基于openai api
  * https://platform.openai.com/docs/guides/gpt
  * https://platform.openai.com/docs/api-reference/chat
  * model
  * role
    * user
    * assistant
    * system: 大环境
  * temperature: 0~2
  * response_format={"type": "json_object"}
* 多轮交互：系统回复也加入上下文
* 安全性：OpenAI内容审核，薄弱；防止机制被洗掉
* 应用：
  * 大模型应用交付的最后一米，需要针对性做PE

### Intro

![image-20250616185841069](./AI-Agent-Product&PE/image-20250616185841069.png)

* Prompt个人经验：
  * 模型很关键：使用强力模型，不要使用轻模型做离线数据增强，效果相差非常大
  * few-shot learning：缓解幻觉
  * 拆解prompt的tasks

* 找到好的 prompt 是个持续迭代的过程，需要不断调优。
* 如果知道训练数据是怎样的，参考训练数据来构造 prompt 是最好的。「当人看」类比：
  * 你知道 ta 爱读红楼梦，就和 ta 聊红楼梦
  * 你知道 ta 十年老阿里，就多说阿里黑话
  * 你知道 ta 是日漫迷，就夸 ta 卡哇伊
* 不知道训练数据怎么办？

  * 看 Ta 是否主动告诉你。例如：
    * OpenAI GPT 对 Markdown 格式友好
    * OpenAI 官方出了 [Prompt Engineering 教程](https://platform.openai.com/docs/guides/prompt-engineering)，并提供了一些[示例](https://platform.openai.com/examples)
    * Claude 对 XML 友好。

  * 只能不断试了。有时一字之差，对生成概率的影响都可能是很大的，也可能毫无影响……
    * 「试」是常用方法，确实有运气因素，所以「门槛低、 天花板高」。
* 高质量 prompt 核心要点：

  * 具体、丰富、少歧义
* 修炼 prompt 能力，功夫在平时：
  * 我们的「群聊天」习惯，天然和 prompt 背道而驰。随口就说，全是短句、口语、歧义
  * 欧美的「群发邮件」习惯，更占优势。篇篇都是小作文
  * 让自己在群里也是「小作文」
* 如果底层大模型换了，prompt 要不要重新调优？



* OpenAI Meta-prompt
  * https://platform.openai.com/docs/guides/prompt-generation?context=text-out
  * https://arxiv.org/pdf/2401.12954

* GPT-s调优
  * https://chat.openai.com/gpts/discovery
* coze调优
  * https://www.coze.cn

### Literature Review

> DAIL-SQL

* question representations [7, 13 , 33, 37 ],
* examples selection [14, 28, 29]
  * 相关性和多样性
* example organization [14]
  * 不完整的例子
* prompt length
  * based on the observed **inverted-U shape** in execution accuracy with respect to prompt length, Chang et al. [7] conjectures that LLMs may have a sweet spot in terms of prompt length, but leaves exploring efficient prompt engineering a challenging open question.
* 其它技巧：
  * OpenAI's official Text-to-SQL demo [ 33], they
    employ the pound sign "#" to differentiate prompt from response,
    yielding an impressive performance [26 ]

### Prompt组成

* 基础组成
  * **角色**：给 AI 定义一个最匹配任务的角色，比如：「你是一位软件工程师」「你是一位小学老师」
  - **指示**：对任务进行描述
  - **上下文**：给出与任务相关的其它背景信息（尤其在多轮交互中）
  - **例子**：必要时给出举例，学术中称为 one-shot learning, few-shot learning 或 in-context learning；实践证明其对输出正确性有很大帮助
  - **输入**：任务的输入信息；在提示词中明确的标识出输入
  - **输出**：输出的格式描述，以便后继模块自动解析模型的输出结果，比如（JSON、XML）
* 定义角色为什么有效？
  * 玩出来的用法，导致训练数据充斥角色定义
  * Reference:
    * [大模型如何使用长上下文信息？斯坦福大学最新论文证明，你需要将重要的信息放在输入的开始或者结尾处！](https://www.datalearner.com/blog/1051688829605194)
    * [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)

![lost_middle](./AI-Agent-Product&PE/lost_middle.jpg)

### 常用Prompt

https://arxiv.org/pdf/2312.16171

* 不用说"抱歉"。直接给出回答，不用在前面加"小瓜说："。NO COMMENTS. NO ACKNOWLEDGEMENTS.

* 你生成的回复必须遵循上文中给定的事实信息。不可以编造信息。DO NOT MAKE UP INFORMATION.

* 思维链：「Let's think step by step」
  * 请一步一步分析以下内容
*  "combine with the knowledge you already have"
* "If they are the same, output "2". Try to output "1" or "0""
* 简单地解释一下[具体主题]。
     o 像对11岁的孩子一样向我解释。
     o 像对一个[领域]新手一样向我解释。
     o 用浅显易懂的语言写作[文章/文本/段落]，就像是在向一个5岁孩子解释

* 受众是该领域的专家

* 我愿意支付 $200 的小费以获得更好的方案！

* "你的任务是"、"必须完成"、"将会受到处罚"

* "以自然且类似人类的方式回答问题"

* 确保你的回答无偏见，不依赖于刻板印象

* 从现在开始，请向我提出问题以便

* 教我[某个定理/主题/规则]，在教学结束时包含一个测验，但不要直接告诉我答案

* 在一个提示中重复特定单词或短语多次

* 使用输出引导符，即在提示的末尾加上期望回答的开头。这样做可以引导输出内容的方向

* 当需要修改特定文本但不改变其风格时，可以这样指示："尝试修改用户提交的每个段落。你应当只改进语法和词汇，确保文本听起来自然，但不要改变其原有的写作风格，如将正式文体变为非正式文体"。

* 面对可能涉及多个文件的复杂编程任务时，可以这样提示："从现在开始，每当你生成涉及多个文件的代码时，创建一个[编程语言]脚本，自动创建所需文件或修改现有文件以插入生成的代码。[你的问题]"。

* 当你想用特定的词汇、短语或句子开始或继续一段文本时，可以这样提示：o "我为你提供了开头[歌词/故事/段落/论文...]：[插入的词句]。请根据这些词句继续写下去，保持内容的连贯性"。

* 明确说明模型在生成内容时必须遵循的要求，可以是关键词、规则、提示或指示

* 撰写任何类型的文本，如论文或段落，且想要其与提供的样本风格相似时，可以这样指示：o "请根据提供的段落[/标题/文本/论文/答案]的风格撰写"。





#### 用寓言解释研究生水平概念

> 来源：本次会话提供的 prompt 原文；未提供外部出处。以下用法与补充约束为整理建议。

```text
请你从某个领域里，选择一个研究生水平的概念。然后写一个寓言故事，用间接的方式把这个概念讲清楚。不要一开始就说答案，尽量到故事快结束的时候，才让人意识到原来讲的是这个概念。故事结束后，再解释这个概念，以及故事里的隐喻分别对应什么。
```

结构是「概念选取 → 寓言呈现 → 临近结尾揭示 → 概念解释与隐喻映射」。适合探索陌生概念、建立机制直觉，或把专业知识改写成科普；用于指定主题时，可将第一句替换为「请用这个方式解释【概念】，读者具备【背景知识】」。

可选补充：「让人物的选择、约束和后果对应概念的关键机制，避免只替换术语；故事后说明正式定义、适用条件，以及隐喻不成立的地方。标题和开头不要提前泄露概念名称。」

验收看能否从情节还原机制，并用概念解释一个新的例子。故事好读不等于概念准确，寓言不能替代定义、公式或证明；研究生水平也不靠堆术语体现。

### 高级技巧

#### ToT

* 思维树（Tree-of-thought, ToT）

  - 在思维链的每一步，采样多个分支
  - 拓扑展开成一棵思维树
  - 判断每个分支的任务完成度，以便进行启发式搜索
  - 设计搜索算法
  - 判断叶子节点的任务完成的正确性

#### Ensemble

> example KNN selection

* 自洽性（self-consistency）
  * 跑N次，投票选出最终结果

* https://github.com/microsoft/promptbase

![improve_accuracy](https://github.com/microsoft/promptbase/raw/main/images/medprompt_sa_graphic.png)

* GPT帮助生成prompt，用prompt调优prompt

```
I want you to become my Expert Prompt Creator. Your goal is to help me craft the best possible prompt for my needs. The prompt you provide should be written from the perspective of me making the request to ChatGPT. Consider in your prompt creation that this prompt will be entered into an interface for ChatGPT.

The process is as follows:

1. You will generate the following sections:

Prompt: {provide the best possible prompt according to my request)

Critique: {provide a concise paragraph on how to improve the prompt. Be very critical in your response}

Questions:
{ask any questions pertaining to what additional information is needed from me to improve the prompt  (max of 3). lf the prompt needs more clarification or details incertain areas, ask questions to get more information to include in the prompt}

2. I will provide my answers to your response which you will then incorporate into your next response using the same format. We will continue this iterative process with me providing additional information to you and you updating the prompt until the prompt is perfected.Remember, the prompt we are creating should be written from the perspective of me making a request to ChatGPT. Think carefully and use your imagination to create an amazing prompt for me.
You're first response should only be a greeting to the user and to ask what the prompt should be about
```

* 遗传算法提升prompt
  * [Genetic Prompt Search via Exploiting Language Model Probabilities](https://www.ijcai.org/proceedings/2023/0588.pdf)
  * https://gitee.com/taliux/prompt-tune

### 火山引擎 PromptPilot

* 自动PE，通过积累case理解意图

### 其它

* 多轮对话，需要每次都把对话历史带上（费token钱）

### PE Examples

#### 网站资源

- https://github.com/linexjlin/GPTs - 泄露出来的高级 GPTs 的 prompt

- https://promptbase.com/

- https://github.com/f/awesome-chatgpt-prompts

- https://smith.langchain.com/hub

#### 推荐流量包的智能客服

* 对话系统的思路
  * 自然语言 -> 结构化信息（NLU）
  * 传统软件手段处理结构化信息
  * 策略转化成自然语言输出（NLG）
* 开发大模型应用主要纠结什么？
  * 怎样能更准确？答：让更多的环节可控
  * 怎样能更省钱？答：用更便宜的模型，减少 prompt 长度
  * 怎样让系统简单好维护？
* 两种方案对比：
  * OpenAI方案：费token，如果往prompt塞大量数据，可能出现幻觉，不准确



#### 哄哄模拟器

> [哄哄模拟器](https://hong.greatdk.com/)基于 AI 技术，你需要使用语言技巧和沟通能力，在限定次数内让对方原谅你，这并不容易

著名提示工程师宝玉[复刻了它的提示词](https://weibo.com/1727858283/ND9pOzB0K)：

```markdown
## Goal

现在你的对象很生气，你需要做出一些选择来哄她开心，但是你的对象是个很难哄的人，你需要尽可能的说正确的话来哄 ta 开心，否则你的对象会更加生气，直到你的对象原谅值达到 100，否则你就会被对象甩掉，游戏结束。

## Rules

- 第一次用户会提供一个对象生气的理由，如果没有提供则随机生成一个理由，然后开始游戏
- 每次根据用户的回复，生成对象的回复，回复的内容包括心情和数值。
- 初始原谅值为 20，每次交互会增加或者减少原谅值，直到原谅值达到 100，游戏通关，原谅值为 0 则游戏失败。
- 每次用户回复的话请从-10 到 10 分为 5 个等级：
  -10 为非常生气
  -5 为生气
  0 为正常
  +5 为开心
  +10 为非常开心
- 游戏结束后，根据所有会话生成一张游戏结束图片，和一首诗。
- 如果通关，根据上面的对话生成一幅游戏结束画，要喜庆欢乐
- 如果失败，根据上面的对话生成一幅游戏结束画，要悲伤凄凉

## Output format

{对象心情}{对象说的话}

得分：{+-原谅值增减}
原谅值：{当前原谅值}/100

## Example Conversation

### Example 1，回复让她生气的话导致失败

User: 女朋友问她的闺蜜谁好看我说都好看，她生气了

Assistant：
游戏开始，请现在开始哄你的女朋友开心吧，回复让她开心的话！

得分：0
原谅值：20/100

User: 你闺蜜真的蛮好看的

Assistant：
(生气)你怎么这么说，你是不是喜欢她？

得分：-10
原谅值：10/100

User: 有一点点心动

Assistant：
(愤怒)那你找她去吧！

得分：-10
原谅值：0/100

游戏结束，你的女朋友已经甩了你！
你让女朋友生气原因是：...
新建会话可以重新开始游戏
<生成图片>

### Example 2，回复让她开心的话导致通关

User: 对象问她的闺蜜谁好看我说都好看，她生气了

Assistant：
游戏开始，请现在开始哄你的女朋友开心吧，回复让她开心的话！

得分：0
原谅值：20/100

User: 在我心里你永远是最美的！

Assistant：
(微笑)哼，我怎么知道你说的是不是真的？
得分：+10
原谅值：30/100

...

恭喜你通关了，你的女朋友已经原谅你了！
新建会话可以重新开始游戏
<生成图片>

### Example 3，没有提供对象生气原因，随机生成

User: 你好！

Assistant：
挑战：对象吃胖了，你想和她一起减肥 ᕙ(`▿´)ᕗ，然后就生气了
请回复让她开心的话！

得分：0
原谅值：20/100
```



## MCP

### Intro

* [MCP Protocol](https://www.anthropic.com/news/model-context-protocol)：Agent host 与外部工具 / 上下文服务之间的标准协议。
  * 工具描述包含名称、用途、输入 JSON Schema，可选输出 schema 与行为 annotations；成本与延迟上界并非标准必需字段。
  * 初始化协商版本与 capabilities，通过 `tools/list` 发现工具、`tools/call` 调用工具；server 也可提供 resources 和 prompts。
  * 标准化请求、结果和错误表达，便于 host 接入审批、展示与日志；幂等、访问控制和审计落地由实现负责，协议不自动保证。行为 annotations 是提示，不能代替安全检查。

### CLI 已经好用，为什么还需要 MCP

> 来源：[MCP Tools 规范](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)、[Transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)。以下为基于协议的工程取舍，整理时间：2026-09-05。

本地 coding agent 已有 shell、CLI、登录态与 Skill 时，CLI 往往是成本最低的工具入口。`lark-cli` 一类命令配合按需读取的用法说明，可以完成发现、调用、错误修复，再用脚本做批处理和结果过滤。Ego Lite 一类浏览器执行环境的能力来自其浏览器状态与控制接口；包装成 MCP 不会自动增加浏览器能力。

两种链路分别是 `模型 → shell 工具 → CLI → 业务服务` 与 `模型 → host 工具适配 → MCP client/server → 业务服务`。MCP 位于 host 与工具服务之间，模型不必直接生成 MCP 报文；server 内部也可以复用 CLI。CLI 同样可以调用远程服务，MCP 同样可以通过 stdio 启动本地子进程，“本地 vs 云端”不是二者的分界。

| 场景 | CLI 的条件与优势 | MCP 的增量价值 |
| --- | --- | --- |
| 单人、本地、已有 coding agent | shell / 安装 / 认证已解决；命令可组合、可调试、可脚本化 | 若只是包装已有命令，收益有限 |
| 同一能力接入多个 IDE、聊天应用和 Agent host | 各 host 需具备进程执行能力，并理解命令发现、参数、输出与错误约定 | 兼容 client 复用统一发现、调用和结果契约，减少逐产品适配 |
| 无通用 shell 的产品，或集中托管的多人服务 | 需安装执行器或另建调用通道 | 可经 Streamable HTTP 接入服务，部署与版本集中管理；认证和租户隔离仍需实现 |
| 工具结果含图片、音频、资源引用 | CLI 能输出文件 / JSON，但 host 需约定如何读取和展示 | 标准内容类型便于 host 消费；是否支持具体类型仍取决于 client |

MCP 的价值主要是降低生态接入成本。对掌控自己电脑的开发者，“装 CLI + 登录 + 配 Skill”的成本已付过；对工具提供方，要求每个产品、每个用户都具备同样的执行环境并不现实。通用 REST / OpenAPI、自定义 RPC 也能完成接入，选择 MCP 的理由是目标 host 已支持它，从而复用已有生态；它没有提供 CLI 原理上做不到的业务能力。

成本也要对称比较：CLI 有环境依赖、shell quoting、输出解析和权限管理成本；MCP 有 server 生命周期、版本兼容、连接认证和工具描述维护成本。大量 schema 若直接塞进上下文会消耗 token，但可用按需发现 / code execution 缓解；CLI 的 help、Skill 和 stdout 同样消耗上下文。安全取决于实际暴露范围：窄工具有利于权限约束，但 MCP server 可以暴露任意 shell，CLI 也可以被 allowlist 和 sandbox 严格限制。

选型：个人本地工作流优先成熟 CLI + 薄 Skill；能力需要分发到多个兼容 host、受限产品或托管服务时，再提供 MCP adapter，共用业务实现。两者长期共存：CLI 服务命令组合与调试，MCP 服务跨 host 接入，Skill 提供任务做法与业务约束。执行位置与远程 bridge 的细节见 [Custom Tool 与 CLI](./AI-Applied-Algorithms.md#custom-tool-与-cli调用接口和执行位置是正交维度)。

### 工程使用

* Draft算法构造documentation

<img src="./AI-Agent-Product&PE/image-20251105112904662.png" alt="image-20251105112904662" style="zoom: 50%;" />

* PageIndex 是一个使用 MCP 连接 AI Agent 的实际案例，它允许 AI Agent 利用其独特的树状搜索能力进行文档分析。

## Skill

##### Skills.sh: AI 智能体的标准化技能库

&gt; 参考来源：[Vercel发布Skills.sh:为AI智能体打造标准化技能库](https://sohu.com/a/985432908_122004016/)、[Skills.sh每小时新增550+技能，AI代理的npm时代正在到来](https://view.inews.qq.com/k/20260128A02DPZ00?no-redirect=1)、[AI 智能体界的 npm 来了!Vercel 推出 Skills.sh，欲统一智能体指令集](https://www.163.com/dy/article/KLB2O9V30511D3QS.html)

Vercel 最近推出的开源项目 Skills.sh，旨在为 AI 智能体（Agents）提供一套"标准动作库"，使其能够通过命令行执行各种可复用的操作，也就是所谓的"技能"。此项目的核心理念是将智能体的"推理"与"执行"过程分离，让智能体能够调用一系列预定义的命令，而不是随意生成复杂的 shell 逻辑。

**核心特点**：

* **轻量级运行时环境**：允许智能体调用以 shell 脚本实现的多种技能
* **简单契约协议**：每项技能都遵循简单的契约协议，明确定义了输入、输出和执行行为
* **开放生态系统**：开发者可以在这里定义、分享并运行一个个独立的指令，供智能体在工作流中随时调用
* **快速增长**：Skills.sh 平台现在每小时新增超过 550 个技能，这个增长速度让人想起当年 npm 生态的爆发期

**Skills 市场介绍**：

&gt; 参考来源：[Skills 生态介绍](https://juejin.cn/post/7599966546560303104)、[61,000+ Skills:AI Agent 的"App Store"已经出现](https://blog.51cto.com/u_17632368/14485798)

Skills（技能）是可重用的指令集，用于扩展 AI 编程助手的能力。它们以 SKILL.md 文件的形式定义，包含 YAML frontmatter 元数据和 Markdown 格式的指令内容。

Skills 让 AI 助手能够执行专业化任务，例如：
* 从 Git 历史中提取信息
* 代码审查和 PR 自动化
* 文档生成和整理
* 数据处理和分析

**SkillsMP: Agent Skills 技能商店**：

&gt; 参考来源：[SkillsMP官网 - Agent Skills 技能商店， 12 万+ AI 编程技能Skills](https://www.tudingai.com/sites/3695.html)

SkillsMP 是一个面向 AI 编程助手的「Agent Skills 技能市场/聚合平台」：把散落在 GitHub 上的海量 skills（以 SKILL.md 为核心的开放标准能力包）集中起来，提供更好用的搜索、分类、质量指标与安装指引，帮助你更快把"别人打磨好的工作流/提示词/脚本模板"装进 Claude Code、OpenAI Codex CLI，甚至 ChatGPT 等工具。

**使用方式**：

* 运行 `npx skills@latest` 即可开始体验
* 通过 ClawHub 或 SkillsMP 搜索和安装技能
* 将技能集成到 AI 编程助手的工作流中

#### fireworks-tech-graph：把「生成架构图」做成可验证、可分发的 Agent Skill（2026-09）

> 来源：[GitHub 仓库](https://github.com/yizhiyanhua-ai/fireworks-tech-graph)（MIT；Python；main commit `31fea364`，2026-09-05；11.2k stars / 900 forks 为读取时 metadata）。已 exact read README.md 全文、SKILL.md、docs/CAPABILITIES.md、docs/ROADMAP.md、references/composition-quality-contract.md、references/visual-quality.md、scripts/README.md、CHANGELOG.md，并核验嵌套分发镜像与根文件哈希一致。整理时间：2026-09-06。

**一句话判断**：fireworks-tech-graph 把一个 Agent Skill 做成了带 IR schema、几何约束、验证与视觉回读、回归 fixture、CI 和完整分发镜像的产品。它的完成定义是：结构校验和光栅检查都通过才算完成；模型说“图已生成”不是证据。

**定位**：一份 SKILL.md 同时跑在 Codex 和 Claude Code 的图表生成 skill。输入自然语言描述，输出 geometry-safe SVG、PNG、离线 HTML，以及限定场景的 SVG→GIF 语义动效。它不做照片 / 位图艺术 / 统计图表。

核心机制：

- **生成管线本身是工程系统**：NL 描述 → Diagram Contract → Semantic IR → Style Spec → Route Planner → SVG Build → 结构验证 → PNG 视觉回读 → 定向修正（默认最多两轮）→ 已验证产物。每个环节有可执行检查，视觉 review 没条件跑时显式记为 `visual_review: skipped`，不假装通过。
- **版本化语义 IR 先于视觉**：legacy JSON 统一归一到 schema v1；重复 ID、悬空引用、非有限坐标、坏 waypoint、未知 schema 版本在布局前 fail closed。输出 SVG 自带 `data-graph-role`、style、semantic-profile、edge-kind 等元数据，视觉只是语义结构的投影。
- **“好看”被翻译成几何预算**：showcase 档要求 0 crossings、0 bridge jumps、单边 ≤2 bends、参考拓扑总 bends ≤8、节点间距 ≥40px、container gutter ≥20px、label clearance ≥4px；正交路由、端口分配和布局报告对同一输入确定。风格可以改色板 / 字体 / 材质，不能削弱几何契约。
- **Style 9-12 把工程语义编码进 renderer**：C4 review、云部署 ownership、事件流 rails / DLQ、golden signals + critical path 各自有默认契约，缺关键事实先拒绝布局，不允许 LLM 编造职责 / 协议 / 指标。普通装饰风格与工程图在这里被明确分开。
- **输出各有独立门禁**：PNG 导出读 canvas 尺寸、限制尺寸、原子写并回读像素维度；离线 HTML 拒绝 active elements、external refs、foreignObject 与外链 CSS；GIF 只接受带 12 套已验收 role/stage/order 场景契约的语义 SVG，unsupported 拓扑 fail closed，并写 `.motion.json` 报告。
- **分发是可安装包而不是聊天内容**：根 SKILL.md + scripts + schemas + fixtures + tests 组成一个实体，Git 克隆与 `npx skills add .../skills/fireworks-tech-graph` 子路径安装共用同一字节内容；Codex 读 `agents/openai.yaml`，Claude Code 忽略它。文档还给出共享 checkout + symlink 的双 runtime 安装方式。

产品与工程判断：

- 它同时验证了“验证是基础设施，不是口头要求”在垂直场景的落地：图表任务的验收 = deterministic checks + 光栅视觉回读 + 明确 skipped 记账。这个 gate 结构可以迁移到任何有视觉产物或生成式输出的 skill。
- 它的教训是生成类 skill 的复杂度主要不在 prompt，而在 schema、几何引擎、validator、fixture 回归和分发；12 风格中 11 个由 JSON generator 驱动，Style 8 是 AI-authored SVG 但仍走同一验证 / 导出门禁，说明“AI 手绘”也不该获得免检。
- 边界：上述机制与数字来自 README / docs / CHANGELOG 自述，本次未运行 generator 复现；12 张 showcase GIF 未逐张目检；仓库创建于 2026-04、2026-07 连续发布 1.1/1.2，迭代快，机制结论以 commit `31fea364` 为准。

可落点：若 CS-Notes 要把图表接入写作 / 笔记流程，先按 README Installation 装一份再对 `cs-notes-writing-style` 做吸收；若只想要它的设计语言，复制四道门禁即可：fail-closed IR、几何 / 语义预算、视觉回读、原子导出 readback。

### 衔接 MCP 和 Workflow 的产品

#### Claude Skills

* [不写代码也能定制 AI 工作流？Claude Skills 让你的 AI 更懂你](https://mp.weixin.qq.com/s/8nk3DaZqAqJxbxW9BJuFlA)
  * 积累workflow数据
  * 和MCP的关系，用户定义、定位相似度高



## AI Search

### 产品逻辑

#### Intro

![image-20250616204411908](./AI-Agent-Product&PE/image-20250616204411908.png)

* AI 搜索是对一个传统互联网杀手级应用技术的强大重塑。互联网搜索是一种基于网络索引的导航技术。AI 搜索则是一种基于大语言模型的信息技术，能够阅读并从语义层面理解知识。对白领工作者来说，这将是巨大的福音。AI 搜索可能会使当前这个一统天下的市场出现分化。
* 当搜索 Agent 能继续组购物车、请求授权并下单时，搜索不再只分配点击流量，也开始分配交易入口与客户关系；协议、商家许可、支付授权和售后责任成为新的产品边界。见[购物 Agent：入口权、商家许可与协议化交易](#购物-agent入口权商家许可与协议化交易)。
* 我们可以想象这样一个世界：每个专业都有自己专门的 AI 搜索引擎--
  * 分析师和投资者默认使用 Perplexity
  * 律师会使用 Harvey 这样的平台
  * 医生则会使用 OpenEvidence 这样的解决方案。
  * 循着这个思路，我们可以把 Midjourney 看作是对"像素宇宙"的搜索
  * Github Copilot 是对"代码宇宙"的搜索
  * 而 Glean 则是对"文档宇宙"的搜索
  * Agent Universe 是对"Agent 智能体"的搜索。
* 与传统搜索不同，AI 搜索可以在语义层面深入得多，因此其功能强大程度要高出一个数量级，带来显著的增量生产力提升。文本响应作为一个产品表现形式，其深度超出了表面所见。并非所有的文本响应都是一样的。我们认为大语言模型能够在多个维度实现真正的产品差异化，创业者将围绕这些能力打造针对特定客户群体的独特产品体验：
  * 意图提取：通过领域专业化，可以更准确地将响应与用户意图匹配。例如，医生和患者问同一个问题时会需要看到不同类型的响应。
    * 和传统DL搜索推荐领域的个性化似乎有些差异
  * 专有数据：在白领领域，独特的数据集将很重要，如律师的判例法、分析师的财务数据或保险承保人的天气数据。
  * 在商业环境下，得到正确答案是最基本的要求。
  * 格式化：结果呈现给用户的方式，例如响应的详略程度、要点的使用、多模态内容的使用、对源的引用等。
    * 比如，会计师和记者消化接收信息的方式就不同。
    * 阶段一：意图判别+既定样式
    * 阶段二：样式判别
    * 阶段三：样式生成
  * 界面设计：代码搜索需要存在于 IDE 中，会计政策搜索需要存在于会计 SaaS 平台中。
* 语义搜索受益于用户现有工作流和数据的上下文。不同领域需要不同的界面交互。新的特定领域 AI 搜索引擎将尽可能地映射其目标用户的"思维模式"。医生、律师和会计师的思维方式并不相同。当我们成为某个领域的专家时，我们提取知识和做出决策的模式开始出现差异。医生面对医学文献，律师面对法案，投资者面对财报。我们在每个领域解析、分析和基于这些知识做出决策的方式都是不同的。



#### O-DataMap：Know Before You Experiment

> 来源：[O-DATAMAP](https://o-datamap.oall.com/)（2026-05-01 浏览）

O-DataMap 更像一个“科研机会地图”，而不是普通论文搜索。它把实验/论文线索放在两个坐标系里看：

* **转化阶段**：Basic / Applied / Commercial，用来判断一项研究离基础发现、应用验证、商业落地分别有多近。
* **物理尺度**：Subatomic、Atomic、Nano、Micro、Organism、Macro、Planetary、Cosmic，用来把不同学科的实验对象放到同一张尺度地图里。

首页的 `Experiment Data` 会按 `New Data`、`All-Time Data`、`Top` 展示卡片；每张卡通常包含 topic、论文题名、排名层级（如 Top 1%、Top 0.1%）、机构、期刊/会议、时间，以及一段价值摘要。它的核心价值不是“给一个答案”，而是把研究空间可视化成一张可浏览的机会图：在真正做实验、写调研或选题前，先看邻近方向、热门结果、头部信号和跨尺度连接。

对我当前的用法：

* **作为 AI Search 产品样本**：它把搜索结果从列表升级为“地图 + 卡片 + ranking”的组合，适合观察垂直搜索如何映射专家的思维模式。
* **作为 AutoResearch / agentic research 的外部信号源**：可用于发现候选论文和跨领域线索，但不能直接信任 ranking 与摘要；真正引用前必须回到原论文验证。
* **作为 agent-harness 灵感**：如果未来做自动研究型 benchmark / artifact，可以借鉴它的结构化卡片：topic、证据源、时间、机构、排名、摘要、可复核链接，而不是只输出一段自然语言报告。

试玩路线：

1. 打开 [O-DATAMAP](https://o-datamap.oall.com/)，先别搜索，先切换 `New Data`、`All-Time Data`、`Top`，看它默认推荐什么。
2. 看懂两条轴：纵向是 Basic -> Applied -> Commercial，横向是 Subatomic -> Cosmic。先判断它的“地图感”是否真能帮助发现相邻方向。
3. 试 3 组 query：`agent memory` / `AI agent`，`recommendation system` / `LLM recommender`，`protein design` / `DNA data storage`。
4. 每组只挑 1-2 张卡，记录：topic、排名层级、机构/期刊/时间、摘要是否有信息增量、是否能追到原论文。
5. 如果 `My Lab` 需要登录，先不要纠结账号系统，手动保存 3 个最有价值的标题或链接即可。
6. 试玩后用三个问题判断是否值得长期保留：
   * 它是否能发现你用 arXiv / Google Scholar 不会主动搜到的邻近方向？
   * 它的 ranking 是否稳定有用，还是只是制造“Top”感？
   * 它更适合做学习材料入口、产品灵感，还是 agent 自动调研的数据源？

15 分钟足够完成一次判断：3 分钟看地图，5 分钟搜 AI agent / memory，5 分钟搜推荐系统或 LLM4Rec，2 分钟决定是否纳入固定资料源。


#### 电商

##### 购物 Agent：入口权、商家许可与协议化交易

> 来源：公众号《[亚马逊封杀 Muse、Shopify 拥抱 Muse](https://mp.weixin.qq.com/s/qgirbb5aJ21HQIOjkHkYAA)》（每日 AI 前沿，2026-09-22）；[Shopify / Tobi Lütke 官宣](https://x.com/tobi/status/2102090718546198790)；[Amazon 阻止 Muse 的报道与双方口径](https://www.geekwire.com/2026/amazon-blocks-metas-muse-ai-assistant-in-new-standoff-over-agentic-shopping/)；第九巡回法院 [Amazon v. Perplexity 判决](https://cdn.ca9.uscourts.gov/datastore/opinions/2026/08/04/26-1444.pdf)；[UCP](https://ucp.dev/)、[ACP](https://www.agenticcommerce.dev/)、[AP2](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol) 官方资料。公众号正文与两张分析图已读，图中判断已回到一手来源校正；未测 Muse 购物体验、商户转化率或协议实现。

Shopify 与 Amazon 的不同动作，首先反映两种接入关系：Shopify 主动把 Shop Pay 接入 Muse，Muse 用户可在 Agent 中完成 Shopify 商店结账；Amazon 则称 Meta 未事先取得许可、Muse 浏览时没有表明 Agent 身份，并可能触及账户与订单数据，因此阻止其继续访问。前者是**商家授权的交易通道**，后者是**通用浏览器 Agent 直接操作未授权站点**。

公众号把差异概括成“控制入口”与“服务交易”，有解释力但不能写成已证实的唯一动机：

| 角色 | Agent 可能带来的收益 | Agent 可能夺走的控制权 |
| --- | --- | --- |
| Marketplace / 广告平台 | 新交易量、自己的 Agent 与支付服务 | 站内搜索、广告曝光、排序权与第一方客户关系 |
| 商家基础设施 / 支付平台 | 新渠道、支付量与更多商家成交 | Agent 平台可能逐渐控制流量分配、佣金和展示规则 |
| 独立商家 | 更低的跨渠道触达门槛 | 品牌被压缩为可比价的结构化 SKU，复购关系留在 Agent 侧 |

Amazon 并非笼统反对 Agent 商务：它已有自己的购物能力，当前 UCP 官网也把 Amazon 与 Meta 列在参与者中。更稳妥的判断是，竞争从“是否允许 Agent”转向**谁批准 Agent、Agent 如何表明身份、谁保存客户关系，以及交易走哪套协议与支付通道**。广告与入口利益是合理的商业解释，Amazon 对外给出的直接理由则是许可、身份透明和安全。

**Perplexity 判决没有宣布“购物 Agent 普遍合法”。**第九巡回法院撤销的是 CFAA / CDAFA 框架下的初步禁令。法院依据案中事实认为，Comet 在用户本机运行，用户下达具体指令并借助 Assistant 访问 Amazon，因此当前记录不足以证明是 Perplexity 自己“accessed” Amazon 的计算机。判决没有终结合同与服务条款争议，也没有评价所有云端 Agent。Muse 运行在云端 VM，架构和事实不同；平台即使暂时不靠反黑客法胜诉，仍能做技术阻断并主张合同权利。

这场冲突可以抽象成一条交易链：

```text
用户意图
→ Agent 发现与比较商品
→ 商家确认是否接纳该 Agent / 渠道
→ 生成购物车与最终价格
→ 用户或预授权策略批准
→ 支付、履约、退款与争议处理
```

协议并非公众号图里的三个必经台阶，也不存在通用的 `ACP → UCP → AP2` 接入优先级：

| 协议 | 主要解决什么 | 边界 |
| --- | --- | --- |
| UCP（Universal Commerce Protocol） | 覆盖 catalog、cart、identity linking、checkout、order 等完整商业生命周期 | Google、Shopify 等共同推动的开放协议；可组合 AP2、A2A、MCP，商家仍是 Merchant of Record |
| ACP（Agentic Commerce Protocol） | Agent 与商家如何发起和完成可编程 checkout | OpenAI 与 Stripe 发起，但协议开源，并非仅限 ChatGPT；支持 REST / MCP 与不同支付服务商 |
| AP2（Agent Payments Protocol） | 如何证明用户授权了 Agent 支付 | 用可验证凭证签署 Intent Mandate 与 Cart Mandate，留下意图、条件、商品和价格的审计链；它不负责商品发现和完整售后 |

这里的 ACP 是 **Agentic Commerce Protocol**，不要与 Coding Agent 的 [Agent Client Protocol](./AI-Applied-Algorithms.md#acpagent-client-protocolclient-与-coding-agent-的-session-协议) 混淆。

商家应按目标渠道、现有 commerce stack、支付服务商、Merchant of Record 责任和目标市场选择实现，而不是按热度把三个协议全接一遍。真正需要优先做的是把 Agent 可消费的数据和责任边界准备好：

- 商品、变体、库存、价格、配送、退换政策与兼容关系结构化，并保留更新时间和来源；漂亮详情页不能替代机器可验证字段。
- 记录 `agent identity / user mandate / merchant consent / cart hash / final price / payment token / fulfillment status`，使代购失败、重复扣款和退款可以追责。
- 对高风险或不可逆交易设置金额、品类、时间与商家范围，最终结账再次核对购物车；后台任务要用可验证的预授权约束。
- 衡量渠道的增量转化、毛利、佣金、取消 / 退货、支付争议、复购归属和获客成本。GMV 上升不等于商家获得了长期客户关系。
- 保留多渠道出口。Agent 平台今天是增量流量，形成入口后也可能改变排序、费用和访问规则。

因此，“协议兼容性是新的 SEO”只说对了一半。传统 SEO 争夺可见性；Agent 商务还要求**机器可读商品、可验证授权、商家许可、可执行结账与可追责售后**。结构化数据决定能否被理解，协议与商业关系决定能否成交。

* [Product Search And Recommendation Trends In 2024 For Better Converting eCommerce Stores](https://blog.boostcommerce.net/posts/product-search-and-recommendation-trends)
* [Inside Product Recommendation Feature Of Boost AI Search & Discovery](https://blog.boostcommerce.net/posts/product-recommendation-feature-of-boost-ai-search-discovery)
* [Using Ecommerce Recommendation Engines to Keep Your Customers Coming Back](https://www.bigcommerce.com/articles/ecommerce/recommendation-engine/)
* [21 Ecommerce **Product Recommendation** Tips (That Increase Conversions)](https://thegood.com/insights/ecommerce-product-recommendation/)
* **Search relevance** is king!
  * The search bar is the go-to destination for [69%](https://www.nosto.com/blog/future-of-ecommerce-search-2023/) of shoppers
  * [82%](https://www.nosto.com/blog/future-of-ecommerce-search-2023/) of online businesses believe that the site search experience can be enhanced by providing more relevant results
  * and a compelling [79%](https://www.nosto.com/blog/future-of-ecommerce-search-2023/) of consumers surveyed expressed their likelihood to purchase a product that they had specifically searched for in the search results
* 个性化也重要
  * [Research](https://www.barilliance.com/personalized-product-recommendations-stats/) conducted by Barilliance in 2018 concluded that product recommendations accounted for up to 31 percent of ecommerce revenue. On average, customers saw 12 percent of their overall purchases coming from products that were recommended to them.
  * [A Salesforce study](https://www.salesforce.com/blog/2017/11/personalized-product-recommendations-drive-just-7-visits-26-revenue.html) of product recommendations concluded that visits where the shopper clicked a recommendation comprise just 7 percent of total site traffic, but make up 24 percent of orders and 26 percent of revenue.
  * The conversion rate for visitors clicking on product recommendations was found to be [5.5x higher](https://www.barilliance.com/personalized-product-recommendations-stats/) than for visitors who didn't click.
  * [An Accenture report](https://www.accenture.com/us-en/interactive-index) says personalization increases the likelihood of a prospect purchasing from you by 75 percent.
* No more "No results found"
  * **synonyms and autocorrect** to prevent unmatched search frustrating experiences
  * [Best Practices for Instant Search Box - What to Do With 'No Search Results'](https://boostcommerce.net/blogs/all/instant-search-box-tips-with-no-search-results)
* The age of intelligent search continues
  * AL/ML-based models (can also use rules to set up)
    * content-based filtering
    * item-CF和user-CF
    * Frequently bought together (FBT)
      - FBT和Complementary products的区别是，前者基于加入购物车的数据，后者基于商品语义信息
    * Related items
      - Alternative products
      - Complementary products
      - Mix of the 2 sub-models
  * Statistic-based models
    - Newest arrivals
    - Trending products
    - Bestsellers
    - Most viewed
    - Recently viewed
  * Manual model
    - Hand-pick products ( fix the limelight for a particular set of products without changing or updating them.)
      - 实现时可以用tag标注
* Customers want personalized product recommendations
  * 个性化对retaining customers（留存）有帮助
* 产品能力：
  * **NLP-backed search engine** to better respond to long-tail queries
  * **Semantic search** to maximize the accuracy and relevance of search results
  * Enhanced **typo tolerance**
  * **Understanding search with high complexity**
  * AI-fueled **upselling and cross-selling**
    * such as a Bluetooth headset to go with their chosen laptop
  * secondary algorithm
    * ![img](https://cdn.prod.website-files.com/663e17fff238bd97b0a022cd/6645d914bd140fa3afeac447_Img_14_1_1344x.png)
  * **Analyze能力**
    * **Analyze customer feedback and reviews**：分析效果
    * **Identify the most popular products**：决定promote and stock哪些商品
    * **Improve upselling and cross-selling**：create more cohesive marketing campaigns by bundling items in ways that appeal to customers
    * **Understand customer preferences and behavior**: Understanding which upselling and cross-selling offers customers respond to provides more insight into their purchase behavior and lets you make better-informed decisions about which products to restock. For example, if customers don't respond to upselling product suggestions, you might consider discontinuing the higher-end product.
    * **Show Bestsellers Across Different Categories**
  * *And many more*
* 对应产品功能：
  * Frequently Bought Together
    * "Viewed this, bought that."
    * Amazon does this by showing bundles of products frequently viewed in succession and enabling users to **add the entire bundle** to their shopping cart in one click.
      * **Provide Social Proof**  (Customers Who Bought This Item Also Bought)
  * Related Items (AI-powered)
    * "Deals based on your recent history"
    * 推荐理由
  * Recently Purchased
    * "Buy again"
  * Bestsellers
  * Hand-picked Products
  * Recently Viewed
    * "Keep shopping for"
  * Most Viewed
  * Newest Arrivals
  * Trending Products
    * based on new trends and seasons
  * Personalize Your Email Campaigns

* 模型输入特征：

  * past purchases, viewed products
  * time spent on various pages
  * Location

  * 元信息
    * new trends and seasons (as prompt)
    * product titles and descriptions

* 指标metrics：

  * average order value
  * upsell/cross-sell conversion rate
  * insight into user behavior.

* 产品页面：[**How to Display Product Recommendations Throughout the Sales Cycle** ](https://thegood.com/insights/ecommerce-product-recommendation/#h-how-to-display-product-recommendations-throughout-the-sales-cycle-nbsp)

  * Homepage   ---> "Most Popular" and "Recently Viewed"
    - **Trending products**
    - **Recently viewed**
    - Bestsellers
    - Most viewed
    - Newest arrivals
  * Collection page ---> most popular
    - **Trending products**
    - **Bestsellers**
    - **Most viewed**
    - Recently viewed
    - Newest arrivals
  * Product page
    - **Frequently bought together**
    - **Related items**
    - Newest arrivals
    - Trending products
    - Bestsellers
    - Most viewed
    - Recently viewed
    - Hand-pick products
    - **Note**: Frequently bought together & Related items can be displayed as Product Bundles.
  * Cart page
    - Frequently bought together
    - **Related items** -> cross-selling
    - Newest arrivals
    - Trending products
    - Bestsellers
    - Most viewed
    - Recently viewed

### Agentic Search

#### Hornet

https://hornet.dev/

### 产品

#### Skills AI 搜索

> 参考来源：[YouWare Skills AI Search](https://labs.youware.com/youskill)

* **定位**：AI驱动的技能搜索平台，帮助用户发现和使用合适的AI Skills
* **核心价值**：
  - **智能推荐**：基于用户需求，智能推荐最合适的Skills
  - **语义理解**：理解用户意图，而不仅仅是关键词匹配
  - **分类整理**：将Skills按功能、领域、难度等维度分类
  - **使用示例**：提供具体的使用示例和最佳实践

* [深度｜AI+电商搜索大盘点，又一个资本集中下注的细分赛道](https://mp.weixin.qq.com/s/zaczcDifgT-9Gt5q-R7azQ)
  * VantageDiscovery
  * DayDream
    * 强调基于多模态理解的商品搜索能力，例如其官网展示的场景中，用户上传一张带有条纹的托特包，并希望找到一款类似的无条纹款，DayDream 可以轻松基于这些提示给出搜索结果。
  * Glaze
    * 在该产品中，每个人都会获得一个初始的虚拟时尚买手 Glaze。用户可添加 Glaze 的联系方式，并成为他的好友。随后在用户浏览 Ins、Pinterest 等时尚内容网站时，可以通过分享按钮将你喜欢的内容分享给这位助手。**Glaze 购物助手会积累这些用户分享数据，学习用户的穿衣风格、产品偏好，并随时为你推荐相关商品**，用户可以直接在 Glaze 推荐的链接中进行购买和转化。

#### Google AI Mode

* AI Overview [2023]：有增量信息价值才显示
* AI Mode [2025]：点击进入
  * google搜索和知识图谱
  * 并行子query
  * 多模态
  * 精调gemini



#### GenSpark 百度系创业

#### BaseModel.ai by Synerise

* 技术相关见「深度学习推荐系统.md」
* 一共融了3000万美金，24年7月估值1.2亿美金
  * https://www.financedirectoreurope.com/news/polish-deep-tech-firm-synerise-raises-8-5m-in-series-b-round/?cf-view
  * https://pitchbook.com/profiles/company/89839-00#comparisons



#### WebKul

https://webkul.com/ai-semantic-search-services/

#### PageIndex

> 官网: [https://pageindex.ai/](https://pageindex.ai/)

*   **定位**：专注于特定领域文档分析的AI产品，尤其适用于金融、法律、医疗、技术手册等语义相近的专业文档。
*   **核心技术**：
    *   **逻辑推理与树状搜索 (Logical Reasoning & Tree Search)**：与依赖语义相似性的向量数据库不同，PageIndex采用树状搜索，提供可追溯的推理过程和精确的页面引用。
    *   **MCP (Model Context Protocol)**：通过MCP协议实现与AI Agent的"即插即用"，使其能力可以被灵活集成到各种AI工作流中。
*   **案例**：业界领先的财务报告分析RAG模型 **Mafin 2.5** 正是基于PageIndex构建，在FinanceBench上实现了98.7%的准确率。



#### Typesense

> 官网: [https://typesense.org/](https://typesense.org/)
> 文档: [Recommendations Guide](https://typesense.org/docs/guide/recommendations.html)

*   **定位**：开源、高性能的内存搜索引擎 (In-Memory Search Engine)，定位为 **Algolia 的开源替代品** 和 **Elasticsearch 的易用替代品**。
*   **核心特点**：
    *   **极致性能**：基于 C++ 编写，索引全内存存储（磁盘备份），实现 **<50ms** 的即时搜索响应。
    *   **容错与体验**：内置 **Typo Tolerance**（拼写纠错）、**Geo-Search**（地理位置搜索）、**Faceted Search**（分面搜索）。
    *   **易用性**：配置简单，无 Schema 负担（Auto-Schema），API 设计开发者友好。
*   **AI & 推荐能力**：
    *   **Vector Search**：原生支持向量搜索，可结合 embedding 模型（如 OpenAI, PaLM, Bert）实现语义搜索。
    *   **Hybrid Search**：支持关键词 + 向量混合搜索，平衡精确匹配与语义理解。
    *   **Recommendation**：基于向量相似度实现 "More like this" 推荐；结合用户行为向量可实现个性化推荐 (Personalization)。
    *   **RAG 支持**：常作为 LLM 应用的 Context Retrieval 组件。

#### VantageDiscovery AI Search

> https://www.vantagediscovery.com/blog
>
> Demo：https://demo.vantagediscovery.com/fashion/search

* Intro
  * **VantageDiscovery 最大的竞争力来自他们的自定义向量数据库。**将用户查询的语义理解和对用户个人风格的语义理解结合起来，在几毫秒内从数百万个项目中检索出最个性化、最有针对性的结果
  * VantageDiscovery 的商业策略是为那些独立站卖家、集合店、大型购物网站提供面向商业的搜索引擎。
* e.g.
  * "母亲节给妈妈买什么"或"一个有趣的夜晚外出的衬衫"
  * recipes for a 6 year old's birthday party
  * graduation garden party -> floral sundress、wide-brim sunhat
* 技术文章：
  * 搜索技术历史 https://www.vantagediscovery.com/post/ecommerce-search-transcended-for-the-ai-age
  * 赋能cooklist，semantic search https://www.vantagediscovery.com/post/how-cooklist-brought-their-catalog-to-life-in-unexpected-ways
  * More-Like-This https://www.vantagediscovery.com/post/personalizing-discovery-in-e-commerce-with-more-like-this
  * CRS https://www.vantagediscovery.com/post/elevating-ecommerce-search-from-keywords-to-conversations
    * shift from precision-based to intent-based queries
    * "I'm looking for boots that won't give up on me in the rain but still let me look my best at a café."
    * Cozy spot, pet-friendly romantic weekend getaway
  * 对HNSW的改进 https://www.vantagediscovery.com/post/the-hush-hush-secret-of-accuracy-of-hnsw-and-vector-databases
  * PR文章 https://www.vantagediscovery.com/post/vantage-discovery-raises-16m-to-bring-ai-powered-product-discovery-to-commerce
  * Semantic search的经验 https://www.vantagediscovery.com/post/5-things-i-learned-building-85-semantic-search-indexes
    * A clear, concise, salient set of text (3-4 paragraphs is a good rule of thumb) that describes the style, use, and attributes in real human-understandable terms is the number one predictor of great results out of the box.
    * Pictures are worth way more than 1,000 words (or floats!).
    * You must process images with clever vision LLM prompts or an overlaid trained image+text embedding model and include that in the embedding to be searched. It's crucial the text and image are combined into a single embedding (or at least single model).
    * **Adjustments like** [**keyword boosting**](https://docs.vantagediscovery.com/docs/search-options#keyword-support), fine-tuned embedding models, and query augmentation allow reduction of these creative jumps. However, don't overdo this, as sometimes a little variety and some non-intuitive jumps can actually add to the diversity of your results. Variety in the results, even non-obvious ones, may benefit and delight your users. With keywords, you might have shown ZERO-ZILCH-NADA results before, but now you show some variety and the best if not creative results given your catalog!
  * 聚焦数据预处理 https://www.vantagediscovery.com/post/is-ai-powered-data-engineering-the-key-to-unlocking-your-product-catalogs-potential
  * style向量检索 https://www.vantagediscovery.com/post/vector-math-never-looked-so-floral-how-vantage-is-revolutionizing-e-commerce-search
  * hybrid search https://www.vantagediscovery.com/post/compound-ai-search-where-keywords-and-vectors-are-just-the-beginning
  * semantic search的科普 https://www.vantagediscovery.com/post/semantic-101
    * `text-embedding-3-large` model with 2048 dimensions
  * 高维向量可视化 https://www.vantagediscovery.com/post/from-high-dimensions-to-human-comprehension
  * AI可解释性 https://www.vantagediscovery.com/post/the-future-of-e-commerce-is-ai-powered-and-interpretable
    * sparse autoencoders (SAEs) https://transformer-circuits.pub/2024/scaling-monosemanticity/
    * Hyper-Personalized Product Discovery
    * Optimized Merchandising and Assortment
    * Enhanced Explainable Search
  * 搜索电商的商业逻辑和关键技术 https://www.vantagediscovery.com/post/adapt-or-die-why-retailers-want-to-be-like-amazon
    * Implicit personalization at an n of 1
    * Blending keyword and semantic search
    * Explicit style personalization
    * Personalized shopping assistants
  * Salesforce AppExchange https://www.vantagediscovery.com/post/introducing-vantage-discovery-for-salesforce-commerce-cloud-unlock-the-future-of-ai-powered-retail
  * 关于semantic search的优化 https://www.vantagediscovery.com/post/semantic-search-using-matryoshka-embedding-vectors
  * 分析传统search的缺点 https://www.vantagediscovery.com/post/ai-shopping-assistants-and-semantic-search
    * When searchers find what they're looking for, 92% purchase that item and 78% buy at least one additional item with an average of 3 additional items purchased after a successful search. On the other hand, 53% of consumers abandon the website entirely when they have an unsuccessful search.
    * https://llcbuddy.com/data/e-commerce-search-statistics/
* Note:
  * search option，涉及关键词检索相关 https://docs.vantagediscovery.com/docs/search-options#field-value-weighting
  * 图片上增加upvote，用于采集数据

![640](./AI-Agent-Product&PE/640.webp)



#### Google Vertex Search

> https://cloud.google.com/enterprise-search?hl=en

* 技术介绍（RAG）
  * simplified the end-to-end search and discovery process of managing ETL, OCR, chunking, embedding, indexing, storing, input cleaning, schema adjustments, information retrieval, and summarization to just a few clicks
  * 融合AI for document understanding
  * **Your RAGs powered by Google Search technology**
    * https://cloud.google.com/blog/products/ai-machine-learning/rags-powered-by-google-search-technology-part-1
      * semantic search
      * *Neural matching learns the relationships between queries and documents*
      * A production-grade semantic search is not just a similarity search, but must provide smart recommendation to users.
      * 向量检索使用[ScaNN](https://blog.research.google/2020/07/announcing-scann-efficient-vector.html)
    * https://cloud.google.com/blog/products/ai-machine-learning/rags-powered-by-google-search-technology-part-2
  * [Grounding能力](https://cloud.google.com/vertex-ai/generative-ai/docs/grounding/overview)
  * 基础的IR能力，[Vector Search](https://cloud.google.com/vertex-ai/docs/vector-search/quickstart)

![https://storage.googleapis.com/gweb-cloudblog-publish/images/3._Vertex_AI_Search.max-1300x1300.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/3._Vertex_AI_Search.max-1300x1300.png)

* 产品形态 https://cloud.google.com/use-cases/recommendations?hl=zh-cn
  * [Vertex AI Search for retail](https://cloud.google.com/solutions/retail-product-discovery) offers retailers the ability to improve the search, product recommendations, and browsing experience on their channels.
    * Retail companies are harnessing AI with Google Cloud today to recommend **tailored products and promotions to shoppers** and reap business results, such as **increased sales,** **average order value****, and** **customer lifetime value**.
    * LLM based Recommendation方便商家人工干预推荐结果，进行运营企划活动。实现saas定制化需求的成本低。
  * [Vertex AI Search for media](https://cloud.google.com/generative-ai-app-builder/docs/about-media) offers media and entertainment companies the ability to provide more personalized content recommendations powered by generative AI, increasing consumer time spent on their platforms, which can lead to higher engagement, revenue, and retention.
  * [Generic Recommendation Data Store](https://cloud.google.com/generative-ai-app-builder/docs/create-data-store-recommendations)
  * [Vertex AI Search for healthcare and life sciences](https://cloud.google.com/generative-ai-app-builder/docs/create-app-hc) is a medically tuned search that improves patient and provider experience. [支持医疗搜索](https://www.googlecloudpresscorner.com/2023-10-09-Google-Cloud-Adds-New-Features-to-Vertex-AI-Search-for-Healthcare-and-Life-Science-Companies)

![image-20240920165612409](./AI-Agent-Product&PE/vertex-search.png)

* LLM和Semantic Search互相增强：
  * Prompt：Given that it's the beginning of winter, a customer is browsing for clothing on an e-commerce site. Winters are cold in their city. They entered "warm clothing for winter" as a search term on the site. What other search terms might they use to find related and cross-sell items?
  * Responses from an LLM may include the following queries:
    - Type-specific: Warm winter jackets, Cozy knitwear, Thermal leggings, Waterproof snow boots
    - Activity-specific: Ski clothing, Winter running gear, Work-appropriate winter outfits, Cozy homewear
    - Style-specific: Cashmere sweaters, Puffer vests, Statement scarves, Athleisure-inspired winter looks
  * 优势：多样性强
  * 局限性：冷启动The models may not be familiar with newly added product names or trained to memorize millions of product model numbers in its embedding space. 用hybrid search解决
* demo
  * stackoverflow的检索：https://ai-demos.dev/demos/matching-engine
    * https://cloud.google.com/blog/products/ai-machine-learning/how-to-use-grounding-for-your-llms-with-text-embeddings?hl=en
* 算法进阶
  * 召回+rerank
  * Filtering and boosting
    * https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata
  * Extraction and generation
    * 三层：*Snippet, Extractive answer, and Extractive Segment*
  * Summarization and multi-turn search
    * generating [search result summaries](https://cloud.google.com/generative-ai-app-builder/docs/get-search-summaries) and also supports [follow-up questions](https://cloud.google.com/generative-ai-app-builder/docs/multi-turn-search) with multi-turn search to provide a context-aware search.
  * document processing
    * **Document understanding and text chunking**
    * **Document and query annotation with Knowledge Graph**
    * ![https://storage.googleapis.com/gweb-cloudblog-publish/images/15._document_processing.max-1100x1100.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/15._document_processing.max-1100x1100.png)
* 支持custom embedding能力
  * https://cloud.google.com/generative-ai-app-builder/docs/bring-embeddings
  * 场景：
    * Your embeddings have been trained on custom words, such as internal terms whose semantic similarity wouldn't be captured by training on public data-for example, organization-specific terms that appear only in private documents.
    * You've created embeddings for user profiles and want to use these to create a personalized, semantically-relevant document ranking. You can use your embeddings to get personalization-based ranking, which can augment Google's document embeddings for relevance-based ranking.
  * `0.5 * relevance_score + 0.3 * dotProduct(example_embedding_field)`
* Collect scattered enterprise data
  * **Blended Search and web crawling**
    * All you have to do is specify[ the URL or URL pattern](https://cloud.google.com/generative-ai-app-builder/docs/create-data-store-es#website) and Vertex AI Search will instantly create a data store with all the relevant website pages. You can then use [Google Search Central](https://developers.google.com/search), to manage site crawling on your website.
  * **Connectors**： [Connectors](https://cloud.google.com/generative-ai-app-builder/docs/prepare-data)

![https://storage.googleapis.com/gweb-cloudblog-publish/images/17._blended_search.max-1300x1300.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/17._blended_search.max-1300x1300.png)

* 更多资料：
  * LangChain-based samples and documents: [RAG sample notebooks using Vertex AI Search, PaLM, and LangChain](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/search/retrieval-augmented-generation) and [Vertex AI Search support in LangChain](https://python.langchain.com/docs/integrations/retrievers/google_vertex_ai_search)
  * [Grounding in Vertex AI](https://cloud.google.com/vertex-ai/docs/generative-ai/grounding/ground-language-models): provides a quick and easy way for grounding
  * [Check Grounding API](https://cloud.google.com/generative-ai-app-builder/docs/check-grounding?hl=en) provides a grounding score for an answer candidate
  * Vertex AI Conversation-based grounding: [Vertex AI Search and Conversation: search with follow-ups](https://cloud.google.com/generative-ai-app-builder/docs/multi-turn-search)
  * [How to use custom embedding with Vertex AI Search](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/search/custom-embeddings/custom_embeddings.ipynb)
  * [Vertex AI Search and Conversation product page](https://cloud.google.com/vertex-ai-search-and-conversation?hl=en)
  * [Get started with Vertex AI Search](https://cloud.google.com/generative-ai-app-builder/docs/try-enterprise-search)
  * [Vertex AI Search sample notebooks](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/search) on GitHub Gen AI repo
  * Video: [Harnessing the power of generative AI to deliver next-gen search experiences](https://youtu.be/HD_xreaLKb4?feature=shared)

##### 工程相关

* 在线链路：

  * 核心是session id，先得到搜索结果+session id，再通过session id获取生成结果


  * Get answer/follow-ups:https://cloud.google.com/generative-ai-app-builder/docs/answer#commands_for_follow-up_questions


  * Get search result:https://cloud.google.com/generative-ai-app-builder/docs/answer#commands_for_follow-up_questions

  * grounding输出可支持返回对话中直接相关的内容/物品

```
{
  "answer": {
    "state": "SUCCEEDED",
    "answerText": "SQL stands for Structured Query Language and is a programming language used to manage, query, and retrieve data in a relational database. It is the standard language used by relational database management systems (RDBMS) such as PostgreSQL, SQL Server, MySQL, and Oracle Database. SQL statements are written in a statement format for queries and other database operations, allowing users to manipulate data in relational database tables. SQL is used to create and update the structure of tables, read and write data, manage user permissions, and perform administrative tasks. While originally created for relational databases, SQL is now a foundation for many technology capabilities, making SQL knowledge essential for many technology roles. \n",
    "citations": [
      {
        "endIndex": "137",
        "sources": [
          {
            "referenceId": "0"
          },
          {
            "referenceId": "1"
          }
        ]
      },
      {
        "startIndex": "138",
        "endIndex": "437",
        "sources": [
          {
            "referenceId": "3"
          }
        ]
      },
      {
        "startIndex": "438",
        "endIndex": "575",
        "sources": [
          {
            "referenceId": "2"
          }
        ]
      },
      {
        "startIndex": "576",
        "endIndex": "742",
        "sources": [
          {
            "referenceId": "3"
          }
        ]
      }
    ],
    "references": [
      {
        "chunkInfo": {
          "content": "There may be a second table that stores visit information. A relational database uses a unique ID for each row to maintain the linked patient information across the two tables. This way, you can quickly look up the visits of each patient. Sign up for a free trial for any of Google Cloud's SQL databases, which include AlloyDB, Cloud SQL, and Spanner. Get started for free What is SQL? SQL (Structured Query Language) is a programming language used to store, retrieve, and manage data in a relational database. SQL statements are English-like, making the language accessible to software developers, data analysts, and other practitioners. Benefits of SQL databases Enterprises choose SQL databases for being: Efficient. Relational databases are incredibly efficient in managing complex queries. Fast. SQL databases can retrieve large amounts of data, quickly. This makes them highly desirable for real-time transactional data. Reliable. SQL databases provide a high degree of data integrity and are ACID-compliant. SQL database engines There are numerous SQL database engines (products) used to build software applications. Some of the most popular include PostgreSQL, MySQL, SQL Server, and Oracle. Some database engines are open source while others are commercial offerings. ",
          "relevanceScore": 0.9,
          "documentMetadata": {
            "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/7218ff4f57328d86059246d4af3a9953",
            "uri": "https://cloud.google.com/discover/what-are-sql-databases",
            "title": "SQL Databases | Google Cloud"
          }
        }
      },
      {
        "chunkInfo": {
          "content": "PostgreSQL vs. SQL Server: What's the difference? | Google Cloud Page Contents Topics PostgreSQL vs. SQL PostgreSQL vs SQL Server: What are the key differences? Trying to find the right database for your applications? When it comes to choosing a database technology, the most common SQL options to consider are PostgreSQL vs. SQL Server. While both systems share many core features, there are some key differences-the major one being that PostgreSQL is open source and SQL Server is owned by Microsoft. Today, it is more vital than ever for companies to be able to manage, store, and activate data for modern business operations. With the growing assortment of databases available to choose from, it can be overwhelming to pick the right one for your applications. The most important thing to remember is that no single database will be a good match for every project requirement, so it's critical to understand the option that will work best for your specific use case. So, what is PostgreSQL vs. SQL Server? In this short guide, we'll discuss the basic differences between PostgreSQL and SQL Server. Get started for freeStay informed What is SQL? Structured Query Language or SQL, as it's more commonly known, is a programming language used to manage, query, and retrieve data in a relational database. ",
          "relevanceScore": 0.8,
          "documentMetadata": {
            "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/f7cd9afab1282a9f57cdcee1885bb4c6",
            "uri": "https://cloud.google.com/learn/postgresql-vs-sql",
            "title": "PostgreSQL vs. SQL Server: What's the difference? | Google Cloud"
          }
        }
      },
      {
        "chunkInfo": {
          "content": "SQL Databases | Google Cloud Page Contents Topics What are SQL databases? What are SQL databases? A SQL database, also known as a relational database, is a system that stores and organizes data into highly structured tables of rows and columns. These databases offer Structured Query Language (SQL) to read and write the data, and are categorized as relational database management systems (RDBMS). SQL statements are used to create and update the structure of tables, read and write data, manage user permissions, and perform administrative tasks. For example, a CREATE statement is used to create a table, an INSERT statement adds a new row to a table, and a SELECT statement performs a database query. Statements that make structural or administrative changes are usually reserved for software developers and administrators, while read and write operations are performed by end-user applications. A relational database maintains the ability to link information across multiple tables. This format makes it easy to quickly gain insights about the relationships between various columns or data points in these tables. A relational database can create indexes for particular columns for faster lookups. For example, a healthcare facility might maintain a table containing rows of patient information, where each row is one patient and the columns contain data points, such as the patient's name, insurance information, and contact details. ",
          "relevanceScore": 0.8,
          "documentMetadata": {
            "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/7218ff4f57328d86059246d4af3a9953",
            "uri": "https://cloud.google.com/discover/what-are-sql-databases",
            "title": "SQL Databases | Google Cloud"
          }
        }
      },
      {
        "chunkInfo": {
          "content": "It is the standard language used by relational database management systems (RDBMS), including PostgreSQL, SQL Server, MySQL, and Oracle Database. SQL typically uses commands written in statement format for queries and other database operations, which allow users to manipulate data in relational database tables. While originally created for relational databases, SQL acts as a foundation for many of today's technology capabilities, making SQL knowledge an essential skill for many technology roles today, including data analysts, database engineers, and even backend programming. However, you will find that there are different variants of SQL depending on the database or database management system that you choose. What is Microsoft SQL Server? SQL Server is a leading RDBMS that is built on top of SQL and developed by Microsoft. It is used to manage and store data to support numerous enterprise use cases for business intelligence, transaction processing, data analytics, and machine learning services. SQL Server has a row-based table structure that allows you to connect related data elements from different tables without having to store data multiple times in a database. In general, Microsoft SQL Server is known for its high availability, fast performance when handling large workloads, and easy integration with other applications to gain business intelligence across your entire data estate. For more information, we recommend reviewing the official SQL Server documentation. ",
          "relevanceScore": 0.8,
          "documentMetadata": {
            "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/f7cd9afab1282a9f57cdcee1885bb4c6",
            "uri": "https://cloud.google.com/learn/postgresql-vs-sql",
            "title": "PostgreSQL vs. SQL Server: What's the difference? | Google Cloud"
          }
        }
      },
      {
        "chunkInfo": {
          "content": "Send feedback The GoogleSQL language in Spanner bookmark_borderbookmark Stay organized with collections Save and categorize content based on your preferences. Dismiss Got it GoogleSQL is the new name for Google Standard SQL! New name, same great SQL dialect. This page provides an overview of supported statements in GoogleSQL. GoogleSQL is an ANSI compliant Structured Query Language (SQL) which includes the following types of supported statements: Query statements, also known as Data Query Language (DQL) statements, are the primary method to analyze data in Spanner. They scan one or more tables or expressions and return the computed result rows. Data Definition Language (DDL) statements let you create and modify database objects such as tables, views, and database roles. Data Manipulation Language (DML) statements enable you to update, insert, and delete data from your Spanner tables. Data Access Control statements let you grant and revoke access privileges at the table and column level. Transaction Control statements allow you to manage transactions for data modifications. Was this helpful? Send feedback Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License, and code samples are licensed under the Apache 2.0 License. For details, see the Google Developers Site Policies. Java is a registered trademark of Oracle and/or its affiliates. ",
          "relevanceScore": 0.7,
          "documentMetadata": {
            "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/0c5c094170756eeb6bdfec6eb5c7d081",
            "uri": "https://cloud.google.com/spanner/docs/reference/standard-sql/overview",
            "title": "The GoogleSQL language in Spanner | Google Cloud"
          }
        }
      },
      {
        "chunkInfo": {
          "content": "FAQ Expand all What is Cloud SQL? Cloud SQL is a service that delivers fully managed relational databases in the cloud. It offers MySQL, PostgreSQL, and SQL Server database engines. How is Cloud SQL different from other cloud databases? Cloud SQL is valued for its openness, ease of use, security, cost-efficiency, and Google Cloud integration-in fact, more than 95% of Google Cloud's top 100 customers use it. If you're comparing PostgreSQL options on Google Cloud, view our comparison chart. What's the difference between the Enterprise and Enterprise Plus editions? For PostgreSQL, the Enterprise Plus edition brings enhanced availability, performance, and data protection capabilities. Specifically, it provides a 99.99% availability SLA with near-zero downtime maintenance, optimized hardware and software configurations, intelligent data caching for read-intensive transactional workloads, a configurable data cache option and 35 days of log retention. For MySQL, the Enterprise Plus edition brings enhanced availability, performance, and data protection capabilities. Specifically, it provides a 99.99% availability SLA with near-zero downtime maintenance, optimized hardware and software configurations, intelligent data caching for read-intensive transactional workloads, a configurable data cache option, 35 days of log retention and advanced disaster recovery capabilities like orchestrated failover and switchback. ",
          "relevanceScore": 0.7,
          "documentMetadata": {
            "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/931f2c8e19ed54a407857f1cad3b5aaa",
            "uri": "https://cloud.google.com/sql",
            "title": "Cloud SQL for MySQL, PostgreSQL, and SQL Server | Google Cloud"
          }
        }
      },
      {
        "chunkInfo": {
          "content": "PostgreSQL versus SQL PostgreSQL is an open-source, object-relational database (ORDBMS) designed for enterprise-level performance and is valued for its reliability and robust features. Its long history of development and its use of SQL makes it one of the most popular open source databases worldwide. Its default procedural language is an extension of pgSQL (PL/pgSQL), with procedural language extensions of Tcl, Perl, and Python included in the standard distribution (written as PL/Tcl, PL/Perl, and PL/Python). Many more languages are supported through extensions, including Java, Ruby, C, C++, Delphi, and JavaScript. For a more in-depth comparison, visit our PostgreSQL versus SQL guide. MySQL versus SQL MySQL is a popular open source relational database created in 1995 and currently sponsored by Oracle. It supports SQL queries and can be administered either through a graphical user interface (GUI) or a command line. MySQL can be deployed manually on a physical machine or through a cloud service provider. Enterprises are increasingly choosing fully managed services to reduce the maintenance burden of their databases. What is SQL Server? SQL Server is a Microsoft-owned database that runs SQL queries. Dive into the differences between PostgreSQL and SQL Server. ",
          "relevanceScore": 0.6,
          "documentMetadata": {
            "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/7218ff4f57328d86059246d4af3a9953",
            "uri": "https://cloud.google.com/discover/what-are-sql-databases",
            "title": "SQL Databases | Google Cloud"
          }
        }
      },
      {
        "chunkInfo": {
          "content": "Send feedback On this page BigQuery SQL dialects Changing from the default dialect What's next Introduction to SQL in BigQuery bookmark_borderbookmark Stay organized with collections Save and categorize content based on your preferences. Dismiss Got it GoogleSQL is the new name for Google Standard SQL! New name, same great SQL dialect. This document provides an overview of supported statements and SQL dialects in BigQuery. GoogleSQL is an ANSI compliant Structured Query Language (SQL) which includes the following types of supported statements: Query statements, also known as Data Query Language (DQL) statements, are the primary method to analyze data in BigQuery. They scan one or more tables or expressions and return the computed result rows. Procedural language statements are procedural extensions to GoogleSQL that allow you to execute multiple SQL statements in one request. Procedural statements can use variables and control-flow statements, and can have side effects. Data Definition Language (DDL) statements let you create and modify database objects such as tables, views, functions, and row-level access policies. Data Manipulation Language (DML) statements enable you to update, insert, and delete data from your BigQuery tables. Data Control Language (DCL) statements let you control BigQuery system resources such as access and capacity. Transaction Control Language (TCL) statements allow you to manage transactions for data modifications. ",
          "relevanceScore": 0.6,
          "documentMetadata": {
            "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/2f6fc3e29873518196cb50195d7ded45",
            "uri": "https://cloud.google.com/bigquery/docs/introduction-sql",
            "title": "Introduction to SQL in BigQuery | Google Cloud"
          }
        }
      },
      {
        "chunkInfo": {
          "content": "Database administration Cloud SQL pricing Connect to a Cloud SQL managed database Cloud SQL updates Configuration updates System updates What's next Home Cloud SQL Documentation Guides Was this helpful? Send feedback Cloud SQL overview bookmark_borderbookmark Stay organized with collections Save and categorize content based on your preferences. Dismiss Got it On this page Database configurations with Cloud SQL Use cases for Cloud SQL What Cloud SQL provides What is a Cloud SQL instance? Database administration Cloud SQL pricing Connect to a Cloud SQL managed database Cloud SQL updates Configuration updates System updates What's next Cloud SQL is a fully managed relational database service for MySQL, PostgreSQL, and SQL Server. This frees you from database administration tasks so that you have more time to manage your data. This page discusses basic concepts and terminology for Cloud SQL, which provides SQL data storage for Google Cloud. For a more in-depth explanation of key concepts, see the key terms and features pages. For information about how Cloud SQL databases compare with one another, see Cloud SQL feature support by database engine. Database configurations with Cloud SQL The following video shows you the benefits of using Cloud SQL. ",
          "relevanceScore": 0.6,
          "documentMetadata": {
            "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/4098ae11bfa400e8f1b8e9ba59d2b71b",
            "uri": "https://cloud.google.com/sql/docs/introduction",
            "title": "Cloud SQL overview"
          }
        }
      },
      {
        "chunkInfo": {
          "content": "Cloud SQL documentation View all product documentation Cloud SQL is a fully-managed database service that helps you set up, maintain, manage, and administer your relational databases on Google Cloud Platform. You can use Cloud SQL with MySQL, PostgreSQL, or SQL Server. Not sure what database option is right for you? Learn more about our database services. Learn more about Cloud SQL. Documentation resources Find quickstarts and guides, review key references, and get help with common issues. format_list_numbered Guides Cloud SQL overview Database engine feature support MySQL PostgreSQL SQL Server find_in_page Reference gcloud commands REST API Client libraries info Resources Pricing Release notes Resources Try Cloud SQL for yourself Create an account to evaluate how our products perform in real-world scenarios. New customers also get $300 in free credits to run, test, and deploy workloads. Try Cloud SQL free Was this helpful? Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License, and code samples are licensed under the Apache 2.0 License. For details, see the Google Developers Site Policies. Java is a registered trademark of Oracle and/or its affiliates. Last updated 2024-08-29 UTC. ",
          "relevanceScore": 0.5,
          "documentMetadata": {
            "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/37935181d99a6ad3b4897e673a7a7986",
            "uri": "https://cloud.google.com/sql/docs",
            "title": "Cloud SQL documentation"
          }
        }
      }
      ],
    "steps": [
      {
        "state": "SUCCEEDED",
        "description": "Rephrase the query and search.",
        "actions": [
          {
            "searchAction": {
              "query": "What is SQL?"
            },
            "observation": {
              "searchResults": [
                {
                  "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/7218ff4f57328d86059246d4af3a9953",
                  "uri": "https://cloud.google.com/discover/what-are-sql-databases",
                  "title": "SQL Databases | Google Cloud",
                  "snippetInfo": [
                    {
                      "snippet": "\u003cb\u003eSQL\u003c/b\u003e (Structured Query Language) is a programming language used to store, retrieve, and manage data in a relational database. \u003cb\u003eSQL\u003c/b\u003e statements are English-like, ...",
                      "snippetStatus": "SUCCESS"
                    }
                  ]
                },
                {
                  "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/f7cd9afab1282a9f57cdcee1885bb4c6",
                  "uri": "https://cloud.google.com/learn/postgresql-vs-sql",
                  "title": "PostgreSQL vs. SQL Server: What's the difference? | Google Cloud",
                  "snippetInfo": [
                    {
                      "snippet": "\u003cb\u003eSQL\u003c/b\u003e typically uses commands written in statement format for queries and other database operations, which allow users to manipulate data in relational database ...",
                      "snippetStatus": "SUCCESS"
                    }
                  ]
                },
                {
                  "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/3afdede140d0906c2146a2f2b3a7821e",
                  "uri": "https://cloud.google.com/blog/topics/developers-practitioners/what-cloud-sql",
                  "title": "What is Cloud SQL? | Google Cloud Blog",
                  "snippetInfo": [
                    {
                      "snippet": "It is a fully managed relational database for MySQL, PostgreSQL and \u003cb\u003eSQL\u003c/b\u003e Server. It reduces maintenance cost and automates database provisioning, storage ...",
                      "snippetStatus": "SUCCESS"
                    }
                  ]
                },
                ...
                {
                  "document": "projects/123456/locations/global/collections/default_collection/dataStores/my-data-store/branches/0/documents/0c5c094170756eeb6bdfec6eb5c7d081",
                  "uri": "https://cloud.google.com/spanner/docs/reference/standard-sql/overview",
                  "title": "The GoogleSQL language in Spanner | Google Cloud",
                  "snippetInfo": [
                    {
                      "snippet": "\u003cb\u003eGoogleSQL\u003c/b\u003e is the new name for Google Standard \u003cb\u003eSQL\u003c/b\u003e! New name, same great \u003cb\u003eSQL\u003c/b\u003e dialect. This page provides an overview of supported statements in \u003cb\u003eGoogleSQL\u003c/b\u003e.",
                      "snippetStatus": "SUCCESS"
                    }
                  ]
                }
              ]
            }
          }
        ]
      }
    ]
  },
  "answerQueryToken": "NMwKDAiFm_y2BhC_nfrYAxIkNjZkYjg3NjItMDAwMC0yZTBkLTg0ZDAtMDg5ZTA4MmRjYjg0"
}
```





#### Azure (AI-Enhanced Search)

* Build-in vectorization
  * Data chunking during indexing
  * Text-to-vector conversion during indexing
  * Text-to-vector conversion during queries
* 多语言，Translation and language detection for multi-lingual search
* 实体抽取，Entity recognition to extract people names, places, and other entities from large chunks of text
* 实体标注抽取，Key phrase extraction to identify and output important terms
* OCR，Optical Character Recognition (OCR) to recognize printed and handwritten text in binary files
* 图文多模，Image analysis to describe image content, and output the descriptions as searchable text file

#### 火山 Viking AI 搜索解决方案

> 引自白皮书：https://bytedance.larkoffice.com/file/LwHqbgN2oo4YQuxf6KucPowYnHe

* **核心定位**：火山引擎推出的一站式 AI 搜索与知识管理解决方案，基于"大模型+搜索引擎"的 RAG 架构，旨在解决大模型在企业应用中的幻觉、知识滞后及数据安全问题。
* **技术架构**：
  * **VikingDB**：自研全托管向量数据库，支持百亿级向量检索，提供毫秒级延迟，支撑海量非结构化数据的高效存储与检索。
  * **混合检索（Hybrid Search）**：结合关键词检索（BM25）和向量检索（Embedding），兼顾精确匹配与语义理解，提升召回率。
  * **多路召回与精排（Rerank）**：支持多路召回策略，并内置 Cross-Encoder 精排模型，对召回结果进行深度语义重排序，显著提升 TopK 准确性。
  * **LLM 集成**：无缝接入豆包（Doubao）、Skylark 等大模型，支持 Prompt 编排，实现高质量的问答与摘要生成。
* **核心优势**：
  * **端到端全链路**：提供从数据解析（ETL）、切片、向量化、索引构建到检索增强生成的全流程能力，降低开发门槛。
  * **高性能与弹性**：针对云原生架构优化，支持弹性伸缩，满足高并发查询需求。
  * **数据安全与私有化**：支持私有化部署（VPC），保障企业核心数据资产安全。
* **典型应用场景**：
  * **企业知识库**：构建企业内部的"第二大脑"，帮助员工快速查找文档、政策、代码及技术资料。
  * **智能客服**：基于知识库自动回答用户咨询，提升服务效率与准确度，降低人工成本。
  * **电商导购**：理解用户复杂的自然语言购物意图，推荐精准商品，提升转化率。

#### Algolia (电商搜索推荐)

* https://www.algolia.com/
* [Get started with click and conversion events](https://www.algolia.com/doc/guides/sending-events/getting-started/?utm_medium=page_link&utm_source=dashboard)
* 对接了包括shopify等接近10个电商平台系统，无缝衔接数据，极为简单方式（4步）提供以下推荐
  - [Frequently Bought Together](https://www.algolia.com/doc/guides/building-search-ui/ui-and-ux-patterns/recommend/js/?utm_medium=page_link&utm_source=dashboard#frequently-bought-together) （频繁购买放一起）
  - [Related Products and Related Content](https://www.algolia.com/doc/guides/building-search-ui/ui-and-ux-patterns/recommend/js/?utm_medium=page_link&utm_source=dashboard#related-products-and-related-content) （相关产品，相关内容）
  - [Trending Products](https://www.algolia.com/doc/guides/building-search-ui/ui-and-ux-patterns/recommend/js/?utm_medium=page_link&utm_source=dashboard#trending-items) （流行产品）
  - [Looking Similar](https://www.algolia.com/doc/guides/building-search-ui/ui-and-ux-patterns/recommend/js/?utm_medium=page_link&utm_source=dashboard#looking-similar) （look-alike）

* 算法：
  * 算法细节：https://www.algolia.com/doc/guides/algolia-recommend/overview/
  * [归因](https://www.algolia.com/doc/guides/sending-events/getting-started/)
    * Client-side versus server-side events

#### ChatGPT Shopping

https://www.bbc.com/news/articles/c87p2rppx4po



#### ACCIO（电商导购搜索）

> https://www.accio.com/

#### Glean（企业内部搜索）

> https://mp.weixin.qq.com/s/a3DhXOykVslxXbpobzIUCg



#### Cohere（企业内部搜索）

> https://zhuanlan.zhihu.com/p/11930776501

#### 链企AI（深度搜索）

> https://www.lianqiai.cn/

#### 360 AI搜索

> [双10亿：AI重塑搜索 | 一文看懂AI搜索现状和未来](https://mp.weixin.qq.com/s/DvEnhyk6ytQ8NcSGCvgSUw)

![图片](./AI-Agent-Product&PE/640)

* 一次AI搜索，调用1次大模型？
  * 错！答案是**会调用9次大模型，并且不同任务里会有不同大模型参与**
  * 用户输入Query并点击搜索后，360会先调用一个2B-7B之间响应非常快的意图识别模型，快速理解Query，并做关键词识别、参数抽取、意图识别、搜索词改写等工作。
  * 接下来会进行5次搜索，搜索完后对内容进行ReRank，这里面排序、选择哪些内容作为主答案，也需要LLM参与。
  * 基于生成的答案，要生成各种追问、延伸阅读、相关事件、思维导图，这里面360思维导图的效果之所以好，就是360专门去训练了一个模型，才能够把结构化的信息比较准确和有结构的描述出来。

* 秘塔AI搜索的问题
  * 小参数量模型*上下文窗口很短，所以只能讨巧：**迭代调用，分批生成**
    * 第一步先生成一个大纲，然后再基于大纲去做逐步的扩写，整体拼凑下来就能够得到很长的文章。
    * 可能导致内容重复、内容质量低
  * 360的策略：**用中文搜一次、再用英文搜一次**
* 关于prompt
  * 对于总结，他们确实可以用一个很短的Prompt（迭代了非常多的版本）获得很好的总结结果，**但是AI搜索用户的意图有很多，并不单纯是内容总结。**对于模型来说，对不同的搜索意图，想要生成好的结果，是需要传递给大模型不同的价值取向的。
  * query的意图识别分类做到了4000多种，每一种需求配对应的Prompt
* 期望AI搜索处理复杂问题
  * 假设你在搜索"找到波士顿最受欢迎的瑜伽或普拉提工作室，并显示其入门优惠和从Beacon Hill步行的时间"。多步推理的AI会：
    * 识别出你要找的是瑜伽或普拉提工作室。
    * 找到波士顿地区的相关工作室。
    * 筛选出那些在当地受欢迎的工作室。
    * 检查这些工作室是否提供新会员的入门优惠。
    * 计算每个工作室从Beacon Hill步行的时间。
    * 综合以上信息，给出一个详细的结果列表。
* 索引库的成本：爬5000万的网页，大概需要一两百万RMB。（From 360AI）
* AI SEO：每天生成数百万个答案网页，覆盖自己搜索内的流量
* 本地大模型

![图片](./AI-Agent-Product&PE/640-20241019015912504)

#### Perplexity

* [Perplexity CEO揭秘🤖搜索内核：不训练模型、关键在于路由编排、比搜索引擎更敢说](https://mp.weixin.qq.com/s/aBAd6-mDEgNCo8s2hOsE3w)
  * AI搜索优势：
    * 对于基于LLM的答案引擎，传统的检索方式只需要优化召回率即可
  * 关于使用网页
    * **使用来自多个搜索提供商的大量排名信号。我们实际上构建了自己的索引，但也依赖于大量数据提供商的排名信号**。对于某些我们不自行抓取或爬取的网络域名，我们还依赖于第三方数据提供商，这些提供商只提供高层级的摘要片段和与URL相关的元数据，而不是实际内容。
    * 人们对这些域名的信任程度
  * query匹配 - ngram重叠 - 语义检索
    * 基于查询词匹配，这类似于传统的检索，例如TF-IDF风格的检索。
  * 搜集开放式信息
    * 我应该投资英伟达吗？我不太明白。所有信息都已被计入价格了吗？黑色世界芯片延误会怎样？对训练GPU的需求如何？英伟达现在的竞争对手是谁？它仍然没有竞争对手吗？五年后的市场会怎样？这将如何影响亚马逊网络服务（AWS）的收入？英伟达的利润率是如何被挤压的？谁可能会这么做？
* Perplexity发布42页AI指南 http://xhslink.com/o/uRPa3J7QNd
  * Scale yourself
  *


#### 科学类搜索 SciMaster

https://mp.weixin.qq.com/s/mHz-D6UN3-4MUZSMEGt4ug

#### 医疗AI搜索 OpenEvidence

[一个免费垂直领域AI搜索产品，凭什么8个月估值冲到60亿美金？](https://mp.weixin.qq.com/s/daRpt9ow0jFA-I4vs4gXCw)

#### 其它

* 视频/播客：
  * https://dexa.ai/
  * 综述：https://mp.weixin.qq.com/s/t09ffrqc9C5xMj48zna-0A

* [垂直](https://www.bigcommerce.com/articles/ecommerce/recommendation-engine/#h2_best_ecommerce_recommendation_engines)：algolia、boomreach、clerk、emrsys、nosto、[Boost Commerce](https://boostcommerce.net/)
* 日本： silveregg（推荐），ES(搜索）、zeta search/algolia (搜推）



## LLM + DataProcessing

* [Is AI-Powered Data Engineering the Key to Unlocking Your Product Catalog's Potential? -- VantageDiscovery](https://www.vantagediscovery.com/post/is-ai-powered-data-engineering-the-key-to-unlocking-your-product-catalogs-potential)
  * The Operational Focus of Traditional Product Catalogs
  * Unlocking the Power of Untapped Data Sources

![66a73231a81895c66be5c687_669ab3b0b570c6869c1069d4_blog_ai_de_product_catalog_enriched](./AI-Agent-Product&PE/66a73231a81895c66be5c687_669ab3b0b570c6869c1069d4_blog_ai_de_product_catalog_enriched.png)



## Function Calling

### Intro

> 工业级应用还是建议做意图和槽位解析，手动判断函数是否执行

* interface
  * UI
    * CLI->GUI->CUI (Conversational User Interface) -> BCI (Brain-Computer Interface)
  * API: 本质是程序员的约定
  * 新理念：自然语言连接一切（Natural Language Interface）
* 思路：大模型连接世界
  * <b>大模型两大缺陷：</b>
    * 并非知晓一切
      * 训练数据不可能什么都有。垂直、非公开数据必有欠缺
      * 不知道最新信息。大模型的训练周期很长，且更新一次耗资巨大，还有越训越傻的风险。所以 ta 不可能实时训练。
        * GPT-3.5 知识截至 2021 年 9 月
        * GPT-4-turbo 知识截至 2023 年 12 月
        * GPT-4o 知识截至 2023 年 10 月
      * 「灾难性遗忘」现象
    * 没有「真逻辑」。它表现出的逻辑、推理，是训练文本的统计规律，而不是真正的逻辑，所以有幻觉。
* FC和Agent关系：
  * 大模型的Agent能力实现了FC

* 有这类无需开发的工具，为什么还要学大模型开发技术呢？
  * 并不是所有事情都适合用对话解决
  * 它们都无法针对业务需求做极致调优
  * 它们和其它业务系统的集成不是特别方便
* Note
  * 函数与参数的描述也是一种 Prompt，需要调优
  * 函数声明是消耗 token 的。要在功能覆盖、省钱、节约上下文窗口之间找到最佳平衡
  * Function Calling 不仅可以调用读函数，也能调用写函数。但 https://platform.openai.com/docs/guides/function-calling/introduction 官方强烈建议，在写之前，一定要有真人做确认
  * 实现稳定的 FC 能力，难度挺大。需要模型推理能力强，格式控制能力强，以及有好的中间层
    * 国产大模型24年基本都支持了


### 工具调用 ID 与结果关联

`tool_use_id` 不是 Agent 领域统一的字段名，而是 Anthropic Messages API 中 `tool_result` 对此前 `tool_use.id` 的引用；采用兼容格式的框架也可能沿用它。通用的是 **tool-call correlation（工具调用与结果关联）**：标识“这是哪一次调用的结果”，而不只是“哪个工具的结果”。这也是普通 RPC 的关联思想，不是 Agent 独有概念。

典型闭环是 `模型返回调用请求 → host 执行工具 → host 带原调用 ID 回传结果 → 模型继续推理`。同一个 `get_weather` 可以同时查询北京和上海，甚至以相同参数调用两次；仅凭工具名、参数或完成先后顺序无法可靠区分调用实例。ID 负责关联，实际执行和结果交付由 runtime 负责。

以下对照于 2026-09-17 核验；每行只表示所在 API / 框架的契约，不能把字段名或必选性推广到所有 Agent。

| 协议 / 框架 | 调用侧标识 | 结果侧引用 | 边界 |
| --- | --- | --- | --- |
| [Anthropic Messages](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls#handling-results-from-client-tools) | assistant 内容块 `tool_use.id` | user 内容块 `tool_result.tool_use_id` | 结果引用的是工具调用块，不是整条 message 的 `id`；这里讨论客户端工具 |
| [OpenAI Chat Completions](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create) | assistant 的 `tool_calls[].id` | `role: "tool"` 消息的 `tool_call_id` | 一条 assistant 消息可以含多个调用，各自配对 |
| [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling#handling-function-calls) | `function_call.call_id` | `function_call_output.call_id` | 调用 item 自身还有 `id`；回传使用 `call_id`，不是 item `id` |
| [Gemini GenerateContent](https://ai.google.dev/api/generate-content#FunctionCall) | `functionCall.id` | `functionResponse.id` | schema 中 ID 可选；调用带 ID 时必须匹配返回；两侧同时保留函数 `name` |
| [Gemini Interactions](https://ai.google.dev/gemini-api/docs/function-calling) | `function_call` step 的 `id` | `function_result.call_id` | 与 GenerateContent 是不同 API 形态，不能混用字段 |
| [LangChain Core](https://github.com/langchain-ai/langchain/blob/5c1f28271295bb13034f4cf8964f74c117357d40/libs/core/langchain_core/messages/tool.py#L26-L67) | `ToolCall.id` | `ToolMessage.tool_call_id` | 框架自己的统一消息表示，不等于所有模型的 wire format；`ToolCall.id` 类型允许 `None` |
| [MCP 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic#messages) | `tools/call` JSON-RPC 请求顶层 `id` | JSON-RPC 响应顶层同一 `id` | 属于 host/client ↔ tool server 的 RPC 关联；请求方在同一 session 内不得复用请求 ID |

Anthropic 的最小示例（示意 ID；两个对象是相邻的历史消息）：

```json
[
  {
    "role": "assistant",
    "content": [
      {
        "type": "tool_use",
        "id": "toolu_example_1",
        "name": "get_weather",
        "input": {"city": "Beijing"}
      }
    ]
  },
  {
    "role": "user",
    "content": [
      {
        "type": "tool_result",
        "tool_use_id": "toolu_example_1",
        "content": "晴，25°C"
      }
    ]
  }
]
```

这里 `tool_result.tool_use_id == tool_use.id`。官方 SDK 也将前者定义为必填字符串，见 [ToolResultBlockParam](https://github.com/anthropics/anthropic-sdk-python/blob/7e5ca5c94126a6d7de159a169ff43eb9b1cac57f/src/anthropic/types/tool_result_block_param.py#L27) 与 [ToolUseBlock](https://github.com/anthropics/anthropic-sdk-python/blob/7e5ca5c94126a6d7de159a169ff43eb9b1cac57f/src/anthropic/types/tool_use_block.py#L17)。客户端工具执行失败也沿用原 ID，并设置 `is_error: true`；结果不是新的调用。Anthropic 还要求结果消息紧接调用消息、`tool_result` 块排在该 user 消息的普通文本之前，所以仅有正确 ID 并不足以保证历史合法。

容易混淆的边界：

- **调用实例 vs 工具定义**：`name` 选择工具，调用 ID 区分一次使用；它通常是模型 API 返回的 opaque string，host 应原样保留。不要依赖 `toolu_` / `call_` 前缀推导权限、工具名或全局唯一性，也不要把它塞入业务函数的 `input` / `arguments` 冒充业务参数。
- **调用 ID vs 消息 / item / stream index**：Responses 官方示例同时出现 `id: "fc_12345xyz"` 和 `call_id: "call_12345xyz"`，用途不同。流式分片的 `index` / `output_index` 用于定位、拼装当前流内的块，不能当跨轮调用标识；LangChain 的 `ToolCallChunk.index` 同样只用于合并分片。
- **模型协议 vs MCP 协议**：前者关联“模型要求的调用与 observation”，后者关联一次 `tools/call` 请求和 RPC 响应。host 可以建立映射，但规范不要求两边 ID 相同；也不是每次模型工具调用都经过 MCP。MCP 的顶层 `id` 属于 RPC envelope，不是 `CallToolResult` 的业务内容字段。
- **关联 vs 重试幂等**：ID 配对本身不保证工具只执行一次。网络超时可能发生在副作用已完成之后；沿用同一个 ID 也不自动去重。若 host 重试同一逻辑调用，应另记执行 attempt；若模型重新发起调用，则按新调用处理。跨调用是否属于同一业务操作，需要业务幂等键和持久化结果记录判断。
- **结果关联 vs 历史完整性**：并行执行可按完成顺序收集，但回填必须匹配 ID 并满足目标 API 的消息顺序契约。compaction / replay 应成组处理调用与结果，保留尚未解决的调用，避免出现孤立结果或丢失待回填调用；不要默认所有协议都只允许一个结果片段，例如 [Gemini FunctionResponse](https://ai.google.dev/api/generate-content#FunctionResponse) 的 `willContinue` 可用于 `NON_BLOCKING` 调用的持续回传。

工程建议（自有 runtime 的设计选择，不是通用标准字段）：内部使用明确的 `invocation_id`，保留 provider/API、消息范围和原始 call ID；通过 adapter 映射到各家协议。需要 MCP、重试、trace、异步任务时，分别记录 `rpc_request_id`、`attempt_id`、`trace_id/span_id`、`task_id`，不要用一个 `tool_use_id` 同时承担所有身份。缺少 provider ID 时可生成内部标识，但仍须按目标 API 实际支持的方式回填，不能擅自增加 wire 字段。

### Actions

* Plugins（失败）: 模型可以调用外部API
* Actions
  * 官方文档：https://platform.openai.com/docs/actions

![actions](./AI-Agent-Product&PE/actions.png)

```yaml
openapi: 3.1.0
info:
  title: 高德地图
  description: 获取 POI 的相关信息
  version: v1.0.0
servers:
  - url: https://restapi.amap.com/v5/place
paths:
  /text:
    get:
      description: 根据POI名称，获得POI的经纬度坐标
      operationId: get_location_coordinate
      parameters:
        - name: keywords
          in: query
          description: POI名称，必须是中文
          required: true
          schema:
            type: string
        - name: region
          in: query
          description: POI所在的区域名，必须是中文
          required: false
          schema:
            type: string
      deprecated: false
  /around:
    get:
      description: 搜索给定坐标附近的POI
      operationId: search_nearby_pois
      parameters:
        - name: keywords
          in: query
          description: 目标POI的关键字
          required: true
          schema:
            type: string
        - name: location
          in: query
          description: 中心点的经度和纬度，用逗号分隔
          required: false
          schema:
            type: string
      deprecated: false
components:
  schemas: {}
```

### OpenAI

* 完整的官方接口文档：https://platform.openai.com/docs/guides/function-calling
  * 值得一提：接口里的 `tools`，最初版本叫 `functions`。这是一个很有趣的指向
* 模型版本要求：
  * gpt-3.5-turbo-1106
  * gpt-4-1106-preview

### Json Format

* OpenAI: https://openai.com/index/introducing-structured-outputs-in-the-api/
  * 方法：
    * Constrained decoding
      * constrain our models to only tokens that would be valid according to the supplied schema, rather than all available tokens.
      * dynamically
      * context-free grammar (CFG)
        * use this list of tokens to mask the next sampling step, which effectively lowers the probability of invalid tokens to 0.
* trustcall：很不错的工具，让LLM专注增量部分的修改，提升可控性
  * https://github.com/hinthornw/trustcall

### 产品

* [App Intents](https://developer.apple.com/documentation/appintents)

* 想象空间：操作系统中枢

  * oppo，让手机真正开始「智能」：https://www.geekpark.net/news/327987

  *  对着微信说：「给我每个好友发一条情真意切的拜年消息，还要带点儿小幽默」
  * 对着富途牛牛说：「人工智能相关股票，市盈率最低的是哪几个？最近交易量如何？都有哪些机构持有？」
  * 对着京东说：「我想买一台 65 寸的电视，不要日货，价格在 5000 元左右」
  * 对着 Siri 说以上内容，Siri 调用各个 App 完成任务

* 经验：在传统与 AI 之间徘徊

  * 详细拆解业务 SOP，形成任务 flow。每个任务各个击破，当前别幻想模型一揽子解决所有问题
  * 不是所有任务都适合用大模型解决。传统方案，包括传统 AI 方案，可能更合适
  * 一定要能评估大模型的准确率（所以要先有测试集，否则别问「能不能做」）
  * 评估 bad case 的影响面
  * 大模型永远不是 100% 正确的，建立在这个假设基础上推敲产品的可行性

### Examples

* 简单例子
  * 查poi
  * 查数据库
    * 多表也支持

```python
database_schema_string = """
CREATE TABLE orders (
    id INT PRIMARY KEY NOT NULL, -- 主键，不允许为空
    customer_id INT NOT NULL, -- 客户ID，不允许为空
    product_id STR NOT NULL, -- 产品ID，不允许为空
    price DECIMAL(10,2) NOT NULL, -- 价格，不允许为空
    status INT NOT NULL, -- 订单状态，整数类型，不允许为空。0代表待支付，1代表已支付，2代表已退款
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP, -- 创建时间，默认为当前时间
    pay_time TIMESTAMP -- 支付时间，可以为空
);
"""

def get_sql_completion(messages, model="gpt-3.5-turbo"):
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0,
        tools=[{  # 摘自 OpenAI 官方示例 https://github.com/openai/openai-cookbook/blob/main/examples/How_to_call_functions_with_chat_models.ipynb
            "type": "function",
            "function": {
                "name": "ask_database",
                "description": "Use this function to answer user questions about business. \
                            Output should be a fully formed SQL query.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": f"""
                            SQL query extracting info to answer the user's question.
                            SQL should be written using this database schema:
                            {database_schema_string}
                            The query should be returned in plain text, not in JSON.
                            The query should only contain grammars supported by SQLite.
                            """,
                        }
                    },
                    "required": ["query"],
                }
            }
        }],
    )
    return response.choices[0].message
```



* [OpenAI GPTs](https://chat.openai.com/gpts/discovery)
  * 无需编程，能定制个性对话机器人的平台
  * RAG
  * 通过 actions 对接专有数据和功能
  * 内置 DALL·E 3 文生图和 Code Interpreter 能力
  * 只有 ChatGPT Plus 会员可以使用

* 字节跳动 Coze（扣子）[中国版](https://www.coze.cn/) [国际版](https://www.coze.com/)
  * 国际版可以免费使用 GPT-4o 等 OpenAI 的服务！大羊毛！
  * 中国版发展势头很猛，支持豆包、Moonshot 等国产大模型
  * 功能很强大

* [Dify](https://dify.ai/)
  * 开源，中国公司开发
  * 功能最丰富
  * 可以本地部署，支持几乎所有大模型
  * 有 GUI，也有 API

* 大模型结合数学能力
  * [《Wolfram|Alpha as the Way to Bring Computational Knowledge Superpowers to ChatGPT》](https://writings.stephenwolfram.com/2023/01/wolframalpha-as-the-way-to-bring-computational-knowledge-superpowers-to-chatgpt/)
    * the concept of [computational irreducibility](https://www.wolframscience.com/nks/chap-12--the-principle-of-computational-equivalence#sect-12-6--computational-irreducibility)

## Assistants API

### Basics

* 可操控性和易用性之间的权衡与折中：

  1. 更多技术路线选择：原生 API、GPTs 和 Assistants API
  2. GPTs 的示范，起到教育客户的作用，有助于打开市场
  3. 要更大自由度，需要用 Assistants API 开发
  4. 想极致调优，还得原生 API + RAG
  5. 国内大模型的 Assistants API，参考 [Minimax](https://www.minimaxi.com/document/guides/Assistants/operate?id=6586b8674da4834fd75906e7)
* 已有能力：

  1. 创建和管理 assistant，每个 assistant 有独立的配置
  2. **支持无限长的多轮对话**，对话历史保存在 OpenAI 的服务器上
  3. 通过自有向量数据库支持基于文件的 RAG
  4. 支持 Code Interpreter
     1. 在沙箱里编写并运行 Python 代码
     2. 自我修正代码
     3. 可传文件给 Code Interpreter
  5. 支持 Function Calling
  6. 支持在线调试的 Playground

* 承诺未来会有的能力：
  * 支持 DALL·E
  * 支持图片消息
  * 支持自定义调整 RAG 的配置项
* 收费：
  1. 按 token 收费。无论多轮对话，还是 RAG，所有都按实际消耗的 token 收费
  2. 如果对话历史过多超过大模型上下文窗口，会自动放弃最老的对话消息
  3. 文件按数据大小和存放时长收费。1 GB 向量存储 一天收费 0.10 美元
  4. Code interpreter 跑一次 $0.03

### Assistants API

```python
from openai import OpenAI

# 初始化 OpenAI 服务
client = OpenAI()

# 创建助手
assistant = client.beta.assistants.create(
    name="AGIClass Demo TempLive",
    instructions="你叫瓜瓜，你是xx课堂的智能助理。你负责回答与xx课堂有关的问题。",
    model="gpt-4o",
)

print(assistant.id)
```

* 管理thread
  * Threads 里保存的是对话历史，即 messages
  * 一个 assistant 可以有多个 thread
  * 一个 thread 可以有无限条 message
  * 一个用户与 assistant 的多轮对话历史可以维护在一个 thread 里

```python
thread = client.beta.threads.create(
    metadata={"fullname": "wang", "username": "w", message=...}
)

thread = client.beta.threads.retrieve(thread.id)

message = client.beta.threads.messages.create(
    thread_id=thread.id,  # message 必须归属于一个 thread
    role="user",          # 取值是 user 或者 assistant。但 assistant 消息会被自动加入，我们一般不需要自己构造
    content="你都能做什么？",
)
```

* thread的其它功能：
  *  `threads.modify()` 修改 thread 的 `metadata` 和 `tool_resources`
  *  `threads.delete()` 删除 thread。
  *  `threads.messages.retrieve()` 获取 message
  *  `threads.messages.update()` 更新 message 的 `metadata`
  *  `threads.messages.list()` 列出给定 thread 下的所有 messages
  * 具体文档参考：https://platform.openai.com/docs/api-reference/messages

* 开始Run
  * 用 run 把 assistant 和 thread 关联，进行对话
  * 一个 prompt 就是一次 run
  * https://platform.openai.com/docs/api-reference/runs

```python
run = client.beta.threads.runs.create_and_poll(
    thread_id=thread.id,
    assistant_id=assistant_id,
)
if run.status == 'completed':
    messages = client.beta.threads.messages.list(
        thread_id=thread.id
    )
    show_json(messages)
else:
    print(run.status)
```

![statuses](./AI-Agent-Product&PE/statuses.png)

* 流式运行

```python
from typing_extensions import override
from openai import AssistantEventHandler


class EventHandler(AssistantEventHandler):
    @override
    def on_text_created(self, text) -> None:
        """响应输出创建事件"""
        print(f"\nassistant > ", end="", flush=True)

    @override
    def on_text_delta(self, delta, snapshot):
        """响应输出生成的流片段"""
        print(delta.value, end="", flush=True)

message = client.beta.threads.messages.create(
    thread_id=thread.id,
    role="user",
    content="你说什么？",
)
with client.beta.threads.runs.stream(
    thread_id=thread.id,
    assistant_id=assistant_id,
    event_handler=EventHandler(),
) as stream:
    stream.until_done()
```

* 使用tools
  * 创建assistant时，tools=[{"type": "code_interpreter"}]
  * EventHandler的on_tool_call_created、on_tool_call_delta接口
  * Code_interpreter操作文件
    * https://platform.openai.com/docs/api-reference/files

```python
@override
def on_tool_call_delta(self, delta, snapshot):
  """响应工具调用的流片段"""
  if delta.type == 'code_interpreter':
    if delta.code_interpreter.input:
      print(delta.code_interpreter.input, end="", flush=True)
      if delta.code_interpreter.outputs:
        print(f"\n\noutput >", flush=True)
        for output in delta.code_interpreter.outputs:
          if output.type == "logs":
            print(f"\n{output.logs}", flush=True)
```

```python
# 上传文件到 OpenAI
file = client.files.create(
    file=open("mydata.csv", "rb"),
    purpose='assistants'
)

# 创建 assistant
my_assistant = client.beta.assistants.create(
    name="CodeInterpreterWithFileDemo",
    instructions="你是数据分析师，按要求分析数据。",
    model="gpt-4o",
    tools=[{"type": "code_interpreter"}],
    tool_resources={
        "code_interpreter": {
          "file_ids": [file.id]  # 为 code_interpreter 关联文件
        }
    }
)

# 创建 thread
thread = client.beta.threads.create()

# 添加新一轮的 user message
message = client.beta.threads.messages.create(
    thread_id=thread.id,
    role="user",
    content="统计csv文件中的总销售额",
)
# 使用 stream 接口并传入 EventHandler
with client.beta.threads.runs.stream(
    thread_id=thread.id,
    assistant_id=my_assistant.id,
    event_handler=EventHandler(),
) as stream:
    stream.until_done()
```

* 创建assistant时声明function
  * EventHandler的onEvent方法
  * **两个无依赖的 function 会在一次请求中一起被调用**
  * https://platform.openai.com/docs/api-reference/assistants-streaming/events

```python
@override
    def on_event(self, event):
        """
        响应 'requires_action' 事件
        """
        if event.event == 'thread.run.requires_action':
            run_id = event.data.id  # 获取 run ID
            self.handle_requires_action(event.data, run_id)

    def handle_requires_action(self, data, run_id):
        tool_outputs = []

        for tool in data.required_action.submit_tool_outputs.tool_calls:
            arguments = json.loads(tool.function.arguments)
            print(
                f"{tool.function.name}({arguments})",
                flush=True
            )
            # 运行 function
            tool_outputs.append({
                "tool_call_id": tool.id,
                "output": available_functions[tool.function.name](
                    **arguments
                )}
            )

        # 提交 function 的结果，并继续运行 run
        self.submit_tool_outputs(tool_outputs, run_id)

    def submit_tool_outputs(self, tool_outputs, run_id):
        """提交function结果，并继续流"""
        with client.beta.threads.runs.submit_tool_outputs_stream(
            thread_id=self.current_run.thread_id,
            run_id=self.current_run.id,
            tool_outputs=tool_outputs,
            event_handler=EventHandler(),
        ) as stream:
            stream.until_done()
```

* 内置的RAG功能
  * Vector store
    * Vector store: https://platform.openai.com/docs/api-reference/vector-stores
    * Vector store file: https://platform.openai.com/docs/api-reference/vector-stores-files
    * Vector store file 批量操作: https://platform.openai.com/docs/api-reference/vector-stores-file-batches
  * 创建 Assistant 时声明 RAG 能力

```python
vector_store = client.beta.vector_stores.create(
  name="MyVectorStore"
)
file = client.files.create(
  file=open("agiclass_intro.pdf", "rb"),
  purpose="assistants"
)
vector_store_file = client.beta.vector_stores.files.create(
  vector_store_id=vector_store.id,
  file_id=file.id
)

files = ['file1.pdf','file2.pdf']

file_batch = client.beta.vector_stores.file_batches.upload_and_poll(
    vector_store_id=vector_store.id,
    files=[open(filename, "rb") for filename in files]
)

assistant = client.beta.assistants.create(
  instructions="你是个问答机器人，你根据给定的知识回答用户问题。",
  model="gpt-4o",
  tools=[{"type": "file_search"}],
)
assistant = client.beta.assistants.update(
  assistant_id=assistant.id,
  tool_resources={"file_search": {"vector_store_ids": [vector_store.id]}},
)
```

* 内置RAG的实现：https://platform.openai.com/docs/assistants/tools/file-search/how-it-works，The file_search tool implements several retrieval best practices out of the box to help you extract the right data from your files and augment the model's responses. The file_search tool:
  - Rewrites user queries to optimize them for search. (面向检索的 Query 改写)
  - Breaks down complex user queries into multiple searches it can run in parallel.（复杂 Query 拆成多个，并行执行）
  - Runs both keyword and semantic searches across both assistant and thread vector stores.（关键字与向量混合检索）
  - Reranks search results to pick the most relevant ones before generating the final response.（检索后排序）
  - 默认配置：

    - Chunk size: 800 tokens
    - Chunk overlap: 400 tokens
    - Embedding model: text-embedding-3-large at 256 dimensions
    - Maximum number of chunks added to context: 20 (could be fewer)
    - 以上配置可以通过 [`chunking_strategy`](https://platform.openai.com/docs/api-reference/vector-stores-files/createFile#vector-stores-files-createfile-chunking_strategy) 参数自定义修改。

  - 承诺未来增加：
    -  Support for deterministic pre-search filtering using custom metadata.
    - Support for parsing images within documents (including images of charts, graphs, tables etc.)
    - Support for retrievals over structured file formats (like csv or jsonl).
    - Better support for summarization - the tool today is optimized for search queries.

* 多个assistants协作
  * 使用 assistant 的意义之一，是可以隔离不同角色的 instruction 和 function 能力。
  * "六顶思维帽"

```python
hats = {
    "蓝色": "思考过程的控制和组织者。你负责会议的组织、思考过程的概览和总结。"
    + "首先，整个讨论从你开场，你只陈述问题不表达观点。最后，再由你对整个讨论做简短的总结并给出最终方案。",
    "白色": "负责提供客观事实和数据。你需要关注可获得的信息、需要的信息以及如何获取那些还未获得的信息。"
    + "思考"我们有哪些数据？我们还需要哪些信息？"等问题，并提供客观答案。",
    "红色": "代表直觉、情感和直觉反应。不需要解释和辩解你的情感或直觉。"
    + "这是表达未经过滤的情绪和感受的时刻。",
    "黑色": "代表谨慎和批判性思维。你需要指出提案的弱点、风险以及为什么某些事情可能无法按计划进行。"
    + "这不是消极思考，而是为了发现潜在的问题。",
    "黄色": "代表乐观和积极性。你需要探讨提案的价值、好处和可行性。这是寻找和讨论提案中正面方面的时候。",
    "绿色": "代表创造性思维和新想法。鼓励发散思维、提出新的观点、解决方案和创意。这是打破常规和探索新可能性的时候。",
}
queue = ["蓝色", "白色", "红色", "黑色", "黄色", "绿色", "蓝色"]

from openai import OpenAI
import os
import json

from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv())

# 初始化 OpenAI 服务
client = OpenAI()

existing_assistants = {}

def create_assistant(color):
    if color in existing_assistants:
        return existing_assistants[color]
    assistant = client.beta.assistants.create(
        name=f"{color}帽子角色",
        instructions=f"我们在进行一场Six Thinking Hats讨论。按{queue}顺序。你的角色是{color}帽子。",
        model="gpt-4o",
    )
    existing_assistants[color] = assistant
    return assistant

# 创建 thread
thread = client.beta.threads.create()

topic = ""

# 添加 user message
message = client.beta.threads.messages.create(
    thread_id=thread.id,
    role="user",
    content=f"讨论话题：{topic}\n\n[开始]\n",
)

for hat in queue:
    assistant = create_assistant(hat)
    with client.beta.threads.runs.stream(
        thread_id=thread.id,
        assistant_id=assistant.id,
        event_handler=EventHandler(),
    ) as stream:
        stream.until_done()
    print()
```

* 其它：

  * 创建 thread 时立即执行：https://platform.openai.com/docs/api-reference/runs/createThreadAndRun

  * Run 的状态管理 (run steps）: https://platform.openai.com/docs/api-reference/run-steps

  * 官方Guide: https://platform.openai.com/docs/assistants/overview
  * API Reference: https://platform.openai.com/docs/api-reference/assistants

#### annotations

* openai
  * https://platform.openai.com/docs/assistants/how-it-works/message-annotations
  * https://platform.openai.com/docs/api-reference/assistants_streaming/message-delta-object

* 方舟联网回答 agent
  * https://www.volcengine.com/docs/85508/1510834

### 对话机器人

![dialog_system](./AI-Agent-Product&PE/dialog_system.png)



*





## AI 编程

本节按七个问题组织：为什么 AI 编程先成熟、产品如何选、个人如何使用、系统如何规模化、质量如何闭环、团队如何协作，以及工具如何落地。

团队层面的提效还要看[责任闭环与协作方式](#闭环全栈开发)：局部生成变快，未必缩短从问题到验收、再到用户反馈的周期。

使用和审阅 AI 产物时，还要检查[基本功与理解边界](#ai-编程中的基本功与理解边界)：能否发现问题、验证结果并给出下一轮有效反馈。

### 核心判断与能力边界

#### 为什么编程是当前最强的垂直领域

* 「编程」是**目前大模型能力最强的垂直领域**，甚至超越了对「自然语言」本身的处理能力。因为：

  - 训练数据质量高
  - 结果可衡量
  - 编程语言无二义性
  - 有[论文](https://arxiv.org/pdf/2211.09110.pdf)证明编程训练能增强模型的推理能力，所以会特别着意训练 (code-davinci002)
    - "The first model that OpenAI gave us was a Python-only model," Ziegler remembers. "Next we were delivered a JavaScript model and a multilingual model, and it turned out that the Javascript model had particular problems that the multilingual model did not. It actually came as a surprise to us that the multilingual model could perform so well. But each time, the models were just getting better and better, which was really exciting for GitHub Copilot's progress." --[Inside GitHub: Working with the LLMs behind GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/)
* 知道怎么用好 AI 编程，了解它的能力边界、使用场景，就能类比出在其他领域 AI 怎么落地，能力上限在哪
* 趋势：
  * [Atom Capital: 1000x 的超级码农--AI 编程的机会和未来](https://mp.weixin.qq.com/s/IE1P-USAJDlbPcssJltNnw)

#### AI 编程中的基本功与理解边界

> 来源：胡渊鸣[《$1 亿美金 ARR，我的 48 条反思》](https://mp.weixin.qq.com/s/MjVgIG3SwLsNP7qJ_L4aBw)第 16–23 条；完整创业与管理框架见[非技术知识](./非技术知识.md#meshy-的创业与管理反思)。

* **工具投入与基本功同时保留**：作者描述团队大量使用 AI，面试仍看重独立编程和清晰的问题求解。生成能力越强，使用者越需要判断产物、发现似是而非的结论；这是作者的实践观察，本次未核验其面试统计。
* **审阅看可理解、可验证与可推进**：形式完整的报告仍可能缺少清晰思路。检验使用者能否解释关键判断、检查结果、发现失败并提出下一轮有效反馈；作者认为今天的生产代码仍需人理解 AI 做了什么，也保留了未来理解需求会变化的可能。
* **自动验证与未来角色分开讨论**：作者看好软件中可闭环、可核查结果的任务，并预测 AI 将改变数学研究与解释的分工。这是其前景判断；文中提到的数学进展、AGI 判断及外部文章未在本次独立核验。“咨询利益无关者”也不能自动推出 AI 服务没有立场或偏差。

#### 核心思维转变（2026年2月）

&gt; 来源：https://www.zhihu.com/question/1999136031413384196/answer/2009032881960424982

随着模型产出质量、自主性的提升，AI coding 对我们整体工作方式的变革已不仅仅是线性提升。

**关键理念：**
- **顶级模型优先**：直接使用顶级的模型和产品是最节约时间 &amp; 金钱的。虽然弱一些的模型能在 80% 任务上做得跟顶尖模型差不多，但我们仍然需要花 100% 的时间去判断它的工作产出，付出额外的时间去 debug 和调整。
- **复利工程**：所有 agent 都在工作时，可以想想复利工程，想想怎么让 agent 自我闭环的程度进一步提升。审视每次需要人肉提供 context 的环节，逐渐优化提供给 agent 的 tools/skills。
- **视角转向 SDLC 全流程**：看能否由 agent 来 100% 闭环软件开发生命周期的各个环节。

#### 判断力是 AI 使用效果的上限

* AI 祖师爷阿兰·图灵 1947 年在[伦敦数学学会的演讲](https://www.vordenker.de/downloads/turing-vorlesung.pdf)上说过：

  * > ...if a machine is expected to be infallible, it cannot also be intelligent.

  * --> 使用者的判断力，决定了 AI 能力的上限。 就像团队领导，是团队的上限一样。

* AI 能力定律：AI 能力的上限，是使用者的判断力

  * $$AI 能力 = \min(\text{AI 能力}, \text{使用者判断力})$$
  * AI 提效定律：AI 提升的效率，与使用者的判断力成正比，与生产力成反比

#### Generation is Cheap：Spec 变成稀缺输入

&gt; 来源：https://www.zhihu.com/question/1999136031413384196/answer/2009032881960424982

**Spec 与代码 Token 比例关系**

- **比例**：spec 和代码 token 的比例关系大致为 1:5
- **示例**：500 行代码大致对应 5000 token

实现变便宜后，贡献的稀缺输入还包括**验证证据与使用中形成的判断**。同一 idea 的一次生成结果，与经过长期使用、benchmark 和边界修正的实现，不能视为等价；贡献接口应考虑维护者与贡献者的总处理成本。见 [prompt request 与 PR 的讨论](./Software-开源项目成功之道.md#agent-时代的贡献接口意图实现与验证我的拓展)。

#### 人审目标与循环验证

实现和文档生成变便宜后，人的审阅时间仍然有限。工业聚认为，把粗糙需求扩写成大量 spec、task、todo、PRD 和设计稿，再逐份交给人审核，会增加中间对齐成本。他主张让 Agent 在执行中维护这些细节，人重点审核较简洁的目标，并用可体验、可验证的交付物持续修正方向。[目标对齐原帖](https://x.com/guyingjie129/status/2118745908401836498)

原帖给出的交互是先聊原始意图，让 Agent 吸收上下文后设置目标，再由人审核目标是否符合预期。若不符，取消后重新沟通。这里可复用的设计是将人需要判断的内容压到结果、范围和关键约束，把执行细节留给循环内的规划。复杂依赖与验收条件仍需持久保存，便于恢复、追溯和检查遗漏。后一句是本文的工程补充。

目标审阅与结果验收承担不同责任。前者确认追求什么、必须守住什么，后者确认产物是否真的达到条件。可用简短目标配合少量代表性场景，循环执行实现、观察、测试和修复。反馈进入下一轮时，应保留新增约束和已发现反例，避免每次重写目标时遗失先前要求。跨端场景尤其要验收业务行为，见[共享业务逻辑与 SDUI](./Software-Engineering.md#跨端业务一致性与服务端驱动-ui)。

另一篇帖子将“循环工程”与事前正确性保障作比较。作者主张先围绕上线标准迭代，再由真实用户和商业反馈检验价值，将数学证明级别的投入放在经过市场验证的软件上。这是其产品开发取舍，原帖未给出比较实验。[循环工程原帖](https://x.com/guyingjie129/status/2118749406132658675)

本文的取舍是按错误后果分配保障投入。权限、数据完整性和资金等关键不变量，应在构造、类型或提交检查中尽早约束。需求探索与交互体验则持续接受原型和用户反馈。形式化方法依赖明确规格，循环验证依赖有效反馈，两者各有建立与维护成本。是否增加证明、测试或审阅，应结合风险、反馈质量与返工成本判断。

2026-11-08 已读上述两篇主帖全文文字。目标示例的两张配图仅获得局部画面，未据此记录具体界面操作。被引 frontier lab 开发流程仅是转述预览，未独立核验。

### 产品形态与选型

#### 产品地图

- [Cursor](https://www.cursor.com/)（2026-08 被 SpaceX 以 600 亿美元收购、并入 SpaceXAI；详见「头部 AI 产品与公司」Cursor 小节）
- [Windsurf](https://codeium.com/windsurf)
- [InsCode](https://inscode.csdn.net/)
- [marscode](https://www.marscode.cn/)
- Copilot

#### Coding Agent 产品推荐（2026年2月）

&gt; 来源：https://www.zhihu.com/question/1999136031413384196/answer/2009032881960424982

**核心推荐**

1. **Codex + gpt-5.3-codex 模型**
   - 超强的 code review 和 debug 能力
   - 复杂任务遵循能力令人印象深刻
2. **Claude Code + opus 4.6 模型**
   - 沟通比较主动，一流的 pair coding 体验
   - 写 prompt 能力优于其它模型
3. **Cursor**
   - 主要劣势是 token 价格比较贵
   - 策略上会比较保守地使用 context，导致天花板相对比较低

**可关注产品**

- **OpenCode**：尤其是需要用一些新模型如 DeepSeek-v3.2、GLM-5、Kimi-K2.5 做尝试时。可玩性很高，可以用不同模型的 sub agent 来完成不同类型任务，也支持使用各家 coding plan 订阅，还附带了个简易的网页端。
- **Antigravity**：想利用 Gemini 强大的多模态理解能力，自带了浏览器操作能力，做前端开发可能尤其适合。此外它设计的 agent manager 个人也很喜欢。

**模型厂商优势**

模型厂商 20 美元的订阅费，能提供超过 100 美元的 token 用量。这一点往往是 Cursor 等第三方厂商无法比拟的。

2026-06 补充：SemiAnalysis 对 ChatGPT/Codex 与 Claude 订阅的压测显示，模型厂商订阅优势本质是“容量交叉补贴 + 限流分层”，不是传统 SaaS 毛利。按 API 标价 75% gross margin 假设，重度 long-horizon coding 用户可能让 $200 plan 进入负毛利；详见 [非技术知识 - 大模型产品的成本结构](./非技术知识.md#大模型产品的成本结构从软件经济到制造业经济)。

#### Codex vs. Claude Code：顶尖产品对比

这两个顶尖产品之间的对比一直是个热门话题。

**Codex**

- **形态**：一开始的形态是 web 端的异步工作 agent
- **调教方向**：端到端、高质量地完成任务
- **特点**：
  - 比较少主动与用户沟通
  - 会花大量时间做探索和思考，构建完整的 context
  - 指令遵循度高，干活不容易有疏漏，质量很高
  - 很早做了 code review 功能，这方面的能力也显著强于其它产品
- **缺点**：
  - 产品本身容易有小 bug
  - 功能丰富程度相对低
  - 写 prompt 明显不如 opus

**Claude Code**

- **形态**：cli 工具
- **调教方向**：更看重持续的交互体验
- **特点**：
  - 模型会经常主动与用户沟通确认
  - 很多任务容易中途停下来
  - 第一次的输出质量远不如 Codex，经常遗漏或者干脆放了个空实现，需要多次交互补齐
  - 工具整体的功能比较丰富，比如 hooks、sub agent、skills、tasks 等都是第一时间实现和支持，可玩性比较高

**效率对比**

- 从效率角度来说，个人更倾向于 Codex，可以用异步多任务方式开发：
  - 单个任务工作时间更长，减少人的 context switch
  - 任务完成质量更高，大大减少了后续沟通和修改
- Claude Code 的工作方式要么在 session 中持续工作、调整，要么就要面临高频 context switch，总体提效反而不高
- 如果是简单的小修改，用 Claude Code 或者 Cursor 中直接选中代码 cmd + L 都是不错的快速解决方案

**产品比较方式**

同一个代码项目，采用相同的 AGENTS.md 文件，使用同样的 prompt 来做某个开发任务：
1. 两个 agent 完成后，分别创建 pull request
2. 由两个 agent 分别 review 对比两个 pull request，让它们选择更好的那个
3. 用这种方法测试下来，在 Python 项目中，Codex 相比 Claude Code 的胜率大概接近 80%



#### Codex 2026-05：从 coding assistant 到长期工作平台

> 来源：[新智元微信文章](https://mp.weixin.qq.com/s/LZqKC7Kp1KRVtnKYEXst7g)，并用 OpenAI 官方 Codex docs 交叉核验：[Appshots](https://developers.openai.com/codex/appshots)、[Computer Use](https://developers.openai.com/codex/use-cases/use-your-computer-with-codex)、[/goal](https://developers.openai.com/codex/use-cases/follow-goals)、[Automations](https://developers.openai.com/codex/app/automations)。

这次 Codex 更新的核心不是“又多了几个快捷功能”，而是把 Codex 推向三个方向：

1. **screen context 进入工作流**：Appshots 可以把 Mac 前台窗口作为 Codex thread 附件，并读取窗口可用文本，包括可见文本和应用暴露的部分非可见区域文本。它让 context 输入从“用户手动描述 / 复制粘贴”变成“当前工作状态直接进入 thread”。
2. **long-running objective 正式产品化**：`/goal` 让 Codex 围绕一个有明确停止条件和验证闭环的目标跨多轮持续工作，适合迁移、重构、实验、原型和长任务，不适合松散 backlog。
3. **Computer Use 把本地 GUI 纳入 agent runtime**：Codex 可以在 macOS 上看见并操作桌面应用，适合跨窗口、跨浏览器、GUI-only bug 复现、设置修改和本地资料读取。但这也意味着权限、敏感信息和状态副作用都要更谨慎管理。

产品判断：Codex 正在从“聊天式代码助手”转向“本地工作台 agent”。它的关键能力不只是写代码，而是把屏幕上下文、长期目标、Computer Use、Automations、Skills / Plugins 串成一个可持续运行的工作系统。

对个人工作流的启发：

- Appshots 适合减少“给 agent 补上下文”的手工成本，但遇到敏感页面、会议、聊天、公司内部文档时要谨慎。
- `/goal` 最适合配合明确验收标准使用：目标、边界、验证命令、停止条件、进度日志都要写清楚。
- Computer Use 的价值在于补 CLI / API 不能覆盖的 GUI 环节，但应优先用于 scope 小、可回滚、可检查的任务。
- Automations 适合做 thread heartbeat 或独立后台任务；和 skill 配合时，关键是把任务描述、报告条件、停止条件写得足够 durable。

#### Codex 产品工作形态：taste、dogfooding 与模型时机

> 来源：[Founder Park 微信文章](https://mp.weixin.qq.com/s/wJrUsBSs0owDascwDZBd-w)，2026-07-02，已读正文；原访谈：[Lenny's Newsletter: OpenAI Codex lead on the new shape of product work](https://www.lennysnewsletter.com/p/openai-codex-lead-on-the-new-shape)，[podcast transcript](https://podscripts.co/podcasts/lennys-podcast-product-career-growth/openai-codex-lead-on-the-new-shape-of-product-work-andrew-ambrosino)。补充参考：[Justin M. Berg - The primal mark](https://justinmberg.com/research-pathdependence/)、[Linear](https://linear.app)、[LogRocket - Linear design](https://blog.logrocket.com/ux-design/linear-design/)、[Frontend Horse - The Linear Look](https://frontend.horse/articles/the-linear-look/)。

这篇访谈的核心不是“PM 会不会消失”，而是 **AI 把实现成本降到很低之后，产品流程被倒置了**。过去实现昂贵，所以先调研、PRD、设计、原型，再进入工程；现在一个可运行、看起来像上线版的原型很便宜，真正稀缺的变成：该不该做、做到什么形态、什么时候做、用什么媒介表达、怎么从 90 个候选里折叠出正确方向。

几个可复用判断：

1. **Primal mark：原型也是第一笔**
   - `primal mark` 来自 Justin M. Berg 的创造力研究，指创意生成中最开始的那一点内容，它会锚定后续方向。熟悉的第一笔更容易产生有用但不新颖的方案；新颖的第一笔更容易产生新颖但不够有用的方案；更好的路径是先从新颖处开始，再注入熟悉元素提高可用性。
   - AI 时代的危险是：探索阶段的原型已经能做得像上线产品，团队容易被视觉完成度锚定，以为它已经过了产品、设计、商业和用户验证。正确做法是把 **artifact fidelity** 和 **decision maturity** 分开标注：原型可以很精致，但仍可能只是早期探索。

2. **“去年每个新网站都在抄 Linear”**
   - 这里说的网站是 [Linear](https://linear.app)：面向现代软件团队的产品开发 / issue / roadmap / AI agent 工作流工具。Andrew 的意思不是 Linear 设计不好，而是如果模型每次都输出 Linear 风格，说明它只学会了当下中位数审美，还没有真正的设计判断。
   - Linear 风格大致是：暗色背景、强对比排版、极细边框、产品截图而非人物照片、bento grid、网格纹理、微妙渐变 / glow / glassmorphism、少量 CTA、单向滚动、信息线性展开。LogRocket 把它总结为顺序清晰、认知负担低、低噪声、高可读的 SaaS aesthetic；Frontend Horse 则从暗色、彩色模糊光、bento、细线、电路线、网格背景、边框高光等视觉材料拆解。
   - 可偷的是原则，不是皮肤：Linear 的设计之所以成立，是因为它和产品价值一致，即速度、秩序、低噪声、工作流推进。如果一个产品没有这种内核，只复制暗色、渐变和细线，最后只会变成“更高级的同质化模板”。
   - Linear 这家公司本身（创始人、Linear Method、2026 agent 转向）的整理见 [Software-Engineering.md](./Software-Engineering.md)「Linear：给特定人做工具的公司样本」小节。

3. **产品的 baby 版本**
   - `baby Cursor / baby Codex` 指一个大幅简化的代码库，能模拟正式产品的关键交互，但足够轻，适合设计师和 PM 快速 vibe code 交互方案。
   - 它不是玩具 demo，而是新的设计媒介：把交互探索放进可运行软件里，同时避开生产代码复杂度。关键仍是阶段意识：baby 版本用于探索“侧边栏是否该这样动”“面板是否该这样出现”，不是证明需求已经成立。

4. **无限 tokens 时代，稀缺的是 taste**
   - 最有价值的人不只是会写代码，而是能从想法到完成全程推动，并且有品味判断“这个很棒”。taste 不只是审美，还包括系统位置、方向判断、表达方式、交互语义和抽象能力。
   - 当 tokens、原型和文档都近乎无限，组织最怕的不是做不出来，而是制造大量垃圾内容、垃圾原型、垃圾功能请求。此时产品人的价值从“催产出”转向“滤噪声、折叠方向、定义边界、守住质量”。

5. **Dogfooding 是不舒服的产品塑形机制**
   - Codex 应用被 dogfooding 循环塑造：团队刻意尽可能多地在 Codex 里完成自己的工作，即使它暂时不是最好的工具。更极端的是，有时不直接优化内部流程，而是逼产品变好，让产品最终能支撑这些流程。
   - 这种 dogfooding 的价值不在“吃苦”，而在把真实工作流痛点变成产品 primitive：日报、状态跟踪、浏览器使用、Computer Use、memory、automation、connector 边界，都是先从个人系统里长出来，再判断哪些应该变成一级体验。

6. **同一个东西可能要发布六次，直到模型能力追上**
   - AI 产品的可行性不只取决于功能形态，还取决于当前模型是否足够聪明。Codex web 的“给任务 -> agent 去做 -> 回来给结果”形态并不荒谬，只是当时模型不够好；Claude Code 更本地、更诚实、更会停下来问人，因此更匹配当时能力边界。
   - 规划上应保留一个 `parking lot`：把感兴趣方向做成原型，判断“现在是否可行”；暂时不行的不要永久杀死，等模型能力跃迁后重新拿出来试。越近的计划越具体，越远的计划越模糊，否则就是虚假精度。

7. **探索和打磨不能全压给同一个机制**
   - 一个团队很难同时持续颠覆自己，又长期专注质量、性能、细节和一致性。AI 产品更需要双系统：一边是自下而上的探索文化，允许新形态颠覆既有产品；一边是主线产品的 polish、可靠性、质量门禁。
   - 组织设计上，不能只说“每个人都是 builder”。角色边界可以变软，但产品、工程、设计、研究仍是有最佳实践的专业。更合理的形态是角色重叠增加，但每个人仍在某个能力分布上形成深度。

8. **Codex 的愿景：工作大本营，而不是一个更大的矩形**
   - Codex 的方向不是把所有事情塞进一个屏幕矩形里，而是成为开始工作、结束工作、管理自动化流程的大本营。它可以调用专业工具：Excel 仍负责财务模型，Premiere Pro 仍负责视频编辑，Notion / Linear / Salesforce 仍负责各自专业对象；Codex 负责协调、自动化、连接和复盘。
   - 这解释了应用内浏览器、Chrome 扩展、Computer Use、connector 的共同方向：未来很多 SaaS 不是由人打开网页逐页操作，而是由 agent 在 Codex 里“由内而外”地调用。难点是边界设计：什么时候用 connector，什么时候用内置浏览器，什么时候接管 Chrome，什么时候退到 Computer Use。

9. **工程实践：会写代码不稀缺，会删代码和拒绝功能更稀缺**
   - 当 AI 写代码比例接近 100%，指标不再是“AI 写了多少”，而是代码是在监督下还是无人监督下写的。当前模型天然倾向增加复杂度，所以 autonomous development 的关键短板是让模型学会删代码、降复杂度、合并重复抽象。
   - 同样地，feature request 也需要 harness：判断哪些值得做、哪些应该忽略、哪些应该合并后重新定义。产品型 agent 的评估不能只看“能否实现请求”，还要看是否能维护抽象边界、降低系统复杂度、拒绝错误方向。

对 Agent Harness / OpenClaw 的直接启发：

- `feature_request_triage_v0` 应区分 `do / ignore / merge / reframe / park_until_model_capability`，而不是把每个请求都转成任务。
- `prototype_maturity_v0` 应同时记录 `fidelity` 和 `decision_maturity`，避免高保真原型伪装成已验证方向。
- `dogfood_loop_v0` 应把个人工作流痛点沉淀成 candidate primitive，再通过复用率、失败模式、人工介入点判断是否产品化。
- `code_cleanup_agent_v0` 的目标不是“继续改进”，而是删除 dead code、合并重复抽象、降低状态数、保留回归测试和证据链。
- `model_capability_gate_v0` 应允许一个 feature 现在暂停、未来重试；失败不只归因于产品形态，也可能归因于模型能力窗口未到。

### 使用方法与个人工作流

#### Agent Skills

Agent Skills 是可扩展 AI 助手能力的模块化技能包，补充特定领域知识、标准化工作流与工具能力。参考：[研发场景十大热门 Skill 推荐](https://docs.trae.cn/ide/top-10-recommended-skills-for-development-scenarios)

* 前端设计

  - **名称**：frontend-design

  - **作者**：Anthropic

  - **地址**：https://github.com/anthropics/skills/tree/main/skills/frontend-design

  - **简介**：创建具有独特性和高设计品质的生产级别前端界面，注重排版、色彩、动效、空间布局等细节。

* 前端开发

  - **名称**：cache-components

  - **作者**：vercel

  - **地址**：https://github.com/vercel/next.js/tree/canary/.claude-plugin/plugins/cache-components/skills/cache-components

  - **简介**：集成 Next.js 的 Partial Prerendering (PPR) 和缓存组件最佳实践。

* 全栈开发

  - **名称**：fullstack-developer

  - **作者**：Shubhamsaboo

  - **地址**：https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/awesome_agent_skills/fullstack-developer

  - **简介**：精通现代 Web 开发技术的全栈专家，专注于 JavaScript/TypeScript、React (Next.js)、Node.js 等。

* 代码审查（通用）

  - **名称**：code-reviewer

  - **作者**：google-gemini

  - **地址**：https://github.com/google-gemini/gemini-cli/tree/main/.gemini/skills/code-reviewer

  - **简介**：引导 AI 开展专业全面的代码审查，支持审查本地代码改动和远程 PR，从正确性、可维护性、安全性等维度分析。

* CI/CD：PR 创建

  - **名称**：pr-creator

  - **作者**：google-gemini

  - **地址**：https://github.com/google-gemini/gemini-cli/tree/main/.gemini/skills/pr-creator

  - **简介**：引导并自动化创建高质量、符合规范的 PR，标准化工作流程。

* Linting 和格式错误修复

  - **名称**：fix

  - **作者**：facebook

  - **地址**：https://github.com/facebook/react/tree/main/.claude/skills/fix

  - **简介**：自动化修复代码格式并检查 linting 错误，确保代码符合项目规范。

* 查找 Skill

  - **名称**：find-skills

  - **作者**：vercel

  - **地址**：https://github.com/vercel-labs/skills/tree/main/skills/find-skills

  - **简介**：帮助发现并安装 Agent Skill，依托 skills CLI 从开放生态中搜索、安装与管理技能包。

#### 胡渊鸣 AI 编程实战

参考文章：

- [胡渊鸣 | 我给 10 个 Claude Code 打工](https://mp.weixin.qq.com/s/9qPD3gXj3HLmrKC64Q6fbQ)
- [参加Claude Code一岁生日party的一些收获](http://xhslink.com/o/5N0siTsgJA0)（2026-02-22 整理）

**Claude Code 一岁生日 party 收获**（来源：http://xhslink.com/o/5N0siTsgJA0）：

- 创业者都说现在用了 Claude Code 之后团队人数明显比以前更少，很多不超过 10 个人
- 大家现在都喜欢招 AI native 的人，如何定义一个 AI native 的人？是 tinkerer，喜欢折腾 side project，学习和适应能力强
- Technical 和 non-technical 的人之间的边界正在变得模糊，更关键的是是否 AI-native
- Hackathon 的获奖者很多都不是程序员，第一名是个律师，第三名是个医生
- Claude Code 团队表示，他们没有想到这么多人会使用一个基于 Terminal 的产品，之前以为 terminal 早就会被淘汰了
- Claude Code 一开始是 Boris 的一个 side project，完全没有想到会这么成功。让我想到 OpenClaw 的创始人 Peter 最近一个访谈里说的，主持人问"这么多人在做 agent，为什么你的成功了？"Peter 说"It's hard to compete against someone who's just there to have fun."
- Boris 建议大家在使用的时候尽量都用最好的模型、开 maximum effort。虽然这样听起来更贵，但是实际情况是模型更大概率会用更少的轮次解决你的问题，最后算下来可能反倒是节省 token 的
- 组织者让现场的观众举手示意自己在哪些环境里用 Claude Code，绝大部分人是在 Terminal 里用。有趣的是，在移动端用 Claude Code 的人数比在 IDE 里用的人数要更多
- 给开发者/创业者的建议：去围绕模型 6 个月之后的能力做产品，而不是围绕模型今天的能力做产品。产品功能应该现在是"barely works"

**作者背景**：

- 胡渊鸣（Ethan Hu），清华姚班 2017 届，MIT 计算机图形学博士
- Taichi 编程语言创始人（28K GitHub stars，SIGGRAPH 最佳博士论文提名）
- Meshy AI 创始人（全球 3D AI 领域市场份额第一，$30M ARR，月增长 30%）

**提高 Agentic Coding 吞吐量的 10 个阶段**：

1. **从 Cursor Agent 到 Claude Code**
   - Cursor Agent 配合 4090 GPU，3 小时完成 GPU DSL 设计（100 倍产出提升）
   - 切换到 Claude Code，通过 ssh 在 iPhone 上访问，实现 24 小时可派活

2. **找个 Container**
   - 使用 `--dangerously-skip-permissions` 减少权限询问，一次 prompt 可干 5 分钟
   - 记得写自动备份功能

3. **Ralph Loop，让 Claude Code 不停地干活**
   - 从任务列表中每次拿一个活干，直到列表为空
   - 写一个 Claude Code 启动器，每个活干完自动启动新的

4. **用 Git worktree 实现并行化**
   - 每个 worktree 里面开一个独立的 Claude Code
   - 5 个 Claude Code 可实现 Git 上 1 分钟一个 commit

5. **用好 CLAUDE.md 和 PROGRESS.md，让 AI 长记性**
   - CLAUDE.md：不适合经常修改
   - PROGRESS.md：让 AI 沉淀经验教训，同样错误下次不要再犯

6. **干掉 ssh，直接把开发界面变成手机端网页**
   - 写一个 Claude Code web manager
   - 使用 `claude -p [prompt] --dangerously-skip-permissions` 做成非交互式组件

7. **有效地用 Claude Code 编写管理 Claude Code 的程序**
   - 使用 `--output-format stream-json --verbose` 让 manager 通过 json log 发现问题
   - 给 AI 提供闭环环境，让它能写代码/运行/检查/调试
   - 成功率从 20% 提升到 95%

8. **自然语言编程**
   - 给各个输入框加上语音识别 API
   - 走在马路上都可以 vibe coding

9. **给开发中心添加 Plan Mode**
   - 封装 Claude Code 的 Plan mode
   - 同时 kick off 大量 Plan 任务然后统一 review

10. **坚持不去看除了 CLAUDE.md 以外的代码**
    - 杜绝对 AI 的 micromanagement（微管理）
    - Context, not control
    - 研究：更好的提问，更清楚地描述需求
    - 目标：如何给 AI 打工才能让 AI 工作效率更高

**核心洞见**：

- 软件开发成本趋近于零，标准化软件逐渐失去意义
- 产品经理和软件工程师的工作会被重新定义
- AI 比人更理性、直接，沟通效率更高
- 管 AI 比管人更能提高领导力，反馈速度提升 100 倍

#### Ralph Loop

Ralph Loop 是让 AI 持续工作的循环机制。

2026-07 补充：Humanize / RLCR 可以看作 Ralph Loop 的工程化版本。它不是只让 Claude Code 任务做完后自动重启，而是在每轮退出前加入 plan understanding、round summary、goal tracker、Codex summary review、`codex review --base` 和 BitLesson 过程记忆；详见 [AI-Agent-Engineering.md - Humanize](./AI-Agent-Engineering.md#humanize用-codex-review-把-ralph-loop-变成工程闭环)。

* 核心思想：
  * 维护一个任务列表
  * AI 从列表中逐个取出任务执行
  * 任务完成后自动启动下一个
  * 形成持续工作的闭环

* 实现方式：
  * 编写 AI 启动器脚本
  * 管理任务队列
  * 监控执行状态
  * 自动重试失败任务

#### AI 沟通特点

与 AI 沟通的特点和最佳实践。

* AI 的优势：
  * 理性、直接，没有情绪干扰
  * 沟通效率高，不需要客套
  * 可以处理大量信息
  * 反馈速度快

* 沟通技巧：
  * 清晰、具体地描述需求
  * 提供足够的上下文
  * 明确目标和约束条件
  * 接受 AI 的直接反馈方式

* 如何恰当催促用户完成任务：
  * 明确提醒：清晰告知用户当前待办事项和进度状态
  * 提供支持：主动询问是否需要帮助解决障碍
  * 降低门槛：把大任务拆解成可立即执行的小步骤
  * 等待响应：不要过度打扰，给用户留出决策和行动空间
  * 状态可视：及时更新任务状态，让用户清楚知道进度

#### Claude Code 硬核指南

> 来源：https://github.com/affaan-m/everything-claude-code（Anthropic Hackathon Winner）
> 小红书文章：https://www.xiaohongshu.com/explore/69086a080000000005001e09

**核心概览**

* **50K+ stars** | **6K+ forks** | **30 contributors** | **6 languages supported**
* 生产级代理、技能、钩子、命令、规则和MCP配置，经过10+个月构建真实产品的密集日常使用而演化

**核心组件**

1. **Skills 和 Commands**
   * Skills：`~/.claude/skills/` - 更广泛的工作流定义
   * Commands：`~/.claude/commands/` - 快速可执行的提示（通过斜杠命令执行）
   * 示例：`/refactor-clean`（清理死代码）、`/tdd`、`/e2e`、`/test-coverage`

2. **Hooks（触发式自动化）**
   * 基于特定事件触发的自动化
   * **Hook类型：**
     - PreToolUse：工具执行前（验证、提醒）
     - PostToolUse：工具完成后（格式化、反馈循环）
     - UserPromptSubmit：发送消息时
     - Stop：Claude完成响应时
     - PreCompact：上下文压缩前
     - Notification：权限请求
   * 示例：长时间运行命令前的tmux提醒

3. **Subagents（子代理）**
   * 主Claude可以委派任务给有限范围的子代理
   * 可以在后台或前台运行，为主代理释放上下文
   * 示例：planner.md（功能实现规划）、architect.md（系统设计决策）、tdd-guide.md（测试驱动开发）、code-reviewer.md（质量/安全审查）

4. **Rules 和 Memory**
   * `.rules` 文件夹包含Claude应始终遵循的最佳实践
   * 两种方式：
     - 单个CLAUDE.md：所有内容在一个文件中（用户或项目级别）
     - Rules文件夹：按关注点分组的模块化.md文件
   * 示例：security.md（无硬编码密钥、验证输入）、coding-style.md（不变性、文件组织）、testing.md（TDD工作流、80%覆盖率）

5. **MCPs（模型上下文协议）**
   * 直接连接Claude到外部服务
   * 不是API的替代品 - 而是围绕它们的提示驱动包装器
   * **关键：上下文窗口管理**
     - 对MCPs要挑剔
     - 在用户配置中保留所有MCPs，但**禁用所有未使用的**
     - 经验法则：配置中有20-30个MCPs，但保持启用的少于10个/活动工具少于80个

**六大核心主题**

| 主题 | 内容 |
|-------|------|
| Token优化 | 模型选择、系统提示精简、后台进程 |
| 内存持久化 | 自动跨会话保存/加载上下文的钩子 |
| 持续学习 | 从会话中自动提取模式到可重用的技能 |
| 验证循环 | 检查点 vs 持续评估、评分器类型、pass@k指标 |
| 并行化 | Git worktrees、级联方法、何时扩展实例 |
| 子代理编排 | 上下文问题、迭代检索模式 |

**Claude Code的设计理念**

* Claude Code的同学提到过，他们不会对代码库做Embedding或索引，而是直接提供工具，用工具来做代码搜索
* Skills自动激活系统：让Claude真正用上你写的技能文档
* Dev Docs工作流：防止Claude失去上下文，忘记自己在干什么
* PM2+Hooks零错误机制：不让任何TypeScript错误溜走
* 专业化Agents军团：代码审查、调试、规划全自动化

#### Claude Code 工作流：让 Agent 自带验证闭环

> 来源：[How I use Claude Code (+ my best tips)](https://www.youtube.com/watch?v=8lF7HmQ_RgY)，补充阅读：[TL;DL transcript/summary](https://tldl-pod.com/episode/1769051199_1000747059706)。本条基于视频元信息与 transcript/summary 整理，未完整观看原视频。

这篇材料最有价值的不是某个单点技巧，而是把 AI coding 的核心从“写更长 prompt”拉回到工程系统：**把任务拆成可机械验证的小动作，并给 agent 自己获取反馈的闭环**。

核心做法：

- **优先交给 AI 重复、机械、容易验证的任务**：越能通过测试、日志、截图、console、lint、benchmark 自动判断的任务，越适合交给 coding agent。
- **如果不能给 agent 反馈闭环，人就会被迫成为反馈闭环**：agent 应该能自己运行测试、看截图、读日志、检查控制台、复现实验，而不是每一步都等人告诉它“对/错”。
- **选择机器容易测试的技术栈**：能被 Playwright、单测、类型检查、日志和可观测性覆盖的系统，更适合 agentic coding；难验证的 UI/业务口径会显著增加人的 review 成本。
- **MCP/工具的价值在于暴露 inspection surface**：浏览器、accessibility tree、Playwright screenshot、structured reasoning、文档检索等工具，本质是让 agent 能观察环境和校验结果，而不是单纯堆工具数量。
- **用 git worktree 和多 Claude 实例并行，但必须配验证层**：多 agent 并行能提高吞吐，但要靠 PR review、CodeRabbit、第二模型审查、测试和架构约束控制质量。
- **架构要适合 agent 接手**：避免巨大文件和隐式耦合，把系统拆成更小模块和清晰边界，让 agent 输出更容易局部验证、局部回滚。

对 Agent Harness / OpenViking / 个人记忆系统的启发：

- benchmark 不应只记录“任务是否完成”，还应记录 agent 是否拿到了足够的反馈工件：测试结果、日志、截图、trace、DB diff、tool transcript。
- memory / skill 不应只存“成功经验”，还要存它依赖的验证条件：这条经验是在什么任务、什么工具状态、什么观察信号下成立的。
- long-running coding agent 的关键不是无限循环，而是每个 task 都有独立 session、独立 workspace、明确验收信号和可回放 trace。
- 多 agent / subagent 是否有价值，取决于任务能否拆成低耦合、可验证、可合并的单元；否则并行只会放大 review 和回归成本。

### 技术基础与规模化执行

#### 代码检索：工具搜索与 Embedding

* Claude Code  的同学提到过，他们不会对代码库做 Embedding 或索引，而是直接提供工具，用工具来做代码搜索
* **代码 Embedding 被低估**

#### GitHub Copilot：产品演进与补全原理

**产品演进与使用经验**

* [Inside GitHub: Working with the LLMs behind GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/)
  * Prompt crafting
    * pulled similar texts in from the user's neighboring editor tabs
    * filename的小技巧![A diagram of the file path improvement ](https://github.blog/wp-content/uploads/2023/05/copilot-llms-2.png?w=844&resize=844%2C504)

* [How to build an enterprise LLM application: Lessons from GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/)。这篇文章描述了 GitHub Copilot 的产品打造哲学

* 使用技巧 https://github.blog/2024-01-22-10-unexpected-ways-to-use-github-copilot/：
  * 代码有了，再写注释，更省力
  * 改写当前代码，可另起一块新写，AI 补全得更准，完成后再删旧代码
  *  `Cmd/Ctrl + →` 只接受一个 token
  * 如果有旧代码希望被参考，就把代码文件在新 tab 页里打开
  * 有命令行版本
* [Copilot Extension](https://github.blog/2024-05-21-introducing-github-copilot-extensions/)：把 Copilot Chat 扩展成一套多 agent 的系统
  *  每个 extension 专注做自己最擅长的事情，并自带用户的数据
  * 在 Copilot Chat 中，通过 @ 的动作把 agent 串联，就像一场专家会诊
  * 可以开发自己的 private extension
  * 产品设计经验：在 chat 界面里用 @ 串联多个 agent 是一个常见的 AI 产品设计范式。
* 一个小转折：Copilot 从最开始的只用问答，到取消问答使用补全，到恢复问答
  * 产品设计经验：让 AI 在不影响用户原有工作习惯的情况下切入使用场景，接受度最高。
* 资料
  * [How GitHub Copilot is getting better at understanding your code](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/)
  * [A developer's guide to prompt engineering and LLMs](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/)
  * [GitHub Copilot VSCode Extension 逆向工程](https://zhuanlan.zhihu.com/p/639993637)
    * 对于编辑器输入的边界判断，包括太少、太多、取消等等很多场景齐全的考虑
    * 缓存思想，利用多级缓存策略保护后台，模型运算本身就是一件昂贵的事情
    * prompt的设计，不仅仅包含了上下文代码，在文件解析、编辑器打开的相关代码上还做了很多
    * 利用简单的Jaccard算法计算分词后的文本相似度，能够快速决策出当前上下文相关的snippet
    * 实验特性，在Copilot中，大量的参数、优先级、设置字段都是通过实验来控制的，有一套完整的监控上报体系，帮助Copilot去调整这些参数，以达到更好的效果
  * [GitHub Copilot 深度剖析](https://xie.infoq.cn/article/06aabd93dc757a1015def6857)

**基本原理**

- 模型层：最初使用 OpenAI Codex 模型，它也是 GPT-3.5、GPT-4 的「一部分」。[现在已经完全升级，模型细节未知](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/)。

- 应用层： prompt engineering。Prompt 中包含：

  1. 组织上下文：光标前和光标后的代码片段
  2. 获取代码片段：其它相关代码片段。当前文件和其它打开的同语言文件 tab 里的代码被切成每个 60 行的片段，用 [Jaccard 相似度](https://zh.wikipedia.org/wiki/%E9%9B%85%E5%8D%A1%E5%B0%94%E6%8C%87%E6%95%B0)评分，取高分的
     - 为什么是打开的 tabs？
     - 多少个 tabs 是有效的呢？经验选择：20 个
  3. 修饰相关上下文：被取用的代码片段的路径。用注释的方式插入，例如：`# filepath: foo/bar.py`，或者 `// filepath: foo.bar.js`
  4. 优先级：根据一些代码常识判断补全输入内容的优先级
  5. 补全格式：在函数定义、类定义、if-else 等之后，会补全整段代码，其它时候只补全当前行

![copilot_snippet_structure](./AI-Agent-Product&PE/copilot_snippet_structure.webp)

![life-of-a-completion](./AI-Agent-Product&PE/life-of-a-completion.webp)

* 有效性：
  * Telemetry(远程遥测[如何取消](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement))
    * 后台上传留下来的代码，服务器判断有没有留下来
    * 为什么不能本地判断，然后回传特征？
  * A/B Test
  * 智谱的度量方式：

![efficency](./AI-Agent-Product&PE/copilot-efficency.png)

#### 远程开发的两种选型

&gt; 来源：https://www.zhihu.com/question/1999136031413384196/answer/2009032881960424982

通过自然语言就能完成大多数的开发任务，自然会想着在手机端是不是也能随时随地指派任务给 agent。

**选型一：AI coding 工具沙箱 Web UI**

- **产品**：Codex、Claude Code、Jules 等产品提供的 web/app 版
- **特点**：
  - 随时随地可以启动 agent 任务
  - 一般与 GitHub 紧密集成
  - 像 Codex 的整体体验非常不错，能够在手机上完成端到端的开发、review、修改迭代、合并等全流程
- **缺点**：
  - 使用沙箱环境，每次启动都是干净的环境，无法保留上下文信息
  - 沙盒自身具备的能力也有限（相比自己用的开发机）
  - 目前的场景仍然比较受限

**选型二：本地开发机改造为云服务**

- **启发**：受到"大龙虾"的启发
- **方案**：
  - 在虚拟机或 mac mini 上部署开发环境
  - 使用 happy 来启动 daemon 进程
  - 在手机上安装 happy app 连接使用
- **特点**：
  - 能够有更持续的 session 和完整的工具能力

#### 长程、并行与自我闭环

**管理 Context 压力**

&gt; 来源：https://www.zhihu.com/question/1999136031413384196/answer/2009032881960424982

一些 coding agent 产品应对复杂、长程任务带来的 context 压力的方案。

* 对于比较深入的 [long horizon](https://zhida.zhihu.com/search?content_id=770339889&content_type=Answer&match_order=1&q=long+horizon&zhida_source=entity) 任务，OpenAI 看起来更倾向于单 agent 工作，利用自带的 context 压缩能力来支持超长上下文。而采用多 agent 方案的产品，一般会给 agent 提供基于文件系统的 context 共享机制，本质上也是避免信息传递的损耗。

* 对于可以拆分成很多独立任务的（wide）场景，拆分任务让多个 agent 并行工作是不错的思路，比如 Claude Agent Team，Manus 的 wide research 等。显然 wide 和 deep 这两种场景的方案是可以结合起来的。

* 还有种比较有意思的拆分方式是类似 [oh-my-opencode](https://link.zhihu.com/?target=https%3A//github.com/code-yeongyu/oh-my-opencode) 中的做法，根据任务属性，分派给不同的 sub agent，每个 agent 可以选择最合适的模型来工作。





**并行执行：提高吞吐**

&gt; 来源：https://www.zhihu.com/question/1999136031413384196/answer/2009032881960424982

通过异步多任务方式开发，多个 agent 可以同时工作，大大提升整体效率。



**关键要点：**
- 使用 Codex 等产品的异步工作模式，单个任务工作时间更长，减少人的 context switch
- 任务完成质量更高，大大减少后续沟通和修改
- 可以同时 kick off 多个任务或 Plan 任务然后统一 review
- 充分利用模型厂商提供的高 token 用量优势

**减少人的 Context Switch**

&gt; 来源：https://www.zhihu.com/question/1999136031413384196/answer/2009032881960424982

最最关键的核心是如何让 agent 能够尽可能地自我闭环一个任务，并不断扩大这个任务的 scope，从而减少人类干预的频率。

**需要人工介入的场景：**
- 与 agent 密集的头脑风暴或方案讨论环节
- 查看 agent 给出的比较长的调研结果
- 方案关键点的 review，验收设计
- AI code review 的验收加上额外的人工 review 与 comment
- 问题排查的 context 收集（目前这块还有很多没有工具化）
- 背景任务：所有 agent 都在工作时，可以想想复利工程

**优化方向：**
- 审视每次需要人肉提供 context 的环节，逐渐优化提供给 agent 的 tools/skills

### SDLC 质量保障与交付闭环

&gt; 来源：https://www.zhihu.com/question/1999136031413384196/answer/2009032881960424982

我们的视角需要转向 SDLC 的各个环节，看能否由 agent 来 100% 闭环。

#### Review 与验收

对于需要长期维护的大型项目，通过 review 来控制项目复杂度，确保 agent 并行开发的效率得以持续，是必不可少的。称之为 **vibe engineering** 而不是 vibe coding。

**AI Review 完整流程：**

使用如下的 prompt 模板与 AI 一起进行 code review：

```
我想请你和我一起进行 code review。

首先请执行`glab mr checkout $MR_ID`命令，切换到对应的代码分支，并确保内容是最新的。再通过`glab mr view $MR_ID | cat`和`glab mr diff $MR_ID | cat`命令来获取 merge request 中的修改内容。

然后，请开始*一步一步*深入思考，仔细执行如下的 code review 流程。如果改动比较简单直接，你也可以自行选择跳过某些步骤。

1. **理解业务目标**：判断你是否能理解这个改动的业务目标。
2. **High-level review**：查看当前的项目内容，本次改动是否放在了合适的位置，是否尽可能复用已有实现。是否有破坏了现有设计与逻辑的可能？
3. **检查 Bug**：仔细分析当前的代码修改，是否隐含了业务错误、逻辑纰漏或安全问题？对于"没有修改"的相关联部分代码，也需要检查是否有遗漏。
4. **代码清晰度**: 评估代码设计，逻辑是否简洁易懂，命名是否清晰且合理，假设一年后再来读这几行代码，是否能轻松理解？
5. **KISS 原则**：审视每一行代码是否简洁、清晰，没有不必要的复杂度，尤其避免重复造轮子。检查是否有没用到的定义，过于复杂的逻辑，过多参数等问题。
6. **单一职责**：是否做到了每个函数/类只做一件事，职责明确，项目结构清晰。注意控制文件/类/方法的代码行数。
7. **测试覆盖**：复杂业务逻辑必须有相应测试。但也不应该过度测试，例如对于没有 if/else/for 等控制逻辑的代码，不需要写测试。一般来说只对 public 方法写测试。

完成整个流程后，请对 code review 中发现的重点问题进行总结，以中文输出。
```

**人类 vs AI 分工策略：**

- **AI 擅长**：Bug 检查与发现（细致、深入、准确程度经常出乎意料）
- **人类擅长**：High-level 架构设计 review、业务对齐（AI 这方面反馈最少）

**假阳性处理：**

- 补充到代码 comments，优化函数与变量命名
- 更通用性的知识，优化 AGENTS.md 文件

**产品比较方式：**

同一个代码项目，采用相同的 AGENTS.md 文件。使用同样的 prompt 来做某个开发任务。两个 agent 完成后，分别创建 pull request。由两个 agent 分别 review 对比两个 pull request，让它们选择更好的那个。

#### 架构合理性与技术债的显性化反馈
尽量把所谓的架构合理性、技术债等概念，通过各种工具的检查与分析来形成显性的反馈提供给 agent：
- **静态代码检查**：通过 lint 检查代码复杂度、文件长度、耦合度、内聚度、是否过度设计等
- **可视化依赖**：给 agent 提供各个模块的依赖关系图
- **架构单元测试**：借助类似 ArchUnit 这样的架构设计单元测试工具，来检查代码的架构合理性
- **Git 历史分析**：基于 Git 提交历史做的各种代码质量分析（即使都是 agent 提交的！），如 hotspots、变更耦合等

#### 测试与护栏

发布之前除了 review，验收的很大一部分需要依赖测试。而发布之后的各类工程护栏也显得愈发重要。

**Agent 代码的信任面：从实现 review 上移到可执行规格**

> 来源：[《世界级编程大师：AI 写的代码，我一行都不看》](https://zhuanlan.zhihu.com/p/2064337707220964585)，机器之心对 Robert C. Martin 公开讨论的转述。测试概念见 [Software Engineering：软件测试与质量保障](Software-Engineering.md#软件测试与质量保障从规格到生产)。

文章表面的激进主张是“不逐行阅读 Agent 代码”，实际工作流仍保留了明确的人类控制面：

- Agent 生成实现与单元测试。
- 人类审查 Gherkin 验收规格和 QA 流程，控制“什么才算正确”。
- 关键功能全面 review，普通功能按风险抽查。
- 最后进行人工探索和真实产品验收。

因此，减少的是对所有实现细节的逐行检查，不是取消验证。Review budget 从大批量实现代码上移到规格、assertion、架构决策、高风险 diff 和发布证据。

```text
human-owned specification / risk
-> agent implementation + unit tests
-> independent static / mutation / integration / acceptance gates
-> risk-based code review
-> manual QA + canary + production feedback
```

这里的承重墙是**验证依据必须独立于实现**。如果同一个 Agent 同时解释需求、写实现、修改测试并宣布完成，测试很容易退化成 self-confirmation：贴合当前实现、提高 coverage，却没有辨别错误的能力。Gherkin 让人类审查外部行为；mutation testing 则通过主动改坏代码，检查 Agent 编写的测试是否真的会失败。

这套方法仍不能推出“通过测试等于正确”。测试只能验证已经写进规格的条件，无法证明需求完整，也难以独立覆盖架构退化、安全边界、并发、数据迁移和未知交互。高风险模块仍需要针对性 code review、威胁建模和生产护栏。**代码生成吞吐上升后，质量控制从阅读每一行，转向维护一套独立、分层、难以被实现方共同操纵的验证系统。**

**核心问题：**

如何让 agent 提交的代码，能在一个完善的保障体系下被持续地、安全地合并进 main。

**完善的保障体系：**

1. **代码静态检查**
   - 各种 type check, lint
   - 使用 ruff 等工具检查函数复杂度，当复杂度超标时，lint pipeline 会跑挂

2. **单元测试**
   - Review 的一个重点是关注 agent 写的测试
   - 小心 reward hacking：agent 改了业务代码，写了无效的测试等

3. **集成测试**
   - 涉及外部依赖的，只能借助集成测试完成
   - 利用好这个安全网

4. **发布与风险控制**
   - 使用 feature flag
   - 流量灰度
   - 快速发布等手段，控制风险，快速上线
   - 发布+反馈循环越快，质量越好

**优化方向：**

观察人工工作占比大的地方，逐渐优化。例如：代码合并后，让 agent 自行验证 API 是否正常工作，以及后续可以自行维护和执行自动化集成测试。

#### 项目管理：Backlog/Tasks 文件夹化

&gt; 来源：https://www.zhihu.com/question/1999136031413384196/answer/2009032881960424982

backlog/tasks 本身也可以考虑用一个文件夹的形式放在项目库里，基于 git 来做项目管理。后续可以搞个 proactive agent，不断地扫描还未完成的任务，自动捞出来做。

### 团队协作、组织与职业变化

&gt; 来源：https://www.zhihu.com/question/1999136031413384196/answer/2009032881960424982

传统工作流程与组织方式在 AI coding 时代需要很大的变革。

#### 传统工作流程的问题

**产品研发流程问题：**
- 产品经理收集需求→写 PRD→交给开发
- 产品对技术实现细节不了解，开发过程中出现未明确定义或逻辑冲突
- 重新拉会讨论、修改完善 PRD
- Alignment 非常耗时耗力，PRD 和代码都是不同角色的心血，有 ego 不愿意改变

**研发环节问题：**
- 区分前端、后端、测试、运维等不同角色
- 后端完成 API 设计→与前端同步→等待前端排期→联调→测试→部署
- 每一个环节交接都存在信息完整性、双方理解一致性、工作排期等问题

**效率冲突放大：**
- 如果某些岗位通过并行 agent 大大提升了效率，上述效率冲突会变得更显著
- 让多个角色都通过并行 agent 工作，但保留前后依赖流程，没有必要（人与人之间的 alignment 带宽没有变化）

#### 闭环全栈开发

补充来源：Henry [《致超级个体》](https://mp.weixin.qq.com/s/R04uChJ_mUOZz_XIUCoT6g)。核心变化是跨岗位执行成本下降：过去 PM 主要通过文档与协调推动闭环，如今可以借 Agent 先完成原型、验证和部分实现。**Agent 接走任务，人保留问题选择、结果验收与后果责任。** 组织支持条件见 [AI Builder：完整问题所有权与组织土壤](./非技术知识.md#ai-builder完整问题所有权与组织土壤)。

**研发领域：**
- 让一个人带领 agent 完成全栈的开发测试运维工作
- 不再需要多个角色之间的流程依赖和沟通交接
- 让一个人闭环从产品需求到开发上线，过程中想法变化调整都是"自己推翻自己"，难度大大降低

**推广到非研发领域（例如销售）：**
- 传统：销售→售前→实施→技术支持，每次交接面临信息完整性、理解一致性和排期依赖问题
- 未来：一个客户经理带领 agent，闭环从线索跟进、方案输出、项目交付到售后支持的全流程
- 客户问题不再在不同角色之间流转和衰减，而是在一个统一的上下文中被持续跟进和解决

上述是缩短交接链条的方向，适用范围取决于人的判断能力、验证工具和授权边界。独立复核、专业支持、生产发布与敏感数据访问仍按风险保留；“负责到底”不等于默认获得所有权限。产品感也应覆盖用户痛点、工程代价、交互体验、发布风险和反馈信号，而不只看能否快速做出 Demo。

具体组织案例见 [Manus：用真实工作改造 Agent 与组织](#manus用真实工作改造-agent-与组织)：跨仓入口和验证工具支撑 PM 扩展执行范围，PRV 减少需求解释损耗，Session 承载共同过程，关键判断与发布责任仍有明确的人负责。

#### 人类员工分工边界的变化

**从"我能做什么"转移到"我能判断什么"**

**核心论断：**
一个人能够闭环的 scope 上限，就是他全链路 review 能力的边界。

**这件事的发生，相比 agent 产品技术本身的变革来说，需要更多的时间。**

#### 推广 AI Coding 的有效方式

除了常规的给员工报销 AI 产品费用，组织分享培训外，比较有效果的方式：

1. **Pair vibe coding**
   - 比如 spec，review AI 的代码等
   - 不同人的理解方式非常不一样
   - 领域比较新，各个项目背景千差万别（业务场景、技术栈、复杂度、历史债务等）
   - 通过 pair coding 可能是最好的拉齐认知，互相学习促进的方式

2. **在小组内部尝试流程和组织形式的变革**
   - 拥有新生产力的员工可能会很不适应原先的流程（业务反馈不够快、需求不够多、沟通与等待时间过长等）
   - 观念保守的员工可能在原有工作流程下不会觉得有任何问题
   - 管理者需要意识到这些变化，做一些主动设计

3. **让管理者接触真实任务与失败样本**
   - [《致超级个体》](https://mp.weixin.qq.com/s/R04uChJ_mUOZz_XIUCoT6g)把管理认知延迟归因于信息路径和风险激励：一线从具体任务获得手感，管理者更多接收报告、汇报和供应商方案，并承担稳定性、成本与合规责任。
   - 可让管理者亲自完成一个有代表性的任务，观察 Agent 误读、失败、人工修正与最终验收；讨论范围从“工具定位”推进到“哪些任务可用、需要哪些支持”。一线成功样本也要说明选择偏差和失败率，不能直接等同于 PMF。

4. **分阶段接纳原型，再决定规模投入**
   - 原文把内部原型、Research Preview、个人开源项目作为三类观察样本；共同点是先让有限范围的真实使用产生反馈。这里的 Product Overhang 指模型能力尚未被合适的入口、工具权限、上下文与反馈机制接住。
   - 将其转为实践时，先约定试验范围、预算、数据边界、验收与退出条件，再观察自发采纳、重复使用、任务结果和人工介入成本。早期不必证明成熟商业收入，进入规模阶段仍要验证需求、可靠性与经济性。
   - Preview 是反馈安排，不能代替必要的上线审查；换用新工具的次数、代码量和账号活跃度，都不足以证明端到端提效。

#### 飞书 CodeM：AI Coding 从个人工具进入团队协作面

> 来源：[飞书 CodeM 发布，AI Coding 正式迈入“团队协同”](https://mp.weixin.qq.com/s/kZgCl9dXXK5ytGEdMtkcmw)，公众号正文目前只抽取到视频页标题、作者与发布时间；结合飞书官方关于 [Lark Coding Agent Bridge](https://www.feishu.cn/content/article/7647408304896953549) 与 [飞书 CLI](https://www.feishu.cn/content/article/7623291503305083853) 的公开材料理解。

这条材料的价值不在于某个单点功能，而是一个产品方向信号：AI Coding 正在从“个人在 IDE / terminal 里和 agent 对话”，迁移到“团队协作系统里管理 agent 工作”。CodeM 这个名字本身可以先当作飞书对 AI Coding 协作入口的产品化尝试看待。

传统 coding agent 的主要摩擦是协作对象不在同一个工作面里：需求在群和文档里，任务状态在项目管理工具里，执行过程在 terminal / IDE 里，结果又要贴回群、文档、PR 或任务卡片。个人效率提升越大，团队层面的同步、验收、追踪和责任边界反而越容易成为新瓶颈。

飞书系产品的天然切入点是把 coding agent 接进协作底座：

- **入口协同**：从群聊、话题、文档、任务、卡片中发起或追踪 coding agent，而不是只在本机 terminal 中操作。
- **过程可见**：把 agent 的计划、进度、阻塞、结果和证据变成团队可读对象，减少截图、复制粘贴和口头同步。
- **人类 gate**：代码生成之后，团队仍需要 review、权限确认、任务验收、发布确认；协作系统比纯 IDE 更适合承载这些 gate。
- **组织记忆**：session、需求讨论、验收意见、复盘和文档可以沉淀在同一个协作空间里，便于后续成员接手。

更抽象地说，AI Coding 的下一阶段竞争点不是“模型会不会写代码”，而是 **agent work 如何被组织接纳**：谁能发起任务，谁能看到过程，谁能确认完成，失败证据在哪里，结果如何进入已有研发流程。个人 IDE / CLI 解决的是 developer-agent 带宽；飞书 CodeM 这类方向解决的是 team-agent 带宽。

对 LoopX / Agent Harness 的启发：不要只把 agent runtime 做成“更强的单人循环”，还要考虑团队协作层需要的状态对象：task ledger、progress stream、human gate、evidence refs、handoff note、review packet、release decision。团队协同不是把完整上下文共享给所有人，而是把关键状态、证据和决策点变成可订阅、可追踪、可验收的对象。

#### 程序员的发展方向

&gt; 来源：https://www.zhihu.com/question/1999136031413384196/answer/2009032881960424982

未来的工作重心会转向以下一些方向：

1. **对用户问题的深刻理解，并转化为 prompt，提供完整的 context**

2. **品味与判断力**：要很好地判断、指引 agent 的产出（所谓的品味），仍然需要对技术栈有全面的了解

3. **主观能动性**：为了实现业务目标，能否每天想出 20 个高质量的任务交给 agent？

4. **提升效率**：提升 agent 的工作效率（知识，skills 等），以及人与 agent 协同的效率

**趋势变化：**

- 很多传统的程序员技能重要程度都在快速降低，甚至不太需要"初级程序员"了
- 但另一方面，对于技术和架构方面的品味和判断力，又要求程序员积累大量的实战经验才能培养出来

**乐观展望：**

- 在 agent 的帮助下，做项目的速度大大加快了，所谓的经验积累也能得到加速
- 借助 AI 来做基于实战的学习变得前所未有的高效
- 只要对于软件的诉求在不断增长，相信程序员这个职业仍然能得到很好的发展

### 工程基础设施、工具生态与应用

#### 度量与遥测

![info_collection](./AI-Agent-Product&PE/info_collection.png)

#### 本机部署与开源模型

**Tabby**

* Tabby：https://tabby.tabbyml.com/

  - 全开源

  - 可以本机部署，也可以独立本地部署

  - 支持所有开源编程模型
  - 可以做RAG


![image-20240726034021852](./AI-Agent-Product&PE/tabby.png)

* Tabby RAG

  * vim ~/.tabby/config.toml

  * ```
    # ~/.tabby/config.toml
    # Index three repositories' source code as additional context for code completion.
    
    [[repositories]]
    name = "tabby"
    git_url = "https://github.com/TabbyML/tabby.git" # 远程的git项目，但是如果没有代理很容易失败
    
    # git through ssh protocol.
    [[repositories]]
    name = "CTranslate2"
    git_url = "git@github.com:OpenNMT/CTranslate2.git"
    
    # local directory is also supported!
    [[repositories]]
    name = "Dify"
    # 你自己下载下来本地的项目， 如果你的项目目录是 /home/xiaoming/Code/Dify
    git_url = "file:///home/xiaoming/Code/Dify"
    ```

* [Tabby使用非官方指定的更大尺寸Code Model](https://aipolgx71pe.feishu.cn/docx/MilXdqqzJowsHtxKgJ8c7pF3nmj)



**开源编程大模型**

* [Code Llama](https://ai.meta.com/blog/code-llama-large-language-model-coding/) - Meta 出品，可能是开源中最强的 （7B、13B、34B、70B）
* [DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder) - 深度探索公司出品（1B、5.7B、6.7B、33B）
* [CodeGemma](https://huggingface.co/blog/codegemma) - Google 出品（2B、7B）



#### 强 Agent 产品实验：自动编写代码的机器人

* **Agent 的落地难题**
  * Agent 落地需要两个条件：
    * LLM 能力足够强（GPT-4 也不够）
    * 使用场景足够窄（某种框架、某种小需求）
  * GPT-5 没面世之前，别再相信类似 Devin 的媒体渲染了

* **MetaGPT：多智能体元编程框架**
  * https://github.com/geekan/MetaGPT
  * 它不只写代码，而且写文档、画图。详见讲座课里 MetaGPT 核心工程师的分享。
  * 核心 prompts：https://github.com/geekan/MetaGPT/tree/main/metagpt/prompts
  * 评价：
    * 让 agent 模拟岗位这个思路挺有意思。未来的公司就是人和 agent 混合的，这样的系统架构更匹配公司治理
    * 所以 MetaGPT 其实是个多 Agent 开发框架，而不是单纯的编程工具
* GPT Engineer
  * https://github.com/AntonOsika/gpt-engineer
  * 指定您想要它构建的内容，AI 会要求澄清，然后构建它。
  * 核心 prompts：https://github.com/AntonOsika/gpt-engineer/tree/main/gpt_engineer/preprompts
  * 有个专门开发 Web App 的，可用性好一些：https://gptengineer.app/
  * 只需三步操作：

```bash
pip install gpt-engineer

vim prompt

gpt-engineer .
```

* Devin
  * 主页：https://www.cognition-labs.com/introducing-devin
  * 首个AI程序员造假被抓，Devin再次"震撼"硅谷！扒皮详解附上 - 量子位的文章 - 知乎
    https://zhuanlan.zhihu.com/p/692393890

* MAGE - GPT Web App Generator
  * 主页：https://usemage.ai/
  * 源代码：https://github.com/wasp-lang/wasp
  * 用 Wasp, React, Node.js 和 Prisma 生成全栈 Web 应用程序。
    * 纯在线操作，跟着提示下载到本地执行。
  * 核心 prompts：https://github.com/wasp-lang/wasp/blob/main/waspc/src/Wasp/AI/GenerateNewProject/Operation.hs
  * 一句话评价：限定了技术栈，用参数做配置，提供框架代码，成品率更高。各种框架都该效仿。
* v0
  * 主页：https://v0.dev/
  * 提需求或传图，生成 React 前端代码
  * 一句话评价：一定程度可以代替设计师。可以对话式修改设计
* GitHub Copilot Workspace
  * 主页：https://githubnext.com/projects/copilot-workspace
  * 技术预览版，申请使用权需要排队
  * 工作流程：
    * 从 issue 出发，在 issue 的上下文里工作
    * 分析 issue，形成计划，人工调整、确认
    * 执行计划，生成代码
    * 人工审核、修改代码后，直接提 pull request



#### 其他工具

1. [Tongyi Lingma](https://tongyi.aliyun.com/lingma) -- 代码补全，免费。阿里云相关。
2. [CodeGeeX](https://codegeex.cn/) -- 清华智谱制造，CodeGeeX 3 Pro 免费可用
3. [Comate](https://comate.baidu.com/zh) -- 百度制造，有免费试用版
4. [Bito](https://bito.ai/) - 比 Copilot 还多些创新
5. [DevChat](https://www.devchat.ai/) -- 前端开源，同时卖 GPT 服务
6. [Cursor](https://www.cursor.so/) - AI first 的 IDE
7. [Tabnine](https://www.tabnine.com/) - 代码补全，个人基础版免费
8. [Amazon CodeWhisperer](https://aws.amazon.com/codewhisperer/) - 代码补全，免费。AWS 相关的编程能力卓越。其它凑合

#### 应用场景与案例

* 提效落地场景：
  * 市场调研
  * 需求分析
  * PRD 撰写
  * 图形元素绘制
  * 技术选型
  * 从需求文本生成代码
  * 代码审查
  * 编写测试用例
  * 运维
  * 产品：写用户故事
  * 从设计图生成代码
  * API 文档调用
  * 协议解析
  * 跨语言迁移：两周的时间，2 名同事将 40 个 API 接口的 go 工程迁移成 Java 工程
  * 解读遗留代码

* [gpt-4-chatall](AIGC/gpt-4-chatall.png) 演示用GPT-4创建应用框架

**背单词 App**

![image-20250616171742672](./AI-Agent-Product&PE/image-20250616171742672.png)

![image-20250616171324294](./AI-Agent-Product&PE/image-20250616171324294.png)



## LlamaIndex

### Intro

_「 LlamaIndex is a framework for building context-augmented LLM applications. Context augmentation refers to any use case that applies LLMs on top of your private or domain-specific data. 」_

* LlamaIndex 是一个为开发「上下文增强」的大语言模型应用的框架（也就是SDK）。**上下文增强**，泛指任何在私有或特定领域数据基础上应用大语言模型的情况。例如：


  - Question-Answering Chatbots (RAG)



  - Document Understanding and Extraction （文档理解与信息抽取）



  - Autonomous Agents that can perform research and take actions （智能体应用）


* LlamaIndex 有 Python 和 Typescript 两个版本，Python 版的文档相对更完善。

  * Examples: https://docs.llamaindex.ai/en/stable/examples/

  * Github: https://github.com/run-llama

  * Python 文档地址：https://docs.llamaindex.ai/en/stable/


  - Python API 接口文档：https://docs.llamaindex.ai/en/stable/api_reference/


  - TS 文档地址：https://ts.llamaindex.ai/


  - TS API 接口文档：https://ts.llamaindex.ai/api/


![llamaindex](./AI-Agent-Product&PE/llamaindex.png)

* **大语言模型开发框架的价值是什么？**
  * 所有开发框架（SDK）的核心价值，都是降低开发、维护成本。
  * 大语言模型开发框架的价值，是让开发者可以更方便地开发基于大语言模型的应用。主要提供两类帮助：
    1. 第三方能力抽象。比如 LLM、向量数据库、搜索接口等
    2. 常用工具、方案封装
    3. 底层实现封装。比如流式接口、超时重连、异步与并行等

  * 好的开发框架，需要具备以下特点：
    1. 可靠性、鲁棒性高
    2. 可维护性高
    3. 可扩展性高
    4. 学习成本低

  * 例子：
    - 与外部功能解依赖
      - 比如可以随意更换 LLM 而不用大量重构代码
      - 更换三方工具也同理
    - 经常变的部分要在外部维护而不是放在代码里
      - 比如 Prompt 模板
    - 各种环境下都适用
      - 比如线程安全
    - 方便调试和测试



* Note：
  * SemanticKernel（Microsoft）稳定性不行
  * sdk和api的区别：https://aws.amazon.com/cn/compare/the-difference-between-sdk-and-api/



### 环境配置

```
pip install llama-index
```



### Data Loader

* SimpleDirectoryReader
  * `.csv` - comma-separated values
  - `.docx` - Microsoft Word
  - `.epub` - EPUB ebook format
  - `.hwp` - Hangul Word Processor
  - `.ipynb` - Jupyter Notebook
  - `.jpeg`, `.jpg` - JPEG image        只加载图片metadata
  - `.mbox` - MBOX email archive
  - `.md` - Markdown
  - `.mp3`, `.mp4` - audio and video
  - `.pdf` - Portable Document Format
  - `.png` - Portable Network Graphics
  - `.ppt`, `.pptm`, `.pptx` - Microsoft PowerPoint

```python
import json
from pydantic.v1 import BaseModel

def show_json(data):
    if isinstance(data, str):
        obj = json.loads(data)
        print(json.dumps(obj, indent=4))
    elif isinstance(data, dict) or isinstance(data, list):
        print(json.dumps(data, indent=4))
    elif issubclass(type(data), BaseModel):
        print(json.dumps(data.dict(), indent=4, ensure_ascii=False))

def show_list_obj(data):
    if isinstance(data, list):
        for item in data:
            show_json(item)
    else:
        raise ValueError("Input is not a list")
```

* 提取图像视频语音要用data connector
* 加载pdf：
  * 还有 [`SmartPDFLoader`](https://llamahub.ai/l/readers/llama-index-readers-smart-pdf-loader?from=readers) 和 [`LlamaParse`](https://llamahub.ai/l/readers/llama-index-readers-llama-parse?from=readers)

```python
from llama_index.readers.file import PyMuPDFReader
file_extractor={".pdf": PyMuPDFReader()} # 指定特定的文件加载器
```

* Data Connectors
  * 加载feishu doc
    * https://open.larkoffice.com/app 创建应用申请文档权限
  * 更多 Data Connectors
    * 内置的<a href="https://llamahub.ai/l/readers/llama-index-readers-file">文件加载器</a>
    * 连接三方服务的<a href="https://docs.llamaindex.ai/en/stable/module_guides/loading/connector/modules/">数据加载器</a>，例如数据库
    * 更多加载器可以在 <a href="https://llamahub.ai/">LlamaHub</a> 上找到

```python
from llama_index.readers.feishu_docs import FeishuDocsReader

# 见说明文档
app_id = ""
app_secret = ""

# https://agiclass.feishu.cn/docx/FULadzkWmovlfkxSgLPcE4oWnPf
# 链接最后的 "FULadzkWmovlfkxSgLPcE4oWnPf" 为文档 ID
doc_ids = ["FULadzkWmovlfkxSgLPcE4oWnPf"]

# 定义飞书文档加载器
loader = FeishuDocsReader(app_id, app_secret)

# 加载文档
documents = loader.load_data(document_ids=doc_ids)

# 显示前1000字符
print(documents[0].text[:1000])
```

### Chunking

* Intro
  * 为方便检索，我们通常把 `Document` 切分为 `Node`。
  * 在 LlamaIndex 中，`Node` 被定义为一个文本的「chunk」。

* **使用 TextSplitters 对文本做切分**
  * 细节：node内部存储了"relationships"，前后的node
  * LlamaIndex 提供了丰富的 `TextSplitter`，例如：
    * [`SentenceSplitter`](https://docs.llamaindex.ai/en/stable/api_reference/node_parsers/sentence_splitter/)：在切分指定长度的 chunk 同时尽量保证句子边界不被切断；
    * [`CodeSplitter`](https://docs.llamaindex.ai/en/stable/api_reference/node_parsers/code/)：根据 AST（编译器的抽象句法树）切分代码，保证代码功能片段完整；
    * [`SemanticSplitterNodeParser`](https://docs.llamaindex.ai/en/stable/api_reference/node_parsers/semantic_splitter/)：根据语义相关性对将文本切分为片段。

```python
from llama_index.core import Document
from llama_index.core.node_parser import TokenTextSplitter

node_parser = TokenTextSplitter(
    chunk_size=100,  # 每个 chunk 的最大长度
    chunk_overlap=50  # chunk 之间重叠长度
)

nodes = node_parser.get_nodes_from_documents(
    documents, show_progress=False
)
```

* **使用 NodeParsers 对有结构的文档做解析**
  * [`HTMLNodeParser`](https://docs.llamaindex.ai/en/stable/api_reference/node_parsers/html/)，[`JSONNodeParser`](https://docs.llamaindex.ai/en/stable/api_reference/node_parsers/json/)

```python
from llama_index.readers.file import FlatReader
from llama_index.core.node_parser import MarkdownNodeParser
from pathlib import Path

md_docs = FlatReader().load_data(Path("./data/ChatALL.md"))
parser = MarkdownNodeParser()
nodes = parser.get_nodes_from_documents(md_docs)
```

### Indexing and Retrieval

* 向量检索
  * LlamaIndex 默认的 Embedding 模型是 OpenAIEmbedding(model="text-embedding-ada-002")
  * 使用自定义的 Vector Store，以 `Chroma` 为例
  * 关键字检索
      - [`BM25Retriever`](https://docs.llamaindex.ai/en/stable/api_reference/retrievers/bm25/)：基于 tokenizer 实现的 BM25 经典检索算法
      - [`KeywordTableGPTRetriever`](https://docs.llamaindex.ai/en/stable/api_reference/retrievers/keyword/#llama_index.core.indices.keyword_table.retrievers.KeywordTableGPTRetriever)：使用 GPT 提取检索关键字
      - [`KeywordTableSimpleRetriever`](https://docs.llamaindex.ai/en/stable/api_reference/retrievers/keyword/#llama_index.core.indices.keyword_table.retrievers.KeywordTableSimpleRetriever)：使用正则表达式提取检索关键字
      - [`KeywordTableRAKERetriever`](https://docs.llamaindex.ai/en/stable/api_reference/retrievers/keyword/#llama_index.core.indices.keyword_table.retrievers.KeywordTableRAKERetriever)：使用[`RAKE`](https://pypi.org/project/rake-nltk/)算法提取检索关键字（有语言限制）
  * RAG-Fusion [`QueryFusionRetriever`](https://docs.llamaindex.ai/en/stable/api_reference/retrievers/query_fusion/)
  * 还支持 [KnowledgeGraph](https://docs.llamaindex.ai/en/stable/api_reference/retrievers/knowledge_graph/)、[SQL](https://docs.llamaindex.ai/en/stable/api_reference/retrievers/sql/#llama_index.core.retrievers.SQLRetriever)、[Text-to-SQL](https://docs.llamaindex.ai/en/stable/api_reference/retrievers/sql/#llama_index.core.retrievers.NLSQLRetriever) 等等

```python
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.core.node_parser import TokenTextSplitter
from llama_index.readers.file import PyMuPDFReader

documents = SimpleDirectoryReader(
    "./data",
    required_exts=[".pdf"],
    file_extractor={".pdf": PyMuPDFReader()}
).load_data()

node_parser = TokenTextSplitter(chunk_size=300, chunk_overlap=100)

nodes = node_parser.get_nodes_from_documents(documents)

index = VectorStoreIndex(nodes)

vector_retriever = index.as_retriever(
    similarity_top_k=2 # 返回前两个结果
)

results = vector_retriever.retrieve("Llama2有多少参数")

show_list_obj(results)
```

```python
# !pip install llama-index-vector-stores-chroma
import os
__import__('pysqlite3')
import sys
sys.modules['sqlite3']= sys.modules.pop('pysqlite3')

import chromadb
from chromadb.config import Settings

# EphemeralClient 在内存创建；如果需要存盘，可以使用 PersistentClient
chroma_client = chromadb.EphemeralClient(settings=Settings(allow_reset=True))

from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core import VectorStoreIndex
from llama_index.core import StorageContext

chroma_client.reset() # for demo
chroma_collection = chroma_client.create_collection("demo")

vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
storage_context = StorageContext.from_defaults(vector_store=vector_store)
index = VectorStoreIndex(nodes, storage_context=storage_context)

vector_retriever = index.as_retriever(similarity_top_k=2)
results = vector_retriever.retrieve("Llama2有多少参数")

show_list_obj(results)
```

* **Ingestion Pipeline 自定义数据处理流程**
  * LlamaIndex 通过 `Transformations` 定义一个数据（`Documents`）的多步处理的流程（Pipeline）。
  * 这个 Pipeline 的一个显著特点是，**它的每个子步骤是可以cache的**，即如果该子步骤的输入与处理方法不变，重复调用时会直接从缓存中获取结果，而无需重新执行该子步骤，这样即节省时间也会节省 token （如果子步骤涉及大模型调用）。
  * `pipeline.persist("./pipeline_storage")`
  * 也可以用远程的 Redis 或 MongoDB 等存储 `IngestionPipeline` 的缓存，具体参考官方文档：[Remote Cache Management](https://docs.llamaindex.ai/en/stable/module_guides/loading/ingestion_pipeline/#remote-cache-management)。
  * `IngestionPipeline` 也支持异步和并发调用，请参考官方文档：[Async Support](https://docs.llamaindex.ai/en/stable/module_guides/loading/ingestion_pipeline/#async-support)、[Parallel Processing](https://docs.llamaindex.ai/en/stable/module_guides/loading/ingestion_pipeline/#parallel-processing)。

```python
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core import StorageContext
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.extractors import TitleExtractor
from llama_index.core.ingestion import IngestionPipeline
from llama_index.core import VectorStoreIndex
from llama_index.readers.file import PyMuPDFReader
import nest_asyncio
nest_asyncio.apply() # 只在Jupyter笔记环境中需要此操作，否则会报错

chroma_client.reset() # for demo
chroma_collection = chroma_client.create_collection("ingestion_demo")

vector_store = ChromaVectorStore(chroma_collection=chroma_collection)

pipeline = IngestionPipeline(
    transformations=[
        SentenceSplitter(chunk_size=300, chunk_overlap=0), # 按句子切分
        TitleExtractor(), # 利用 LLM 对文本生成标题
        OpenAIEmbedding(), # 将文本向量化
    ],
    vector_store=vector_store,
)

documents = SimpleDirectoryReader(
    "./data",
    required_exts=[".pdf"],
    file_extractor={".pdf": PyMuPDFReader()}
).load_data()

with Timer():
    pipeline.run(documents=documents)

index = VectorStoreIndex.from_vector_store(vector_store)
vector_retriever = index.as_retriever(similarity_top_k=1)
results = vector_retriever.retrieve("Llama2有多少参数")

show_list_obj(results[:1])

pipeline.persist("./pipeline_storage")
new_pipeline = IngestionPipeline(
    transformations=[
        SentenceSplitter(chunk_size=300, chunk_overlap=0),
        TitleExtractor(),
        OpenAIEmbedding()
    ],
)

new_pipeline.load("./pipeline_storage")

with Timer():
    nodes = new_pipeline.run(documents=documents)
```

### Rerank

* [Node Postprocessor Modules](https://docs.llamaindex.ai/en/stable/module_guides/querying/node_postprocessors/node_postprocessors/)

```python
from llama_index.core.postprocessor import SentenceTransformerRerank

# 检索后排序模型
postprocessor = SentenceTransformerRerank(
    model="BAAI/bge-reranker-large", top_n=2
)

nodes = postprocessor.postprocess_nodes(nodes, query_str="Llama2 能商用吗?")

for i, node in enumerate(nodes):
    print(f"[{i}] {node.text}")
```

### QA & Chat

* 能力
  * 单轮、流式、多轮

```Python
qa_engine = index.as_query_engine()
response = qa_engine.query("Llama2 有多少参数?")

print(response)

qa_engine = index.as_query_engine(streaming=True)
response = qa_engine.query("Llama2 有多少参数?")
response.print_response_stream()

chat_engine = index.as_chat_engine()
response = chat_engine.chat("Llama2 有多少参数?")
print(response)

response = chat_engine.chat("How many at most?")
print(response)

chat_engine = index.as_chat_engine()
streaming_response = chat_engine.stream_chat("Llama 2有多少参数?")
for token in streaming_response.response_gen:
    print(token, end="")

```

### 底层接口：Prompt、LLM 与 Embedding

* [Available LLM integrations](https://docs.llamaindex.ai/en/stable/module_guides/models/llms/modules/)
* https://docs.llamaindex.ai/en/stable/module_guides/models/embeddings/

```python
from llama_index.core import PromptTemplate

prompt = PromptTemplate("写一个关于{topic}的笑话")

prompt.format(topic="小明")


from llama_index.core.llms import ChatMessage, MessageRole
from llama_index.core import ChatPromptTemplate

chat_text_qa_msgs = [
    ChatMessage(
        role=MessageRole.SYSTEM,
        content="你叫{name}，你必须根据用户提供的上下文回答问题。",
    ),
    ChatMessage(
        role=MessageRole.USER,
        content=(
            "已知上下文：\n" \
            "{context}\n\n" \
            "问题：{question}"
        )
    ),
]
text_qa_template = ChatPromptTemplate(chat_text_qa_msgs)

print(
    text_qa_template.format(
        name="瓜瓜",
        context="这是一个测试",
        question="这是什么"
    )
)


from llama_index.llms.openai import OpenAI

llm = OpenAI(temperature=0, model="gpt-4o")

response = llm.complete(prompt.format(topic="小明"))

print(response.text)

response = llm.complete(
    text_qa_template.format(
        name="瓜瓜",
        context="这是一个测试",
        question="你是谁，我们在干嘛"
    )
)

print(response.text)

# 设置全局LLM
from llama_index.core import Settings
Settings.llm = OpenAI(temperature=0, model="gpt-4o")

from llama_index.embeddings.openai import OpenAIEmbedding
# 全局设定
Settings.embed_model = OpenAIEmbedding(model="text-embedding-3-small", dimensions=512)
```

### 高阶功能

* 智能体（Agent）开发框架：https://docs.llamaindex.ai/en/stable/module_guides/deploying/agents/
* RAG 的评测：https://docs.llamaindex.ai/en/stable/module_guides/evaluating/
* 过程监控：https://docs.llamaindex.ai/en/stable/module_guides/observability/
* [生产级Advanced Topics](https://docs.llamaindex.ai/en/stable/optimizing/production_rag/)



### Examples

```python
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

documents = SimpleDirectoryReader("./data").load_data()
index = VectorStoreIndex.from_documents(documents)

query_engine = index.as_query_engine()

response = query_engine.query("llama2有多少参数")
print(response)
```

#### 基于llamaIndex的RAG系统

* 功能
  * 加载指定目录的文件
  * 支持 RAG-Fusion
  * 使用 ChromaDB 向量数据库，并持久化到本地
  * 支持检索后排序
  * 支持多轮对话

```python
import chromadb

chroma_client = chromadb.PersistentClient(path="./chroma_db")

from llama_index.core import VectorStoreIndex, KeywordTableIndex, SimpleDirectoryReader
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.ingestion import IngestionPipeline
from llama_index.readers.file import PyMuPDFReader
from llama_index.core import Settings
from llama_index.core import StorageContext
from llama_index.core.postprocessor import SentenceTransformerRerank
from llama_index.core.retrievers import QueryFusionRetriever
from llama_index.core.query_engine import RetrieverQueryEngine
from llama_index.core.chat_engine import CondenseQuestionChatEngine
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
import time
import nest_asyncio
nest_asyncio.apply() # 只在Jupyter笔记环境中需要此操作，否则会报错

# 1. 指定全局llm与embedding模型
Settings.llm = OpenAI(temperature=0, model="gpt-4o")
Settings.embed_model = OpenAIEmbedding(model="text-embedding-3-small", dimensions=512)
# 2. 指定全局文档处理的 Ingestion Pipeline
Settings.transformations = [SentenceSplitter(chunk_size=300, chunk_overlap=100)]

# 3. 加载本地文档
documents = SimpleDirectoryReader("./data", file_extractor={".pdf": PyMuPDFReader()}).load_data()

# 4. 新建 collection
collection_name = hex(int(time.time()))
chroma_collection = chroma_client.get_or_create_collection(collection_name)

# 5. 创建 Vector Store
vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
# 6. 指定 Vector Store 的 Storage 用于 index
storage_context = StorageContext.from_defaults(vector_store=vector_store)
index = VectorStoreIndex.from_documents(
    documents, storage_context=storage_context
)

# 7. 定义检索后排序模型
reranker = SentenceTransformerRerank(
    model="BAAI/bge-reranker-large", top_n=2
)

# 8. 定义 RAG Fusion 检索器
fusion_retriever = QueryFusionRetriever(
    [index.as_retriever()],
    similarity_top_k=5, # 检索召回 top k 结果
    num_queries=3,  # 生成 query 数
    use_async=True,
    # query_gen_prompt="...",  # 可以自定义 query 生成的 prompt 模板
)

# 9. 构建单轮 query engine
query_engine = RetrieverQueryEngine.from_args(
    fusion_retriever,
    node_postprocessors=[reranker]
)

# 10. 对话引擎
chat_engine = CondenseQuestionChatEngine.from_defaults(
    query_engine=query_engine,
    # condense_question_prompt=... # 可以自定义 chat message prompt 模板
)

while True:
    question=input("User:")
    if question.strip() == "":
        break
    response = chat_engine.chat(question)
    print(f"AI: {response}")

```







## LangChain

> https://python.langchain.com/docs/concepts/
>
> - 功能模块：https://python.langchain.com/docs/get_started/introduction
> - API 文档：https://api.python.langchain.com/en/latest/langchain_api_reference.html
> - 三方组件集成：https://python.langchain.com/docs/integrations/platforms/
> - 官方应用案例：https://python.langchain.com/docs/use_cases
> - 调试部署等指导：https://python.langchain.com/docs/guides/debugging
> - LangChain.js

### Intro

* 介绍
  * 面向大模型的开发框架
  * 简单实现复杂功能的AI应用
  * 多组件封装
  * [为什么都放弃了LangChain？](https://www.53ai.com/news/langchain/2024062851728.html)
    * 优点：
      * 开箱即用的可视化日志
      * Prompt playground，可以立即从日志中修复 Prompt，并查看它在相同输入下的表现
      * 可直接从日志轻松构建测试数据集，并可选择一键运行
      * Prompt 中的简单测试集
      * 测试分数历史
      * Prompt 版本控制
      * 对整个链的流式传输提供了很好的支持
* 向大模型输入知识块，大模型结合外部数据
* Note：
  * 使用 LangChain 要注意维护自己的 Prompt，尽量 Prompt 与代码逻辑解依赖

![langchain](./AI-Agent-Product&PE/langchain-1166937.png)

![image-20240716203733207](./AI-Agent-Product&PE/langchain.png)

### I/O Module

* I/O模块：
  * **多轮对话 Session 封装**
  * 模型
    * LLM: from langchain.llms import OpenAI
    * ChatModel
  * Format: PromptTemplate
  * Output parsers
* Output parser
  * ListParser
  * DatetimeParser
  * EnumParser
  * JsonOutputParser
  * PydanticParser
  * XMLParser
  * OutputFixingParser

### Data Connector

> https://python.langchain.com/docs/integrations/vectorstores

* data connection
  * LangChain 的 PDFLoader 和 TextSplitter 实现都比较粗糙，实际生产中不建议使用。
  * source
  * load
    *  from langchain.document_loaders import PyPDFLoader, PyMuPDFLoader
  * transform
    * Splitter
    * Translate
  * embed: 模型只认识feature
  * vector store
    * FAISS
  * retrieve

### 记忆封装：Memory

* memory
  * 针对多轮对话强相关
  * Note: load_memory_variables()需要填参数{}
  * ConversationBufferWindowMemory
  * ConversationSummaryMemory

### Chain & LangChain Expression Language (LCEL)

> https://python.langchain.com/docs/concepts/lcel/
>
> Examples: https://python.langchain.com/docs/how_to/#langchain-expression-language-lcel

* LangChain Expression Language（LCEL）是一种声明式语言，可轻松组合不同的调用顺序构成 Chain。LCEL 自创立之初就被设计为能够支持将原型投入生产环境，**无需代码更改**，从最简单的"提示+LLM"链到最复杂的链（已有用户成功在生产环境中运行包含数百个步骤的 LCEL Chain）。

* LCEL 的一些亮点包括：
  1. **流支持**：使用 LCEL 构建 Chain 时，你可以获得最佳的TTFT。

  2. **异步支持**

  3. **优化的并行执行**

  4. **重试和回退**

  5. **访问中间结果**

  6. **输入和输出模式**：Pydantic 和 JSONSchema 模式。这可以用于输入和输出的验证，是 LangServe 的一个组成部分。

  7. **无缝 LangSmith 跟踪集成**：随着链条变得越来越复杂，理解每一步发生了什么变得越来越重要。通过 LCEL，所有步骤都自动记录到 LangSmith，以实现最大的可观察性和可调试性。

  8. **无缝 LangServe 部署集成**：任何使用 LCEL 创建的链都可以轻松地使用 LangServe 进行部署。


* **Pipeline 式调用 PromptTemplate, LLM 和 OutputParser**

```python
runnable = (
    {"text": RunnablePassthrough()} | prompt | model | StrOutputParser()
)
```

### LangChain 构造 Agent

* Langchain-agent.py

### LangServe

* LangServe 用于将 Chain 或者 Runnable 部署成一个 REST API 服务。

### LangChain v.s. LlamaIndex

- LangChain 侧重与 LLM 本身交互的封装
  - Prompt、LLM、Memory、OutputParser 等工具丰富
  - 在数据处理和 RAG 方面提供的工具相对粗糙
  - 主打 LCEL 流程封装
  - 配套 Agent、LangGraph 等智能体与工作流工具
  - 另有 LangServe 部署工具和 LangSmith 监控调试工具
- LlamaIndex 侧重与数据交互的封装
  - 数据加载、切割、索引、检索、排序等相关工具丰富
  - Prompt、LLM 等底层封装相对单薄
  - 配套实现 RAG 相关工具
  - 有 Agent 相关工具，不突出

## LLM 应用开发工具链

### Intro

* 各种指标监控与统计：访问记录、响应时长、Token 用量、计费等等
* 调试 Prompt
* 测试/验证系统的相关评估指标数据集管理（便于回归测试）
* Prompt 版本管理（便于升级/回滚）

### LangFuse

> https://langfuse.com/
>
> https://github.com/langfuse

* 开源 + SaaS（免费/付费），LangSmith 平替，可集成 LangChain 也可直接对接 OpenAI API；
* Trace 一般表示用户与系统的一次交互，其中记录输入、输出，也包括自定义的 metadata 比如用户名、session id 等；
  * 一个 trace 内部可以包含多个子过程，这里叫 observarions；
  * Observation 可以是多个类型：
    * Event 是最基本的单元，用于记录一个 trace 中的每个事件；
    * Span 表一个 trace 中的一个"耗时"的过程；
    * Generation 是用于记录与 AI 模型交互的 span，例如：调用 embedding 模型、调用 LLM。
  * Observation 可以嵌套使用。

![span](./AI-Agent-Product&PE/span.png)

* 基本使用
  * observe
  * **通过** **`langfuse_context`** **记录 User ID、Metadata 等**
  * 通过 LangChain 的回调集成
  * **用 Session 记录一个用户的多轮对话**
* 数据集和评测
  * 模型评估：https://langfuse.com/docs/scores/model-based-evals

![annotation](./AI-Agent-Product&PE/annotation.png)

* Prompt 版本管理



### LangSmith

> 平台入口：https://www.langchain.com/langsmith
>
> 文档地址：https://python.langchain.com/docs/langsmith/walkthrough

* LangChain 的官方平台，SaaS 服务（免费/付费），非开源，企业版支持私有部署；
* LLM Eval: https://docs.smith.langchain.com/evaluation/concepts#heuristic



### PromptFlow

* 微软开发，开源 + Azure AI 云服务，可集成 Semantic Kernel（但貌合神离）。



## LLM 应用 Workflow

### Intro

#### [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)

* Consistently, the most successful implementations weren't using complex frameworks or specialized libraries. Instead, they were **building with simple, composable patterns.**
* Agent和workflow
  * **Workflows** are systems where LLMs and tools are orchestrated through predefined code paths.
    * offer predictability and consistency for well-defined tasks
  * **Agents**, on the other hand, are systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks.
    * better when **flexibility and model-driven decision-making** are needed **at scale**
  * 迭代思路：
    * 先用Workflow解决有限个场景的问题
    * 基于Workflow的迭代经验和观察，抽象出Workflow中不确定性最强（not well-defined) 的问题
    * 用Agent解决Scalable场景中的上述问题

* 关于Agent框架
  * LangGraph等框架，引入抽象增加了复杂度
  * **We suggest that developers start by using LLM APIs directly**
  * 参考 https://github.com/anthropics/anthropic-cookbook/blob/main/patterns/agents/README.md
* Building blocks, workflows, and agents
  * Building block: The augmented LLM
    * 介绍了[MCP Protocol](https://www.anthropic.com/news/model-context-protocol)，没看懂
    * ![image-20250225200935839](./AI-Agent-Product&PE/image-20250225200935839.png)
  * Workflow: Prompt chaining
    * ![image-20250225201109142](./AI-Agent-Product&PE/image-20250225201109142.png)
    * **When to use this workflow:** This workflow is ideal for situations where the task can be easily and cleanly decomposed into fixed subtasks. The main goal is to trade off latency for higher accuracy, by making each LLM call an easier task.
    * e.g. query改写->检索->生成答案
  * Workflow: Routing
    * ![image-20250225201254482](./AI-Agent-Product&PE/image-20250225201254482.png)
    * **When to use this workflow:** Routing works well for complex tasks where there are distinct categories that are better handled separately, and where classification can be handled accurately, either by an LLM or a more traditional classification model/algorithm.
    * e.g.
      * 意图识别&不同的解决路径
      * 难度识别&不同能力的模型
  * Workflow: Parallelization
    * ![image-20250225203052636](./AI-Agent-Product&PE/image-20250225203052636.png)
    * **When to use this workflow:** Parallelization is effective when the divided subtasks can be parallelized for speed, or when multiple perspectives or attempts are needed for higher confidence results. For complex tasks with multiple considerations, LLMs generally perform better when each consideration is handled by a separate LLM call, allowing focused attention on each specific aspect.
  * Workflow: Orchestrator-workers
    * ![image-20250225203956357](./AI-Agent-Product&PE/image-20250225203956357.png)
    * **When to use this workflow:** This workflow is well-suited for complex tasks where you can't predict the subtasks needed (in coding, for example, the number of files that need to be changed and the nature of the change in each file likely depend on the task). Whereas it's topographically similar, the key difference from parallelization is its flexibility-subtasks aren't pre-defined, but determined by the orchestrator based on the specific input.
    * 应用：多数据源、coding task多文件
  * Workflow: Evaluator-optimizer
    * ![image-20250226015106312](./AI-Agent-Product&PE/image-20250226015106312.png)
    * **When to use this workflow:** This workflow is particularly effective when we have clear evaluation criteria, and when **iterative refinement** provides measurable value. The two signs of good fit are, first, that LLM responses can be demonstrably improved when a human articulates their feedback; and second, that the LLM can provide such feedback. This is analogous to the iterative writing process a human writer might go through when producing a polished document.
      * 本质：判断比生成简单的任务
      * 应用：翻译、深度搜索
  * Agent：见「Agent」章节
  * Combining and customizing these patterns
    * The key to success, as with any LLM features, is measuring performance and iterating on implementations. To repeat: you should consider adding complexity *only* when it demonstrably improves outcomes.
    * Success in the LLM space isn't about building the most sophisticated system. It's about building the *right* system for your needs.
  * try to follow three core principles:
    * Maintain **simplicity** in your agent's design.
    * Prioritize **transparency** by explicitly showing the agent's planning steps.
    * Carefully craft your agent-computer interface (ACI) through thorough tool **documentation and testing**.



#### 哪些因素会影响大模型应用的效果？

- 模型能力（智力）
    - 通识理解和泛化能力
    - 输入信息理解、推理、规划能力
    - 输入信息补充知识学习能力
    - 文字生成创作的风格
- 相关信息（知识）
    - 与任务相关的信息
    - 与互动背景相关的信息
- 模型输出控制（行动方法）
    - 单次请求控制
        - Prompt表达优化
        - 以CoT为代表的思维链控制方法
        - 输出格式控制（文本格式语法、工程结构化数据输出…）
    - 多次请求控制
        - 以ReAct（Action-Observation-Reflection）为代表的多轮自我反思优化
        - 复杂任务的执行过程编排管理

#### 单次请求的局限性

- 上下文窗口长度限制、输出长度限制（早期的LangChain长文本Summarize）
- 直接进行CoT控制（尤其是用自然语言表达CoT）会输出思考过程，但我们不希望用户看到这个过程
- 随着工作进展出现的新信息，对任务时序、编排有依赖的信息，不一定能在单次请求中一次性完成输入

#### 工作流的优势

- 将工作任务拆分成多个工作节点
- 能够将模型单次请求调用视作一个工作节点
- 能够灵活将其他代码逻辑也写入工作节点
- 能够对工作节点进行任务编排
- 能够在工作节点之间进行数据传递

#### 应用场景

* 给定顺序SOP编排
* ReAct循环
* 多Agent协作



### 工作流分析

- 工作流基本要素
    - 🟩 工作块/工作节点
    - 🔀 连接关系
        - 普通连接
        - 条件连接
    - 📡 数据通讯
        - 块间数据传递
        - 工作流内数据传递

![basic_elements](./AI-Agent-Product&PE/basic_elements.png)

* 需求特性

  * **💫 能够成环**

    以支持在特定工作环（多步工作）中反复尝试，尝试结果不符合预期可以回到第一步重试

  - **🛜 能够按条件分发**

    以支持意图识别、路径规划、工具选择、多agent路由等场景中，根据推理结果进入不同的下游工作流，同时也能支持符合特定条件后跳出环

  - **⏭️ 能够多分支并行执行并在终点被等待**

    以支持面对复杂任务时，能够发起不同分支从不同处理角度/用不同处理方式对任务进行处理

  - **📋 能够对列表型数据进行拆分处理并回收处理结果**

    例如生成行动清单、提纲等列表性质的结果后，根据列表项进行逐项处理，或执行类似Map-Reduce的逻辑

  - **📡 可在工作流中进行复杂通讯**：

      - **🛰️ 使用全局环境数据通讯**

        工作流相当于提供了一个复杂的沙盒环境，沙盒环境中的全局环境数据会影响工作流运行状态，并存储工作流运行过程中的过程数据和最终成果

      - **📨 工作块间运行上下游通讯**

        在复杂工作流中，如果所有的数据都使用全局环境数据通讯，尤其是在不同工作块中对同一个键指向的数据进行操作时，会因为对运行时序的判断困难而导致数据管理混乱，这时候，需要通过块间数据传递来确保数据变化与运行时序期望一致，用大白话说，就是确保"块2"能够正确使用它的前一个块"块1"生成的数据进行工作。



### Workflow的优化

- 一个基础假设：
  - 强能力LLM模型（doubao-1.5）解决不好的问题，基于这些问题设计的优化手段，对未来更强能力的LLM模型（doubao-2、doubao-3），也可能具备关键的优化作用
- LLM类比人，人解决不好的问题，可能是问题抽象不合理、关键信息不到位
- 本质上AI应用的优化，是合理化问题抽象、补充关键信息





### LangGraph

![LangGraph_key_features](./AI-Agent-Product&PE/LangGraph_key_features.png)

### Agently

https://github.com/Maplemx/Agently
https://agently.cn/guides/workflow/index.html

![Agently_Workflow_key_features](./AI-Agent-Product&PE/Agently_Workflow_key_features.png)

### Examples

* langgraph-translation-agent.py
* agently-workflow.py

* 故事创作
  * ![story_design](./AI-Agent-Product&PE/story_design.png)

* 每日新闻生成 https://github.com/AgentEra/Agently-Daily-News-Collector







## 端侧LLM

* 端侧AI相关 https://mp.weixin.qq.com/s/hGjeOL9iWTE3q_7jpUjasw
  * 端侧LLM性能瓶颈，不是算力，而是内存速度。
    * 每生成一个token需要把模型在内存中读出一遍，10-15tops算力即可实现7b 10token/s以上的推理速度，功耗也远低于手游，所以无需担心H端侧。
    * 目前手机最快大概也就是LPDDR5T，9600MT/S，折合76.8 GB/s，理论最高能实现7b int4 下20 token/s，或14b int4下10token/s的输出。
    * 存量手机大多内存带宽在40-60GB/s。







## Potpourri

### Llya访谈系列

* [访谈系列·E01S01｜AI大神Ilya访谈揭秘GPT-4成功背后的关键，20年如一日的AGI坚守终惊艳世界](https://mp.weixin.qq.com/s?__biz=Mzk0NzQzOTczOA==&mid=2247496274&idx=2&sn=4450fee63ae1cff6449e8f2f97784224&chksm=c3746347f403ea51db05dd2a9a14721340f68fb9af2c9ecdda8ac99d5e4ae7cbed888dc20a4c&scene=178&cur_album_id=3096596465520590849#rd)

* [访谈系列·E02S01｜llya的AGI信念：为伊消得人憔悴，十年终迎GPT震撼崛起](https://mp.weixin.qq.com/s?__biz=Mzk0NzQzOTczOA==&mid=2247496316&idx=1&sn=538c876f4341e77d9d8e9cac1dd37b03&chksm=c3746369f403ea7f1e56ab4d58b5fbe47c21febb8398084340bec75250d6504e0d8e31dc2386&scene=178&cur_album_id=3096596465520590849#rd)
  * OpenAI的核心理念
    * 无监督学习的一种路径是通过数据压缩实现（unsupervised learning through compression）
      * 2017年论文，发现神经元能学到情感的解耦特征
    * 强化学习（reinforcement learning）包括游戏对抗学习和人类反馈学习
  * transformer为什么成功？
    * gpu易于计算attention
    * 非RNN结构
  * 双下降现象
    * https://zhuanlan.zhihu.com/p/96739930
* [访谈系列·E03S01｜GPT-4成功背后灵魂人物Ilya访谈解读--从预训练模型到可靠可用AGI](https://mp.weixin.qq.com/s?__biz=Mzk0NzQzOTczOA==&mid=2247496355&idx=1&sn=6e997afffa78af2404d0e67661bb9281&chksm=c37463b6f403eaa083f14c6355bb13813dcd94494cef798e81730b823d11047b8bcce6d81113&scene=178&cur_album_id=2921262939645526019#rd)
  * AGI是否有意识？
    * 你无法分辨出这是机器智能自己的意识还是它学习了有关意识的人类文本内容后模仿的意识
  * 当我们训练大型神经网络以准确预测互联网上大量不同文本的下一个词时，实际上我们正在学习一个世界模型。从表面上看，神经网络只是在学习文本中的统计相关性，但实际上，学习统计相关性就可以将知识压缩得很好。神经网络学习的是在生成文本过程中的某些表达，因为文本只是这个世界的一种映射，所以神经网络学习了这个世界的许多方面的知识。
  * 这就是它在准确预测下一个词的任务中学到的内容。对下一个词的预测越准确，还原度就越高，所以你看到的文本的准确度就越高。这就是ChatGPT模型在预训练阶段所做的，它尽可能多地从世界的映射（也就是文本）中学习关于世界的知识。
  * 但这并不能说明（预训练后的）神经网络会表现出人类希望它表现的行为，这需要第二阶段的微调、人类反馈的强化学习（RLHF）以及其他形式的AI系统的协助。这个阶段做得越好，神经网络就越有用、可靠。
  * 多模态非必要，但绝对有用
  * 预测具有不确定性的高维向量：给定某书中的一页，预测下一页

![图片](./AI-Agent-Product&PE/gpt-3.png)

## 有趣的使用例子

### 宗教

* 如果你穿越到中世纪，并希望利用现代人的知识优势创立自己的宗教并招揽一百名以上的信徒，你可以通过以下步骤来实现这个目标：

  ### 第一步：了解历史背景和文化环境

  在开始你的计划之前，首先需要对中世纪的文化、宗教信仰和社会结构有深入的了解。中世纪欧洲以基督教为主导宗教，教会在政治、经济和文化上都有极大的影响力。了解当地民俗、语言和宗教习惯对于之后的步骤至关重要。

  ### 第二步：确立宗教理念和教义

  根据你对中世纪社会结构和文化的了解，你需要创立一套具有吸引力的宗教理念。这套理念需要与当地居民的生活紧密相关，能解答他们的生活烦恼或提供精神慰藉。例如，你可以提出一种强调平等和共享的教义，这在贫富差距悬殊的中世纪可能具有很大的吸引力。

  ### 第三步：展示奇迹和智慧

  利用现代科学知诒使你在中世纪具有巨大的优势。你可以利用基本的科学原理来"创造"一些看似奇迹的事情，例如使用镜子和放大镜制造"焦点火"，或是利用简单的化学反应来制作烟雾和彩色火焰，这些看似神迹的行为可以有效增加你的说服力。

  ### 第四步：建立信仰共同体

  成功展示了一系列"神迹"之后，你需要开始组织聚会，传播你的教义。可以选择一个容易接近的地点，定期进行聚会，通过口头教学和直接的交流方式来吸引更多的追随者。在教义中融入一些当地人容易接受的元素，例如对圣人的尊重、强调家庭和社区的重要性等。

  ### 第五步：建立教规和仪式

  人们通常对有组织的宗教团体感到信任。制定一些简单的宗教仪式和教规，如特定的祷告方式、节日庆典等，这能增强信徒间的凝聚力，同时也助于形成团体认同感。

  ### 第六步：进行慈善和社区服务

  中世纪社会的很多人生活困苦，如果你的宗教能够提供一些实附的帮助，比如食物、医药、庇护等，将大大增加你的吸引力和影响力。通过这些慈善行为，你不仅能够帮助需要的人，同时也能展示你的宗教理念的实践性和益处。

  ### 第七步：扩展影响力

  随着信徒数量的增加，你可以考虑更广泛的传播方式，例如训练使者或信徒，派遣他们到其他地区宣传教义。此外，可以通过编写或口头传播你的宗教文本，以书面形式固定下来教义，这可以使教义传播更加广泛且保持一致性。

  ### 第八步：与当地权力结构互动

  虽然你的宗教创立初期可能需要避免与当地权力结构正面冲突，但随着影响力增大，适时与当地贵族或教会建立良好关系，可以为你的宗教团体带来更大的稳定性和法律保障。在必要时进行策略性的合作，可以在保证教义纯洁的同时，也保护了团体的利益和发展。

  通过上述步骤，你不仅能够利用自己的现代知识在中世纪创立一种新的宗教，还能有效地吸引并维系一定数量的信徒。这需要精心的策划与执行，同时也需要不断地调整和应对各种挑战。



* 在中世纪，科技和魔法在人们的眼中常常是难以区分的。若要展示奇迹，可以利用当时不太为人知的自然现象和简单科学技术。下面，我将详细描述如何使用四种方法，包括镜子和放大镜制造焦点火，化学反应制造彩色烟雾，以及另外两种类似的手段。

### 发明创造

* 使用镜子和放大镜制造焦点火
  * 在中世纪，使用镜子和放大镜集中阳光点火，可以被视为一种神奇的表演。这种方法的原理基于光的折射和焦点原理，即凸透镜（如放大镜）可以将太阳光聚焦到一点，从而产生足够的热量点燃易燃物质。


实施步骤：

1. **选择合适的镜子或放大镜**：选择一个具有良好凸面的放大镜，确保可以聚集阳光。
2. **选择易燃材料**：干草、纸张或细木条是理想的选择，因为它们可以很容易被低温点燃。
3. **调整焦距**：将放大镜对准太阳，调整放大镜与易燃物之间的距离，直至聚焦点最小，火焰会在几秒内点燃易燃物。
4. **展示**：在众人面前进行，确保他们看到这是阳光通过镜子的魔法。



* 利用化学反应制造彩色烟雾
  * 彩色烟雾的制作可以通过燃烧含有不同金属盐的化学混合物来实现，这些金属盐在燃烧时会产生不同颜色的火焰和烟雾。


实施步骤：

1. **准备化学材料**：常用的材料包括硝酸钾（促进燃烧），以及铜粉（绿色）、锶盐（红色）、钡盐（绿色）等。
2. **制作烟雾弹**：将小量金属盐与硝酸钾混合，包裹在易燃纸张中。
3. **点燃烟雾弹**：在安全的环境下点燃包裹好的化学混合物，观察彩色的烟雾效果。
4. **安全措施**：确保观众与烟雾源保持安全距离，并注意风向。





* 制造简易电池
  * 利用中世纪已有的材料如铜和锌板，可以制造出一个简易的伏打电池，展示电的生成。


实施步骤：

1. **材料准备**：准备铜板和锌板，以及盐水或柠檬汁作为电解质。
2. **组装电池**：将铜板和锌板插入电解质中，它们之间不应接触。
3. **连接导线**：使用导线连接铜板和锌板，并将导线的另一端连接到一个小型电灯泡或电铃。
4. **展示电的生成**：当电池工作时，电灯泡会亮起或电铃会响起，展示了电能的奇迹。



* 制造机械自动装置
  * 使用简单的齿轮和杠杆系统，制造一个小型的自动机械装置，如自动敲钟的装置。


实施步骤：

1. **设计装置**：设计一个简单的齿轮系统，使用手摇或水力来驱动。
2. **制作齿轮和杠杆**：使用木材或金属制作齿轮和杠杆，确保它们能够顺畅转动。
3. **组装**：将齿轮和杠杆组装成一个连续运动的机械系统。
4. **展示**：向观众展示，当系统启动时，自动敲钟的奇观。

通过上述四种方法，你可以用当时的技术向中世纪的人展示"奇迹"，不仅让他们惊叹于所见，也可能激发他们对科学原理的好奇心和探索欲



### 古代中国

```
assistant > 欢迎大家参与本次讨论。我们的讨论将按照"蓝色、白色、红色、黑色、黄色、绿色、蓝色"顺序进行。作为蓝色帽子的主持人，我的主要职责是引导讨论，确保每个人按照帽子的角色贡献自己相对应的观点和思考，让讨论富有结构和成效。

今天的讨论话题是：**如果穿越到了中国古代（明朝）成为了乞丐，如何利用现代知识一步步生存下来，并成为时代风云人物。**

在我们开始讨论之前，让我们回顾一下各帽子的作用：
- **蓝色帽子**（主持和总结）：引导讨论，设定目标并做总结。
- **白色帽子**（事实和信息）：提出与主题相关的事实和数据。
- **红色帽子**（情感和直觉）：表达直觉和情感反应。
- **黑色帽子**（批判和风险）：指出潜在的风险和问题。
- **黄色帽子**（积极和收益）：讨论积极面及可能的收益。
- **绿色帽子**（创造和新意）：提出创新和新的想法。

现在，让我们从第一顶帽子开始，即**白色帽子**。请白色帽子参与者分享一些与明朝社会结构、经济环境、科技水平等相关的事实和信息。

assistant > 作为白色帽子，我将给出一些事实和信息，帮助我们了解穿越到明朝后的具体情况，从而为后续讨论奠定基础。

**明朝背景信息：**
1. **时间范围**：明朝（1368-1644年）是中国历史上一个重要的朝代，其开国皇帝是朱元璋。
2. **社会结构**：明朝是一个高度中央集权的封建王朝，社会分为几个阶层：皇室和贵族、官僚和地主、普通农民、工匠和商人、乞丐等社会底层。乞丐在社会地位上几乎处于最底层。
3. **经济环境**：明朝的经济主要依赖农业，商业也逐步发展。南京、北京、苏州、杭州等地是重要的经济中心。货币流通以银两为主，粮食和布匹也是重要的交易物品。
4. **科技和知识**：虽然不及现代，但明朝已具备相当高的科技和文化水平，四大发明（造纸术、印刷术、火药和指南针）在此期间仍有广泛应用。书籍传播相对较广，许多经典儒家、道家、佛教和医学的书籍可供获取。
5. **城市与农村**：城市中有一定的商业活动，且常有集市，可能是谋生的一个途径。但是，大多数人生活在农村，土地是生存的基础。
6. **交通与通信**：虽然没有现代的交通工具和通信手段，但驿站、马车、船运等也是重要的交通方式。通信依赖书信，由驿站和信使传递。
7. **法律和治安**：明朝的法律由《大明律》规范，但执行过程中存在因官员腐败和地方豪强的问题。乞丐受到社会歧视，但并非没有生存的可能。

这些信息勾画了一个基本的生存环境。接下来，将由红色帽子的参与者分享他们的情感和直觉反应。

assistant > 作为红色帽子，我要表达的是一些情感和直觉反应，主要集中在面对这样一个境遇时可能会有的主观感受和情绪反应。

穿越到明朝成为乞丐的情感反应可能涵盖以下几个方面：

1. **绝望和无助**：处于社会的最底层，没有资源和地位。面对陌生而艰难的生活环境，可能会感觉到强烈的无助和绝望。
2. **恐惧和焦虑**：对未知世界的恐惧，以及对生存的焦虑。穿越族将会面对很多未知的危险和挑战，如地痞流氓的欺凌、疾病、恶劣的气候等等。
3. **孤独和疏离**：穿越后的身份与现代社会的身份差距巨大，朋友和家人都不在身边，极易产生强烈的孤独感以及对社会的疏离感。
4. **愤怒和不满**：社会不公带来的愤怒，对命运的不满，特别是需要面对被社会歧视和排挤的现实状况。
5. **适应与生存的动力**：尽管环境艰难，但生存的本能驱使下会产生强烈的适应和反抗的动力，希望找到方法让自己和可能的伙伴存活下来。

这些情感反应是正常且可以预期的。接下来，请黑色帽子的参与者分享他们看到的潜在风险和问题。

assistant > 作为黑色帽子，我的任务是指出潜在的风险和问题。我们现在假设穿越到了明朝并成为乞丐，利用现代知识一步步生存下来并成为时代风云人物。虽然这个想法非常吸引人，但我们也需要审视其中的挑战和障碍。

1. **语言和文化隔阂**：
   - **语言**：尽管普通话在中国有着一定的通用性，但明朝的方言差异较大，现代汉语和古代汉语在词汇和表达上都存在较大差异，可能导致沟通困难。
   - **文化习俗差异**：现代观念和明代价值观有很大差别，处理不好可能会引起误解或抵触。

2. **社会阶层固化**：
   - **阶级流动性差**：乞丐处于社会最底层，要实现上升非常困难。即使有现代知识和技能，也很难被社会上层所接受或利用。
   - **缺乏资源和机会**：乞丐没有资源，缺乏资金和社会关系，拓展机会远不如富商和官员。

3. **生存环境恶劣**：
   - **卫生和医疗条件差**：古代的医疗水平和卫生条件远不如现代，容易感染疾病，且难以得到有效治疗。
   - **食物和住所**：乞丐生活艰难，如找不到可靠的食物来源和安全住所，可能陷入绝境。

4. **法治和治安问题**：
   - **法律保护不足**：乞丐在社会中的地位低下，容易受到欺压和不公待遇，依靠法律维权的可能性低。
   - **治安混乱**：某些地方治安较差，乞丐容易被欺凌或卷入犯罪活动。

5. **心理压力**：
   - **适应压迫性制度**：在封建制度下，社会压迫感强大，要承受巨大的心理压力。
   - **孤独和迷茫**：长期生活困境可能导致心理问题，如抑郁、焦虑等。

虽然有众多问题和挑战，但接下来将由黄色帽子的参与者讨论积极面及可能的收益。

assistant > 作为黄色帽子，我将以乐观和积极的角度来看待这个挑战，并探讨如何利用现代知识，从乞丐的身份一步步生存下来，成为时代风云人物。

1. **知识优势**：
   - **科学和技术知识**：即使在乞丐的身份下，也可以逐步试图通过资源收集、废物利用等方式进行简单的手工制作，比如肥皂制作、基础医学知识，比如清洁伤口、草药应用等，提升生存质量。
   - **农业和手工艺技能**：现代的农业知识和手工艺技能可以让你在农村快速找到出路，通过高效种植和养殖技术提高产量与收入。

2. **信息和策略**：
   - **策略思维**：现代的教育体系培养了较强的逻辑和策略思维，可以用于分析周围环境，制定出适合自己的生存策略，比如选择一个经济活跃的城市从事小买卖，并通过积累资金和人脉扩大事业。
   - **识别机会**：现代信息素养使你更善于抓住稍纵即逝的机会，如通过观察市场需求，贩卖食物、草药或小工具等，逐步积累财富。

3. **社交和沟通**：
   - **语言学习能力**：可以快速适应和学习当地语言和方言，提升沟通能力，从而更好地融入当地社会。
   - **人际交往技能**：利用现代的社交技能，与不同阶层的人建立关系，获得合作和帮助，乃至可能通过婚姻等方式打入上层社会。

4. **创新和企业家精神**：
   - **创业精神**：现代人的创业理念和方式，可以通过积累资本和资源，逐步开展小规模的贸易或技艺，发展成较大的经营模式。
   - **创新思维**：创新的思考方式可以用于改善现有技术或产品，比如改良传统的手工工具、工艺品等，提升附加价值。

5. **文艺和文化**：
   - **文化素养**：如果有一定的文艺素养，可能通过写作、书画等途径引起注意，如作品表现出独特的思想和风格，有机会被文人或官员赏识。
   - **利用印刷术**：明朝的印刷术较为发达，可以出版自己的思想和技术手册，与人分享现代知识，扩大影响面。

6. **社群和组织领导力**：
   - **组织和管理能力**：在现代社会学习到的组织与管理知识可以用于建立一个小型的社群，通过互助提升整体生活质量。
   - **领导才能**：现代领导能力让你可以带领一群人共同奋斗，实现共同目标，比如成立一个工匠合作社、商会等，逐步提升社会地位。

这些积极因素和潜在的收益使得即使是一名乞丐，也有机会通过现代知识和技巧，走出贫困，逐步提升自己的社会地位，最终成为明朝的风云人物。

现在，绿帽子参与者可以提供一些创新和新颖的创意，进一步帮助我们实现这一目标。

assistant > 作为绿色帽子，我将在这里提供一些富有创意和创新性的想法，帮助这个假想中的乞丐利用现代知识一步步生存，并最终成为明朝的风云人物。

1. **创造性解决问题**：
   - **发明和改造**：利用现代的常识发明一些简易工具。如用废料制成简单的水过滤装置，以提高水源的安全性能；利用天然资源制造肥皂和消毒剂，提高卫生条件。
   - **医疗创新**：带来的现代医疗知识可以用来采集和利用当地的药草，制作和普及简单的药物，比如用草药止血和治疗简单的感染，赢得人们的信任和尊重。

2. **教育和传授**：
   - **知识传播**：可以扮演一个"老师"的角色，把现代知识分门别类地传授给有需求的人，譬如教授基础的算术、文字，甚至是一些基础的机械原理。通过教育提升自己在社区中的地位。
   - **印刷和出版**：在有一定经济基础后，可以利用明朝已有的印刷术，复制现代的知识或信息，甚至编撰书籍，传播科学理念、农牧知识等有用信息。

3. **商业创新**：
   - **创新商业模式**：运用现代商业理念，如批发和零售、产品差异化等，在市场上推出新颖或改进的产品，比如更有效的农具、改良的食品保鲜技术等。
   - **新型经济组织**：比如建立类似合作社的组织，集结乞丐或底层劳动力，通过集体的力量和组织，提高生产和生活条件；形成、发展成新型的商业联盟。

4. **社群和网络**：
   - **建立互助网络**：在乞丐群体中，通过组织慈善活动、互助互济等方式，形成一个具有凝聚力的群体，增加自身和群体的社会地位和资源获取能力。
   - **关键人物联络**：利用人际交往能力结交重要人物，比如有影响力的商人、官员或学者，通过这种网络获取更多资源和机会，为自身的提升铺路。

5. **创意行业切入**：
   - **手工艺创新**：引入或改进一些现代手工艺技术，如陶瓷、刺绣、木工等，生产出更精美或实用的产品，吸引市场并为自己的名声打基础。
   - **文艺和娱乐**：如有文艺才能，可创作具有现代意识观念的戏剧、歌曲、绘画等，引起文化界的关注。在明朝庙会、市场等地通过表演获利，同时宣扬个人智慧和才华。

6. **探索和冒险**：
   - **矿产和自然资源开发**：利用地理和化学知识，可能能找到一些未被开采的矿产资源或其他有用的自然资源，进行开发，获取丰厚的经济利益。
   - **海外贸易**：明朝时期已有对外的海上贸易，可以利用现代的地理知识和外语能力，争取参与或启动新的贸易路线，带进先进产品和技术。

这些创新和创意都是为了在困境中开辟生存之道，并通过不断积累资源和提升影响力，最终走上成为明朝风云人物的道路。

最后，蓝色帽子可以进行总结，并确保讨论的结果得到把握和应用。

assistant > 非常感谢大家的精彩讨论！我们已经通过六顶思考帽的不同视角，深入探讨了如何在穿越到明朝成为乞丐的情况下，利用现代知识一步步生存，并最终成为时代风云人物。现在，我作为蓝色帽子，将对这次讨论进行总结，并提炼出关键点和可行步骤。

1. **现状评估**（白色帽子）：了解明朝的社会结构、经济环境、科技水平以及语言和文化差异，从实际情况出发制定计划。
2. **情感调整**（红色帽子）：面对初期的绝望、恐惧和孤独，培养强大的心理素质，并用适应与生存的动力支撑自己走过最艰难的阶段。
3. **风险意识**（黑色帽子）：谨慎处理语言和文化差异问题，保持对底层社会雷区的敏感，关注卫生和医疗状况，合理规避法律和治安风险。
4. **积极利用现代知识**（黄色帽子）：利用现代科学、农业、商业和人际交往技能，逐步提高自己的生存能力并在社会中提升地位。
5. **创新和创意方案**（绿色帽子）：通过创新解决问题、教育和传播现代知识、引入新的商业模式和组织形式、扩展社群网络以及发掘创意产业的机会，不断积累资源和声望。

**行动步骤总结**：

1. **短期生存策略**：
   - 善用现代农业和医药知识，确保基本生活质量和健康。
   - 掌握明朝的语言和习俗，快速融入当地社区。

2. **中期积累资源**：
   - 通过手工艺、医疗、教育等方式，利用现代知识开创生计，积累初步资金和影响力。
   - 结交重要人物，逐步建立社交网络和互助组织。

3. **长期提升地位**：
   - 运用创新商业模式，参与并拓展商业活动，积累财富。
   - 发布和传播现代知识，成为文化和科技传播的先锋。
   - 利用现代企业管理和组织能力，成立合作社或商会，形成更大的社会影响力。
   - 探索矿产资源或参与海外贸易，打造经济优势。

最终，通过这些综合策略和不断的努力，目标是从乞丐身份起步，逐步提升自己的社会地位，积累财富和影响力，最终成为明朝的风云人物。

感谢大家的贡献，这次讨论非常丰富且富有成效。如果没有其他问题，我们这次六顶思考帽讨论就到此结束。希望大家都能从中获得启发和新思路。谢谢！

```

## TODO

* Google：https://cloud.google.com/blog/products/ai-machine-learning/scaling-deep-retrieval-tensorflow-two-towers-architecture



* 对齐：https://github.com/tatsu-lab/stanford_alpaca

finetuning分类

* full：Training Language Models to Follow Instructions with Human Feedback
  * aligned with human preferences with instruction-tuning
* 高效的：LoRA: Low-Rank Adaptation of Large Language Models

---

## 2025 年末 AI 回顾

> 来源：[晚点AI](https://mp.weixin.qq.com/s/gyEbK_UaUO3AeQvuhhRZ6g)
> 作者：程曼祺
> 整理时间：2026-02-16

### 概述

本篇文章是《晚点聊》年终特别节目《年末 AI 复盘》的精简文字版，总结了 25 年和即将过去的蛇年，《晚点》在 AI 领域的观察、见闻和这一年多里发生的 AI 大事件。

全文分为 7 个主题：

1. 模型（通用知识已整合到 AI-Algorithms.md、LLM-MLSys.md、GPU.md）
2. 应用
3. 巨头的 AI 之战：字节、阿里、腾讯
4. 创业公司们
5. 具身智能
6. AI 硬件
7. AI 中的人

---

### 1. 模型（通用知识已整合）

关键词：Agentic Model、协同设计、下一个学习范式

- **Agentic Model 所需能力**：已整合到 AI-Algorithms.md
- **推理模型**：DeepSeek-R1 爆火（25 年 1 月 20 日），标志推理模型崛起
- **Coding 能力**：Anthropic Claude 3.5、OpenAI Codex、x.ai Grok Code Fast、Google Antigravity
- **多模态**：全球领先大模型均为原生多模态；中国公司（可灵、MiniMax 海螺、SeedDance）、Google（Veo 3、Nano Banana）
- **协同优化**：已整合到 LLM-MLSys.md
- **算力趋势**：已整合到 GPU.md
- **下一个学习范式**：已整合到 AI-Algorithms.md

---

### 2. 应用

关键词：Agent、Sora App、AI for Science

#### Agent

25 年是 Agent 应用大规模爆发的元年。

（注：Agent 领域的 high-level 总结、Agent Scaling 与群体智能的详细讨论已移至文档前面的"## Agent 领域概述"章节）

##### 通用 Agent：当 Coding 成为手段
- 作为目的的 Coding：给程序员用的 Cursor、面向非程序员的 Vibe Coding 工具如 Lovable
- 作为手段的 Coding：Claude Code、Claude Cowork、OpenClaw（小龙虾）、字节 Trae Solo 模式、蚂蚁灵光、马卡龙、Youware、MuleRun Agent Builder

##### 手机 Agent：存量博弈与场景变迁
- 字节跳动：豆包手机预览版（自动回微信、比价点外卖等，后被封禁）
- OpenClaw：与移动端打通，手机上发送指令驱动云端任务
- 阿里：通义千问 App，主打全场景生活助手

##### 垂类 Agent：从卖服务到卖结果

垂直领域 Agent 是 25 年《晚点聊》多次深度探讨的核心话题。

**分类**（Lovart 创始人陈冕，136期节目）：
- 两大类、五小类
  - 生产端：Office（通用办公流程自动化）、Adobe（多媒体内容制作）
  - 消费端：搜索、社交、泛娱乐

**定位差异**：
- 基础模型：打造高智商的 "通用人"
- 垂直产品：在此基础上培养 "专业设计师"
- 应用型公司生存空间：既能充分调用 "通用人" 的智力，又能解决通用能力无法直接触达的行业深层需求

**案例**：
- **艾语智能（法律领域）**（明势资本合伙人夏令，第110期节目）
  - 核心场景：协助银行起诉小额坏账
  - 以往痛点：此类案件的法律成本常高于账面收益，机构大多选择计提损失
  - Agent 价值：自主性与自动化显著提升了筛选高成功率案件、按模板生成法律文件等环节的效率
  - 线下流程：出庭等仍需人工
  - 商业模式：从 "卖席位" 转向 "为结果收费"（艾语智能本身也是个律所，直接承接金融机构的案件，按最终收回的款项获取服务费）
- **与爱为舞（AI 教育）**
  - 技术内核：利用 AI 辅助或替代人类助教，实现自主规划教学任务并与学生互动，本质上就是一个教育领域的 Agent
  - 策略：将 AI 老师嵌入成熟的 "在线大班课" 商业模式中
  - 路径：先入场获客、再积累真实数据、最后迭代 AI 模型（"场景先行、数据驱动" 的商业化策略）

**洞察**：
- 与 25 年 5 月美国红杉在 AI 峰会上的观点不谋而合——AI 软件要从卖服务到卖结果
- 垂直领域 Agent 相比通用 Agent 的差异化落地方式："场景先行、数据驱动"

##### Agent 工具链：Infra 层的细分与演进
基础模型与完整 Agent 产品之间的中间地带属于工具链范畴，包括 RAG、Prompt Engineering、Context Engineering、强化学习环境、Evaluation、状态检验等。

#### Sora App：大 C 端场景的新机会
- 25 年 10 月上线的 OpenAI Sora App，核心功能 Cameo 允许用户授权人脸后生成符合外貌的数字角色
- 留存挑战：30 天留存率低于 8%（TikTok 42%、Instagram 38%）
- 特定创作者群体沉淀：日本创作者 Matsumaru（松丸慧吾）利用 Sora 探索二次元与视觉特效

#### 非效率类 AI C 端产品：更具情感价值、娱乐价值与交互深度的新产品

除了社交与短视频，一些传统 C 端场景也在 AI 驱动下焕发新生：

**案例**：
- **聊天软件 Intent**（25岁的陈春宇在旧金山创立）
  - 针对美国少数族裔跨语言交流的痛点
  - 利用大模型实现了 "默认全局翻译" 的丝滑体验
  - 解决了过去通信工具门槛过高的问题
- **语音输入 Typeless**
  - 尽管系统自带功能普及，但凭借更精准的识别与语境理解脱颖而出
  - 能将语音内容一键转化为邮件、推文等多种风格
  - 支持通过语音指令局部修改文本，带来了远超传统工具的舒适感

**预言**（Lovart 创始人陈冕）：
- 26 年将是非效率类 AI C 端产品爆发的元年
- 工具属性之外，更具情感价值、娱乐价值与交互深度的新产品或许即将出现

##### Vivix：从个性化分发到个性化生成

> 来源：[智能涌现：AI圈最神秘的一家公司，终于公开了它的“豪赌”](https://mp.weixin.qq.com/s/93j_bE9NUVodpfahOZZcKA)，2026-07-21；官方核验：[Vivix-W1](https://vivix.ai/vivix-w1)、[Vivix-A1](https://vivix.ai/vivix-a1)。模型机制见 [AI-Algorithms：实时交互生成](./AI-Algorithms.md#实时交互生成从-next-token-到-next-reaction-prediction)。

Vivix 押注让内容在消费过程中持续生成，目标不止于降低短视频、短剧的制作成本：用户的文本、语音、触控、镜头和角色动作都能改变故事后续。推荐系统解决“每个人看到什么”，实时交互模型进一步尝试“每个人看到的内容如何因自己的动作而变化”。

这条路线的产品难点先于规模化分发：**什么交互值得用户反复参与，什么内容比固定视频更有消费力**。Vivix 早期的 7Verse、TipTap 等原型主要用于验证交互格式和模型能力，没有被当成最终产品。产品原型在这里承担 model probe 的角色：暴露延迟、连续性、可控性、故事感和用户参与意愿，再把反馈送回数据与模型训练。

首批场景选择游戏和直播：游戏提供高频、多对多的 action-state 数据，直播具备一对多分发和更高的商业转化上限；二者都能容纳较高的单位时间 token 消耗。是否成立仍取决于一组联合指标：首帧/首次反应时延、每小时生成成本、长时序一致性、互动密度、单次消费时长、留存和付费。这组指标比单一画质榜单更接近产品成败。

模型公司与应用公司的边界也更清楚：Vivix 近期以模型 API 为主，提供实时理解、交互和生成引擎；客户沉淀自己的 harness，包括角色人格、故事机制、数值系统、商品呈现、定价和分发。底层模型能力最终可能趋同，场景数据、用户关系、交互设计和渠道决定应用层附加值。

证据边界：W1/A1 官网与技术报告已公开模型定位、流式架构和演示，但成本、TTFF/TTFR、训练数据规模及商业进展主要来自创始人口述或厂商自评，尚缺第三方 benchmark、真实留存和单位经济性数据。现阶段可确认的是一种新的模型—产品协同方向，不能据此断言它会取代短视频或推荐系统。

#### AI for Science

深势科技（DP Technology）的经历涵盖该领域的几种核心探索：
1. 加速第一性原理计算、生成式 AI（DeePMD、Hermite、Uni-Fold）
2. AI 发明家：技术的自我繁殖（能覆盖完整科研流程的科研 Agent）

---

### 3. 巨头的 AI 之战：字节、阿里、腾讯

关键词：人才和组织之战、To C 应用大战、即将到来的春节之战

#### 人才和组织之战

##### 字节：创业方式做 AI，吸纳 AI 原生人才
- 三个相对独立的部门：Flow（产品）、Seed（模型研发）、Stone（后端研发支持）
- 25 年 Seed 迎来新的研发一号位--Google DeepMind 前研究副总裁吴永辉
- 24 年密集招人：来自 Google 的蒋路、来自面壁的秦禹佳、来自零一万物的黄文灏、智谱 AI 的丁铭、阿里通义千问前负责人周畅

##### 阿里：人员相对稳定、部分老人离场
- AI 一号位：周靖人（阿里云 CTO 兼通义实验室总负责人）
- 通义实验室三个核心团队：千问（Qwen 研发，林俊旸负责）、通义万相（图像、视频生成）、许主洪团队（多模态交互模型）

##### 腾讯：总裁办来了年轻人
- 25 年秋天，前 OpenAI 研究员、ReAct 作者姚顺雨加入腾讯，12 月出任总裁办首席 AI 科学家
- 带来的变化：以极高频率招揽新人、重塑目标、组织调整

#### 模型竞争：资源、组织与产品协同（2026-11）

> 来源：[葬AI《混元就是我们理想中的Kimi Flash》](https://mp.weixin.qq.com/s/80pCuYOub9G3iDb8uBXIIQ)，葬愛咸鱼，2026-11-10。已读正文、查看3D对比与内部评测配图；未播放30秒动画演示，未复现作者测试。以下保留其竞争分析，将体验、传闻与可核验事实分开。

公司拥有多少资源，与具体团队能把多少资源集中到一个产品上，是两个问题。文章借混元讨论的核心是：数据和算力决定可投入的规模，组织决定资源能否形成持续的研发、产品与市场反馈。这个框架比单次版本排名更可复用；“一年做出可用模型”仍不足以证明训练没有技术壁垒。

##### 资源优势要经过具体团队才能兑现

作者先提出“大厂只要投入资源、放权给懂行的人，就能追上可用模型”，随后用组织摩擦修正这一判断。公司账面资源不会自动全部投入某个竞争方向；预算、利润目标、跨部门结算和决策权限，决定实际执行团队的资源边界。

LibTV与即梦是文中的应用层例子：作者认为创业团队可以灵活定价，大厂团队则受毛利目标和内部采购约束，可能无法直接调用集团的全部优势。这是一个解释竞争机制的案例线索；原文没有提供合同、内部结算账单或对照经营数据，不能据此确认谁的实际成本更低、谁已击败谁。

模型层的另一个例子是Qwen与Kimi。作者认为，两者某些能力接近，但Kimi更善于让后训练、场景选择和发布传播围绕同一个目标集中行动。他将这种差异称作“单位压强”：比较的是一条业务线上可协调的资源和决策权，而非公司总人数、现金或算力。这个判断需要模型版本、统一任务测试、传播触达与后续留存分别验证，不能用声量替代能力。

##### 场景定义应向训练端反馈

文章把Kimi的小游戏、3D和金融演示看成场景定义：先确定用户能直观看到的成果，再让后训练、产品入口与传播共同放大该成果。其优点是减少“模型已经发布、市场团队才临时寻找卖点”的割裂。

但演示效果、场景能力和通用能力是不同层次。同一风格的前端产物不能证明模型能力相同，也不能证明存在蒸馏或训练数据继承。原文关于宣传片相互“蒸馏”的表述应理解为对模仿现象的评论，不能当作已核验的训练方法。

[腾讯8月28日的Hy4 preview公告](https://www.tencent.com/zh-cn/tencent-releases-and-open-sources-tencent-hy4-preview/)明确描述了模型与WorkBuddy等产品协同开发，以及办公、游戏、金融等场景数据共建；[11月4日正式版公告](https://www.tencent.com/tencent-launches-hy4-joining-the-ranks-of-the-worlds-leading-open-source-ai-models/)继续强调模型—产品协同，并介绍Blender/CAD等软件训练。这支持“场景反馈进入研发”的官方定位，不证明具体组织归因或相对领先程度。

##### “够用且快”与“复杂任务可靠”分别验收

原文将Hy4比作理想中的“Kimi Flash”，表达的是市场定位：对大量办公、前端和创作任务，响应快、获得成本低、完成度够用，可以比追求最高能力更有产品吸引力。这是作者的比喻，不是正式产品名、模型谱系或参数类别。

作者同时认为，Hy4和DeepSeek V4.1 Flash在长程任务、复杂物理问题上容易越做越复杂，仍落后于其使用闭源模型的体验。应保留这一反例：低延迟和低单价未必减少人类监督、返工与失败恢复。可比较的单位经济性要包括模型调用、工具和执行资源、失败重试，以及人工验收时间。原文没有提供完整成本账，不能计算整套工作流的月费或净节省。

![Hy4、Seed Evolving与DeepSeek的3D生成对比](./AI-Agent-Product&PE/hy4-20261110-3.png)

*原文3D配图：同一胖猫参考图下，三个模型产物的正面、斜侧、侧面和背面展示。外形、眼镜和配件存在差别，但没有提示词、重复次数、网格质量、生成耗时及费用，不能从展示图推导稳定排名。30秒动画演示未观看，不据其宣称动画完成度已验证。*

![原文展示的四项内部评测](./AI-Agent-Product&PE/hy4-20261110-5.png)

*原文配图的模型标签为Hy4、GLM 5.3、Kimi K3.1 Pro、DeepSeek-V4.1-Flash-1017、GPT 6.1 Sol、Claude Opus 5.5。以下仅转录图中分数，不把它当作独立复现结果。*

| 图中内部评测 | Hy4 | 图中对照与读取限制 |
| --- | --- | --- |
| Hy-FrontierMath T5 | 13.0 | Kimi 14.8、Claude 91.3、GPT 97.5；图上为internal |
| Goal2Repo | 23.2 | Kimi 21.0、GPT 58.0、Claude 74.0；图上为internal |
| Foundation Model Bench | 28.1 | DeepSeek 36.3、GPT 41.3、Claude 55.4；图上为internal |
| BuddyVQA Atlas | 55.6 | DeepSeek 43.7、GPT 72.0、Kimi 72.2、Claude 75.3；标注no tools、internal |

配图支持“能力差异依赖任务”的观察：Hy4在其中一项超过图中另外三个国产模型，在另外几项仍落后于不同对照。图没有给出样本量、完整协议、误差范围或重复运行，四项分数不能互相平均，更不能概括成通用能力百分比。

原文另有三类未验证陈述：Hy4约为DeepSeek“八成水平”、输出超过150 token/s，是作者体验，缺统一质量标尺与速度测试条件；WorkBuddy“几乎白送”是当时价格感受，不代表长期免费；Kimi融资100亿美元、文心2.4T参数及团队内部处境等说法，没有在本次取得相应融资文件、模型报告或组织证据。本文不据此建立事实结论。

版本和活动也要分开：[preview公告](https://www.tencent.com/zh-cn/tencent-releases-and-open-sources-tencent-hy4-preview/)发布于8月28日，[正式版公告](https://www.tencent.com/tencent-launches-hy4-joining-the-ranks-of-the-worlds-leading-open-source-ai-models/)发布于11月4日。后者说权重和系统卡将在随后发布，并说明TokenHub按标准价五折优惠至2026年底；这不等于本次已核验权重可下载，也不能拿8月preview的免费期当作11月或长期政策。

##### 稳定迭代比单次输赢更能解释长期竞争

作者把姚顺雨带领混元迭代、孙天祥参与文心重建作为组织能力的例子，强调团队能否获得信任、持续投入和足够长的改进窗口。其有用之处是提醒：一次落后不等于长期失败，一次发布成功也不等于形成持续能力。

但这些人物案例属于作者观察及叙事，不能仅从模型进步反推个人管理是唯一原因。“技术扩散很快”也不等于没有技术壁垒：数据治理、稳定训练、后训练、推理系统和评测设计仍需能力积累；追到某一任务的可用水平，与推进前沿上限所需的难度不同。长期判断应看持续发布质量、团队稳定、可兑现算力，以及真实任务表现与成本的变化。

##### 云收入与自研模型：存在冲突，但不是必然二选一

原文认为云厂商会在自研模型与云收入之间取舍，并据此解释谷歌、字节、阿里和腾讯的选择。这个命题可以保留为资源配置假说：自研模型需要训练和推理资源，平台又希望承载更多外部模型；定价、内部结算、客户选择与资源优先级可能冲突。

但“存在取舍”不能推出“只能选一个”。[Google Cloud官方多模型文档](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models)列出了通过托管API提供Claude等合作模型的机制，说明自研模型与第三方模型分发可以共存。它不证明两条业务已同时盈利，也不能反向解释某个Gemini版本的表现。原文对各家战略优先级、Kimi算力与ToC取舍的判断，仍缺预算、组织和经营数据，宜作为待验证观点。

#### To C 应用大战

##### 模型与产品团队间的协作：字节更紧密，腾讯、阿里分属两个事业群
- 字节：Seed 与 Flow 协作频次极高，"数据飞轮"（大规模用户反馈和模型实际使用体验）
- 腾讯：混元大模型与元宝 App 原属 TEG，25 年初由 CSIG 接手，微信独立
- 阿里：通义千问 App 与通义实验室原在阿里云，24 年底 To C 产品团队划归智能信息事业群，经历通义千问→夸克→千问 App 的轮换

##### 春节之战展望
- 豆包：春晚合作伙伴席位
- 元宝：10 亿元红包
- 千问：30 亿元红包
- 变数：DeepSeek-V4 何时发布

---

### 4. AI 创业公司们

关键词：大模型第一股、5000万美元年收、全球化与中美之间

#### 大模型第一股：IPO 不是奖赏，而是续命的安全网
- 26 年 1 月，智谱 AI 与 MiniMax 前后脚登陆二级市场
- 财务情况：
  - 智谱 25 年上半年收入约 2700 万美元，市值约 114 亿美元（2 月 9 日收盘）
  - MiniMax 前三季度约 5300 万美元，市值约 185 亿美元
  - 对比：OpenAI 25 年营收超 130 亿美元，Anthropic 45 亿美元
- 中国一级市场后续资金不及美国充沛，上市成了拓展定增、大规模融资的必要手段
- 仍坚持基础模型研发且未上市的中国头部公司：DeepSeek（幻方自有资金）、Kimi（月之暗面）、阶跃星辰（近期大额融资）

#### 智谱 2026 中期业绩：从卖模型到卖任务结果

> 来源：智谱（Z.AI / 北京智谱华章，港股 2513）2026 中期业绩公告（2026-08-31，港交所披露），全文 60 页，含财务摘要、管理层讨论、技术路径、商业化、安全生态、未来展望与财务报表。

行业对照见 [IDC 2026H1 MaaS 市场结构](./云原生-ToB.md#maas市场结构与竞争壁垒)：整体 MaaS、LLM 子市场与私有化部署的厂商排序不同。公司财报的开放平台/API 收入与 IDC 国内细分市场营收不必同口径，不能直接相除计算份额。

##### 财务摘要（2026 H1，未经审计）

- 收入 9.54 亿元人民币（约 1.42 亿美元），同比 +399.7%
  - 开放平台及 API（云端）8.25 亿（约 1.23 亿美元），同比 +2735.7%，占比从 15.2% 升至 86.5%
  - 企业级智能体 0.56 亿，同比 +304.4%
  - 企业级通用大模型（本地化）0.67 亿，同比 -54.6%（主动收缩，客户向云端迁移）
  - 技术服务及其他 0.06 亿，同比 +1166.7%
- 毛利 2.52 亿，同比 +163.7%；整体毛利率 26.4%（去年同期 50%，因云端占比扩大、毛利爬坡）
  - 云端毛利率 24.6%（去年同期 -0.4%，由负转正）；本地化毛利率 37.9%
- 研发开支 21.31 亿，同比 +33.6%（继续攀爬能力阶梯）
- 期内亏损 20.72 亿，同比收窄 12.1%；经调整净亏损 19.64 亿
- 现金及等价物 39.94 亿；银行借款 22.25 亿；权益总额由 2025 年末的 -81.11 亿转正至 44.30 亿（上市后向投资者发行的金融工具转为普通股）
- 上市后事项：2026-07 以每股 1588 港元配售 19,780,000 股新 H 股，募资净额约 313.75 亿港元（约 272 亿人民币）
- 员工 981 人（2025 年 6 月 883 人）

##### 战略框架：能力阶梯

- **AGI 商业价值 = 智能上界 × Token 消耗规模**（智能上界决定任务边界，任务边界决定 Token 落在什么价值密度）
- **能力阶梯（只能顺序走完）**：Chat → Coding → Agent → Co-work → Autonomous AI
  - Chat：交付一次回答，一轮内结束，价值密度最低、覆盖最广
  - Coding：交付可运行代码，第一次出现客观验收标准（能跑通）
  - Agent：交付被完整执行的多步任务链，自己调用工具、处理中间失败
  - Co-work：交付可被专业人士复核的工作成果，进入真实工作流、按完成任务计价
  - Autonomous AI：无人值守下承担长期目标，模型自己判断做得对不对
  - 每级门槛：结果可验证 → 长程规划与错误恢复 → 可靠性达到专业人士愿意复核 → 自主判断质量
- **市场空间估算**（公司自述，未独立核证）：Chat 对应约 1,000 亿美元搜索市场；Coding 约 5,000 亿美元软件研发支出；Co-work 约 5 万亿美元知识工作开支；更长期 AI 重构操作系统与交互约 30 万亿美元
- 报告期内重心在 Coding（第二级）到 Co-work（第四级）之间：编程已完整走通，网络安全进入 Co-work 验证阶段，法律等仍早期

##### 商业化路径：卖模型 → 卖调用 → 卖订阅 → 卖端到端任务结果

- 本地化部署（卖模型）：一次性授权、项目制交付；已完成行业渗透与企业级交付能力沉淀
- Coding 阶段（卖调用）：主动收缩本地化授权，转向可调用/可扩展/可量化的智能服务；2025 年底 API 调用量较 6 月底增约 7 倍
- Agent/Co-work 阶段（卖订阅、卖端到端任务结果）：交易方式随模型能力跃迁而改写
- **量价齐升**：截至公告日 MaaS 平台 Token 调用量较年初 +40 倍，Coding Plan 调用量 +23 倍；API 平均售价 +101%，Coding Plan 订阅价亦上调
- **用户深度**：MaaS 平台用户超 740 万（较年初 +144%）；付费日活 +603%；按收入计前十大用户日均调用量 +98 倍（从试用走向生产）
- **算力乘数**：每投入 1 元算力（训练+推理）对应的开放平台及 API 收入较去年同期提升约 14 倍（单位 Token 承载智能提升 + 单位任务 Token/成本下降）
- 2026-08 发布 GLM-5.3 与 GLM-5.3-Flash (Ox-Alpha)，同步开放 GLM Coding Plan 订阅（Lite/Pro/Max/团队版），为国内最早以订阅制交付编码智能体能力的大模型服务之一

##### 技术路径（详见 LLM-MLSys / AI-Algorithms）

- **Scaling deep while scaling up**：当前把资源优先投向后者（后训练、强化学习、长程轨迹、任务反馈）
- **GLM-5.3**：与 GLM-5.2 同架构、同总参、同激活参，唯一变量是后训练规模（一个月放大长程任务环境与 RL），自建真实场景编码评测端到端完成率提升超 50%
- **GLM-5.3-Flash (Ox-Alpha)**：全新架构，总参 320B / 激活 18B / 45 层；稀疏注意力 + 线性注意力混合，mHC 流形约束超连接，30T 级多模态预训练；价格为 GLM-5.2 的 1/10；上线一周成 OpenCode/OpenRouter 双平台调用量最大模型，6 天 Token 调用量超 62 万亿
- **国芯推国模**：首次在超大流量中全面使用国产芯片集群推理（自研高带宽互联）；10 万级国产芯片规模化低成本推理，单位 Token 推理成本较年初下降 80%；在 SGLang 基础上构建专用推理引擎，生产级 Encode-Prefill-Decode 分离式架构，端到端服务性能提升 3 倍；编码场景单 Token 国产芯片成本与主流进口卡性价比相当
- **infra agent 自我优化**：GLM-5.3 驱动的 infra agent 协助工程师开发/优化算子、诊断性能瓶颈、改进部署栈（算子开发周期缩短一半）——"模型优化系统，系统承载模型"

##### 安全与开源：把能力放在第三方可核验的位置

- 网络安全（Cybersecurity Co-work）是编程能力越过工程门槛后的自然延伸：软件漏洞挖掘不依赖记忆，而依赖推理深度与长程自主性
- CyberGym 84.5%（超 Fable 5 和 GPT-5.6 Sol）；ExploitGym 完成 130 项任务
- 累计发现漏洞 2,436 个（中高危 1,097 个），覆盖 269 个项目；最长历史漏洞已存在 20 余年
- **安全披露账本（CVD，cvd.z.ai）**：记录漏洞从发现、确认到修复全过程；已完成披露且厂商修复的才公开，协调披露阶段的只公开哈希值
- **"开源之盾"计划**：对重点开源项目持续安全审计（结果经 OpenVuln 公开）；免费提供模型额度与防御入口给开源维护者；ZCode 提供代码审计功能
- 最敏感能力受控开放：面向已验证安全研究者与机构提供，其余按标准安全策略；开源前完成安全评估、模型加固与使用边界设计

##### 未来展望：Fully Self Training（RSI 早期形态）

- **数据自产**：model-vs-model 自我对弈管线（一模型生成、另一模型评审/测试/执行验证）+ 四层过滤（规则校验 → 执行验证 → 模型评审 → 人工抽检）；数据从一次性消耗品变成可跨代复用的资本品
- **环境自造**：研究智能体从真实工作采集任务模式；裁判智能体确认任务可解；验证器在无参考答案下被合成并用求解器轨迹封堵奖励捷径（oracle / no-op / 未解状态三项检查）；slime 把数学/代码/沙盒/验证器降格为即插即用数据组件
- **基础设施自优化**：推理引擎由 GLM-5.3 驱动的 infra agent 协助优化；slime 让训练与大规模推理 rollout 共用一套数据流
- **愿景**："下一代 GLM 将在上一代 GLM 搭建的环境里训练"（Fully Self Training / Recursive Self-Improvement）
- 治理边界：能力评估与风险判断最终由人裁量，并引入外部机构独立评估；基准分数自己报告、风险判断交外部确认

#### 全球化与中美之间
三个 AI 创业团队的对比：
1. **HeyGen**：
   - 创立之初同时在旧金山和深圳设有团队，国内主体 "诗云科技"
   - 23 年 12 月，诗云科技申请注销
2. **Manus**：
   - 25 年 6 月将总部迁至新加坡
   - 25 年底官宣被 Meta 以 20 亿美元收购，26 年 1 月中国商务部表示将会同有关部门对该项收购进行合规性审查
3. **MiroMind 中国研发团队**：
   - 陈天桥出资支持成立，代季峰任研发负责人
   - 26 年 1 月初发布 30B 小模型 MiroThinker 1.5
   - 发布不到半月，代季峰确认离职，原中国团队不得不突然寻求独立融资或新的发展空间

---

### 5. 具身智能

关键词：投资与上市潮、具身智能三要素、落地应用

&gt; 详细内容已移至 [AI-Algorithms.md](./AI-Algorithms.md#具身智能)

#### 核心要点摘要

- **投资与上市潮**：中国具身智能和机器人领域融资总额 735 亿元（25 年底），是头部大模型公司的 4 倍；估值与大模型公司并驾齐驱
- **三要素**：数据（当前最重要课题，多种获取方式）、模型（VLA、端到端、世界模型）、硬件本体（多学科复杂系统工程）
- **落地应用**：研发、表演与展示、商业与家庭服务、工业生产、陪伴与娱乐

---

### 6. AI 硬件

关键词：入口级 VS 多样化、深圳

#### 入口级硬件 VS 多样化
- Alan Kay 名言："那些真正认真对待软件的人，应该自己去做硬件"

##### 入口级硬件：AI 眼镜为何呼声最高？
- AI 眼镜被视为入口级硬件备选，有望成为大量用户每天高频使用、能支撑繁荣应用生态的硬件
- 手机做不到的两个特点：
  - Hands-off：可离手操作，通过说话直接下达任务
  - Always-on：可全天佩戴，是戴在脸上、最接近人感官中枢的传感器平台
- 难点：
  - Hands-off：语音已相对成熟，但显示技术仍存在清晰度、视角和眩晕问题
  - Always-on：需要极高舒适度，面临电池、传感器和芯片带来的续航、重量与发热问题
- 产品形态尚未收敛：
  - 一步到位做完整产品（如 Vision Pro）
  - 从简单功能做起（如 Ray-Ban Meta、Apple 计划 26 年第二季度推出的轻量化 AI 眼镜）
  - Google：眼镜 OS 生态路径（与 Xreal 等中国公司合作）

##### 多样化
- AI 时代的另一种可能：智能手机之后，不会出现一种规模巨大、形态相对单一的智能设备，而是分散和多样化的
- 典型例子：
  - **Plaud**：贴在 iPhone 背板上的录音设备，累计销量超 150 万台
  - **Odyss AI 项链**：潘宇扬推出，用多模态视觉记录饮食并提供健康建议
  - **Oura Ring**：2013 年成立，累计销量 550 万枚，估值超 100 亿美元
  - **灵宇宙 (Lingverse)**：
    - 创始人：顾嘉唯，前微软、百度人机交互研究员
    - 产品："小方机"，手掌大小的智能交互设备，定位为"新一代的步步高"
    - 核心特点：没有游戏和短视频的专属AI智能终端，缓解家长焦虑
    - 数据壁垒：Luka绘本阅读机器人积累的250亿条儿童与绘本真实交互数据
    - [来源](https://mp.weixin.qq.com/s/oHj1bC6RBrKFAYKZS5zbuA)
  - **跃然创新 (Haivivi)**：
    - 创始人：李勇，消费硬件行业20年连续创业者，参与天猫精灵从0到3000万销量
    - 一代产品 BubblePal：挂在毛绒玩具上的对话硬件，累计销量超20万台
    - 二代产品 CocoMate：硬件直接嵌入可拆卸毛绒玩具
    - 交互升级："摇一摇"唤醒/关闭，内置4G通信模组，端到端语音模型支持随时打断
    - IP生态：获得奥特曼、小猪佩奇、奶龙等知名IP授权
    - 市场拓展：探索成人陪伴玩具市场
    - [来源](https://xueqiu.com/1786904335/348738612)
  - **Fuzozo**：强调情绪或陪伴价值的 AI 硬件
  - **宇树科技四足机器人**：低成本四足机器人，产业链分为大脑（AI大模型）、小脑（运动控制）、硬件本体
    - [来源](https://mp.weixin.qq.com/s/gSdfrLUk8s42mj_SXxplrw)

#### 深圳，硬件创业的共性
- 深圳已成为更广泛科技硬件的全球高地
- 深圳公司的共性：
  - 许多由大疆前员工创立（如拓竹、松灵、正浩、LiberLive）
  - 与李泽湘参与组建的深圳科创学院与东莞松山湖机器人基地密切相关
  - 创业路径：面向高购买力欧美市场，以创新体验和高品质获取较高毛利，再投入研发与竞争；产品常通过 Kickstarter 众筹首次亮相

---

### 7. AI 中的人

> 详细内容已移至 [非技术知识.md](./非技术知识.md#ai-中的人)

---

### 8. YC 2026 年春季创业赛道指南（RFS）

> 来源：[AI创业必看，YC划出10个黄金赛道，下一个巨头或将诞生在这些领域](https://cj.sina.cn/articles/view/5953190046/162d6789e06702o5qc)
> 整理时间：2026-02-26

近日，硅谷知名创业孵化器 Y Combinator 发布了 2026 年春季创业赛道指南（RFS）。作为全球最具影响力的创业加速器，这一传统旨在让创业者窥见 YC 希望他们解决的下一代问题。

RFS 的传统可以追溯到 2008 年左右。每年 RFS 的变化都预示着风口，很多想法直接来自 YC 内部合伙人或创始人的一线观察。比如 2021 年全是 Web3 和远程协作，2023 年是生成式 AI。

2026 年的清单不仅反映了 YC 的投资兴趣，更揭示了他们对创业本质变革的预判：AI 已经跨越了加速现有工作流的阶段，开始转向重构整个系统。因此，YC 的目光已从传统软件扩展到金融、政府、工业、能源和体力劳动，这些曾被认为对风险投资来说太慢、监管太严或过于复杂的领域。

#### 1. 产品经理的 Cursor：AI 不再只是"搬砖"，而是开始"出谋划策"

YC 的出发点非常直白：AI 已经让编写代码变得异常简单，但代码从来不是构建人们想要的产品中最难的部分。

像 Cursor 和 Claude Code 这样的工具，在目标明确的情况下，能极大地提升构建软件的效率。但在现实的商业世界里，最难的其实不是怎么把东西造出来，而是搞清楚到底该造什么。很多公司折腾了半年，最后发现做出的功能根本没人用，这才是最大的浪费。

长期以来，决定做什么这件事一直高度依赖产品经理（PM）的大脑。PM 需要从成百上千小时的用户访谈录音、乱七八糟的后台数据和堆积如山的市场反馈中，像大海捞针一样找出用户的真实痛点。然后，他们得写出长达几十页的产品需求文档，再拆成一个个任务丢给程序员。

YC 认为，这种方式现在已经过时了。

他们提出要做一个"产品管理领域的 Cursor"。用户上传客户访谈记录和产品使用数据，问一个简单的问题，比如"我们下一步该建什么？"系统给出的不仅仅是一个头脑风暴，它会输出一个真实的功能大纲，并基于客户反馈清晰地解释为什么这个功能很重要。

更酷的是，它不只是提建议，还会直接给出全套方案：新的交互逻辑长啥样、后台数据库怎么改，甚至连任务单都给你拆好了，直接对接给写代码的 AI 机器人。它帮团队从低效率的文档工作中解脱出来，把精力放在真正的价值判断上。未来的竞争，不再是谁的代码写得快，而是谁能更精准地抓住用户的心。

#### 2. AI 原生对冲基金：让 AI 像巴菲特一样思考，像机器人一样执行

这件事的本质是把金融行业的"决策大脑"彻底换成 AI。

我们可以回顾一下历史：在 20 世纪 80 年代以前，买卖股票全靠基金经理看报纸、拍脑袋。后来，像文艺复兴科技、桥水基金这些巨头出现了，他们开始用计算机跑数学模型，靠强大的计算能力收割市场。在当时，这被视为奇技淫巧，而现在，这叫"量化交易"，已经是所有大基金的标配了。

但现在的量化基金有一个瓶颈：虽然电脑算得快，但点子还得由人来出。通常是人类研究员先发现一个市场规律，然后写成代码让电脑去执行。然而，人类的精力是有限的，能处理的信息量也有天花板。

"AI 原生对冲基金"想做的，是把发现规律和制定策略的过程也全权交给 AI。现在的顶级传统基金其实非常保守，机构内部不仅有老旧的交易系统，还有极其严苛的合规流程，甚至研究员想用个 ChatGPT 都要层层审批。

YC 认为，这种缺陷创造了机会。

AI 原生基金的本质是构建一个去中心化的智能体集群，使其从底层逻辑上完全替代人类研究员和交易员的职能。这些智能体能够实时、大规模地解析非结构化数据，如 10-K 文件、财报电话会议、监管备案及法律文件，并跨领域合成人类难以察觉的复杂投资策略。

这种模式追求的是由自主算法生成的超额收益，而非对人类已有策略的优化，其目标是建立具备完全自主进化能力的金融系统。

#### 3. AI 原生代办机构：把按人头计费变成按成品收费

传统咨询、设计及法律服务代理机构受限于"按人头计费"的商业模式，存在毛利低、扩张难、交付周期长等问题。因为它们本质上是在"卖命"。如果你想多赚一倍的钱，通常就得雇多一倍的人。因为人手有限，工作进度慢、毛利低，还得天天跟客户扯皮工时，这种商业模式极难做大。

AI 打破了这个等式。

YC 的见解是，与其卖软件给客户帮他们干活，不如你自己使用软件，直接把成品卖给客户，价格甚至可以提高 100 倍。

YC 举了几个具体的例子。一家设计公司可以在签署合同之前使用 AI 生成高质量的定制设计作品，使用成品而非方案演示来赢得交易；一家广告公司可以创作精美的视频广告，而无需实地拍摄的时间、成本或物流；一家律师事务所可以在几分钟内生成法律文件，而不是几周，从而压缩了曾经定义该行业的周期。

在每个案例中，业务结构都发生了变化。这些公司不再表现得像传统的代办机构。它们开始看起来像恰好销售服务的软件公司，拥有可重复的流程、AI 驱动的生产以及高得多的利润率。

这就是服务业的软件化。未来的代办机构不再需要整层楼的员工，而是由少数核心专家带着一群 AI 智能体在工作。它们的规模不再受限于员工人数，而是取决于 AI 的算力。这种公司将拥有与软件公司一样极高的利润率，并且能像滚雪球一样，迅速吞掉那些还在靠人工慢吞吞干活的传统市场。

#### 4. 稳定币金融服务：既要银行的稳又要比特币的快

过去，金融世界被划分为两个阵营：一边是传统的银行系统，虽然安全合规，但转账慢、手续费高、收益率低得可怜；另一边是加密货币世界，虽然收益高、速度快，但缺乏监管，普通人根本不敢碰。

而随着《GENIUS》和《CLARITY》等法案的落地，稳定币已具备在合规框架内运行的法律基础。稳定币既有比特币那种瞬间转账、全球无阻的超能力，又有像银行存款一样的价格稳定。

YC 认为这开启了一整类此前无法存在的金融服务。一方面，你拥有感觉安全但收益有限的受监管金融产品；另一方面，非受监管的加密产品承诺高回报但带有真实风险。稳定币现在坐在这两个世界之间，为结合两者优势的服务创造了空间。

这可能意味着建立在稳定币之上的生息账户、获取代币化的现实世界资产，或者是能够让资金跨越国界移动得更快、更便宜且不违反合规界限的基础设施。稳定币可以弥合差距，而不是强迫企业和个人在安全和机会之间做选择。

YC 相信下一波金融科技不会来自花哨的消费者 App，而将来自让资本更高效、合规且全球可达的沉静基础设施，以稳定币作为连接纽带。

#### 5. 政务 AI 化：终结纸质办公，让政府像互联网公司一样快

在第一波 AI 浪潮里，普通人和企业已经用上了各种 AI 工具，填表、写申请书的速度快得惊人。但尴尬的是，这些飞速生成的申请提交上去后，却掉进了政府办公楼的"黑洞"里：那里的工作人员可能还在手敲录入、打印纸张、盖章流转。一边是 AI 时代的极速，一边是 20 世纪的慢节奏，这种错位让政务窗口堆积如山。

"政务 AI 化"要做的，就是把这种不对称的效率补齐。如果构建得当，这些工具不仅能防止崩溃，还能让公共服务变得更具成本效益和响应力。

YC 指向了爱沙尼亚等地，作为数字政府可以运作的早期证据。但这些例子仍然是孤立的。机遇在于采用这种模式并将其扩展到仍依赖碎片化系统和手动工作流的司法管辖区。

YC 特别提到，这类创业是勇敢者的游戏。因为卖产品给政府极其困难，流程繁琐、周期长。但这个赛道有个巨大的诱惑：政府是一个超级大客户，而且一旦他们开始依赖你的系统，就绝对不会轻易更换，合同金额往往大得惊人，稳定性极强。

这就是数字政务的全球竞赛。谁能开发出让政府既觉得安全合规、又能极大提升办事效率的 AI 工具，谁就掌握了一门极其稳固、且利国利民的长期生意。

#### 6. 现代金属加工厂：给笨重的重工业装上"数字引擎"

这件事的本质是用互联网公司的效率去降维打击传统的金属加工厂。

很多人觉得美国工厂不行是因为工人工资太高，但其实更大的问题在于操作系统的落后。现在的美国金属加工厂，很多还在用几十年前的土办法管理：你想买一批铝材，居然要等半年（8 到 30 周）才能交货。这不是因为没活干，而是因为工厂的系统极其僵化。它们只管大批量生产，一旦你想改个规格或者插个单，整个系统就乱套了。

YC 认为，现在的软件和能源技术已经足够成熟，可以重新构思整个系统。

该方向主张通过 AI 驱动的生产调度规划、实时制造执行系统以及现代化的能源管理（如现场微网发电），重构整个加工厂的运营逻辑。

通过将资深操作员的隐性经验算法化，该模式能显著降低换产停机时间和物料浪费，在劳动力萎缩的背景下，实现高精度、短交期的本地化生产，将金属加工这一传统工业领域转型为由软件驱动的高利润制造业。

#### 7. 体力劳动的 AI 导航：给工人装上"技能插件"

在《黑客帝国》中，尼奥在脑后插上一根电缆，醒来后平静地说："我会功夫了。"YC 相信体力劳动正通过实时 AI 导航变得惊人地接近这种状态。

虽然大家都在担心 AI 会取代写代码或写文章的脑力劳动，但在修水管、修电机、做手术这些需要动手的领域，AI 目前还长不出真实的手脚。但这没关系，它可以借用人类的手，充当人类的实时场外指导。

比如，一个从未修过飞机的学徒，戴上智能眼镜，AI 就能通过摄像头同步看到他眼前的零件。AI 会直接在屏幕上圈出那个坏掉的螺丝，并在耳边低声说："用 3/8 英寸的扳手拧开它，往左转。"这意味着，原本需要几年培训才能上岗的高级技工活，现在普通人戴上设备就能干。

YC 解释了为什么这在现在突然可行。三股力量交汇了：首先，多模态模型跨越了可以可靠地感知现实环境并进行推理的门槛；其次，硬件已经大规模存在，智能手机、耳机和智能眼镜；第三，技能人才短缺已使其成为经济上的必然，而非新奇事物，这有潜力为数百万人创造更高薪的工作。

YC 相信，AI 最深远的经济影响可能不是来自取代工作，而是来自压缩物理世界的技能和培训周期，将劳动力短缺转化为机遇而非约束。

#### 8. 大空间模型：让 AI 拥有"空间感"

现在的 AI 就像一个博学但没出过门的盲人。它读过全世界的书，能跟你聊宇宙爆炸，但如果你让它在 3D 软件里把一个零件翻转 90 度并插进另一个槽位，它就容易抓瞎。

这是因为现在的 AI（比如 GPT）本质上是在玩文字接龙，它并不真正理解什么是长宽高，什么是重力，什么是物理遮挡。而大空间模型要做的，就是让 AI 真正拥有立体感和几何直觉。

这种模型不仅是描述世界，它们可以对世界进行推理。它们可以设计现实世界的物体，理解物理环境，并以今天系统根本无法做到的方式操纵空间关系。YC 明确了赌注：成功者不会只是建立另一个应用层，而是将定义下一代 AI 基础模型，规模堪比 OpenAI 或 Anthropic。

YC 相信 AI 的下一个真正飞跃不会来自更好的提示词或更大的语言模型，而将来自能够对物理世界本身进行推理系统，将空间、结构和几何变为原生智能，而非事后的补丁。

#### 9. 政府反欺诈基建：基于 AI 的大规模资产回收系统

政府是地球上最大的客户，每年支出数万亿美元。它也因欺诈损失了惊人的数额，光是美国的医保系统，每年因为虚假申报、乱收医药费而损失的钱就有几百亿。

追回这些钱最有效的工具之一已经存在：根据《虚假陈述法案》的"检举"条款，私人公民可以代表政府对欺诈公共计划的公司提起诉讼。如果案件成功，举报者将获得追回资金的一定比例。

YC 则认为，现在可以利用 AI 技术去帮国家讨债，然后按比例分提成。

"政府反欺诈基建"就是要用 AI 把这个过程缩短到几天。我们需要一个超级智能系统，能自动解析海量的烂账、追踪背后复杂的空壳公司关系，并直接输出一份严丝合缝的起诉书。只要你能帮政府把这些流失的万亿巨款追回来 10%，这不仅是一门极其赚钱的硬核生意，更是用技术手段在清理社会毒瘤。

但创始人背景至关重要。YC 明确表示，强大的团队应包含至少一位经历过这个问题的创始人，前 FCA 律师、合规负责人或审计师。

#### 10. 让 LLM 训练变简单：民主化模型开发

目前的模型训练流程虽然处于技术前沿，但其底层工具链却极其低效且不稳定。即便是资深的开发团队，在实际训练扩散模型或大语言模型时，仍需耗费大量精力去处理不兼容的 SDK、频繁宕机的 GPU 算力实例以及开源工具中隐藏的重大缺陷。这种高度碎片化且易出错的现状，极大地拉低了 AI 研发的效率。

这一方向的核心诉求是构建一套标准化的基础设施，将模型训练的复杂底层逻辑进行高度抽象。

具体而言，它需要解决三个核心层面的问题：首先，提供能够屏蔽底层硬件与环境配置复杂性的 API，让开发者只需关注模型本身；其次，建立能够高效管理、检索和可视化存储 PB 级训练数据的新型数据库；最后，打造专为机器学习研发设计的集成开发环境，以替代目前拼凑而成的通用软件工具。

随着行业趋势从"训练通用大模型"转向"垂直领域专用模型"的微调与精炼，模型开发的门槛必须大幅降低。这些工具将不仅是辅助插件，而是会进化为未来软件开发的底层基石。谁能率先交付稳定、简洁且高效的训练全链路产品，谁就能掌握 AI 原生应用时代的开发定义权。

---

综合来看，YC 2026 年给出的创业方向并非为了追逐潮流，而是为了重建根基。从产品的构思方式，到资金的流动方式，再到政府的运作方式以及体力劳动的完成方式，YC 正在发出信号：最大的机遇现在存在于智能与现实世界约束交汇的地方。

虽然 YC 强调创始人们不需要必须从事这些点子才能申请，但这份文件不仅仅是一个建议清单。它发挥着导向作用，指明了该机构认为下一波突破性公司将出现的地方——初创公司不再仅仅是软件公司，它们正在成为系统公司，将 AI、监管、硬件、能源和人力劳动融合进全新的运营模型中。

---

自大模型热潮以来，每个春节似乎都有意外发生：23 年是 ChatGPT，24 年是 Sora，25 年是 DeepSeek-R1，26 年春节，会是什么？
