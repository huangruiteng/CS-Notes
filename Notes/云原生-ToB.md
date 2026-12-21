## 云原生 & ToB

[toc]

## Intro

### Intro

* ToB的挑战
  * 试错成本太高。你不知道你做的东西是否有市场，跟To C不同，To C可以通过许多实际数据和指标了解应用的现状和前景。但做To B，特别是基础设施，需要花几个月甚至几年开发一个产品，之后再去市场验证，周期非常长，你很难快速试错。尤其在AI基础设施领域，用户需求的变化很大，不确定性高，试错成本也高。
* 国内ToB的挑战
  * 头部客户的用量实在是太大了，后面的腰部客户加起来还不如一个头部客户的量大。所以对云厂商来说，做一个产品把所有的腰部客户都服务好，也不如把一个头部客户服务好收益更大。
  * 上述判断侧重资源用量与收入规模。大客户是否更赚钱，还取决于议价、定制、交付和持续服务成本，不能从用量直接推到利润。应用软件的客户结构与产品化问题，见[客户结构、定制化与规模效应](#客户结构定制化与规模效应)。

* 十万台是一个企业架设服务器或者使用云服务的一个成本临界点
  * TODO "十万台的魔咒" [The Cost of Cloud, a Trillion Dollar Paradox](https://a16z.com/2021/05/27/cost-of-cloud-paradox-market-cap-cloud-lifecycle-scale-growth-repatriation-optimization/)




### Literature Review

* 早在1956年，ChristopherStrachey提出了虚拟化的概念，这是云计算一开始的理论基础。
* 在2006年8月，云计算概念第一次在互联网一个大型会议提出，由此掀开了被称为“互联网的第三次革命”，于是各大科技巨头奋起，想要占领这块具有巨大市场潜力的“新大陆”。
* 亚马逊公司是现在全世界云服务市场份额最大的公司，亚马逊公司出于其网购占有率全世界第一的情况下，就有类似“黑色星期五”的疯狂购物节，此时平时分散时间购物的人们会集中在极短的时间内在亚马逊购物，由此亚马逊必须有足够的储存空间和运算能力来处理这种“突发情况”，在平时，通过把这些多余的储存空间和算力“出租”出去，就形成了一个云服务商的一个大优势。

### 深入理解云市场

#### SaaS、PaaS、IaaS

> 再就业小酒馆 Blog http://xhslink.com/byZMGl

**AI 对云分层的补充**：MaaS（Model as a Service）把模型推理能力作为服务交付，IDC 在本次中国市场统计中将其纳入公有云 PaaS。它的竞争既取决于模型效果，也取决于算力、推理效率与企业交付；不同模态和部署方式需要分开比较。见 [MaaS：市场结构与竞争壁垒](#maas市场结构与竞争壁垒)。下方既有云市场比例来自较早材料，不与 2026 年数据混用。

![image-20221205185439684](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/tob-stack.png)

* toB软件市场的本质和趋势
  * IaaS (55%)：稳定成熟，多云融合趋势，中国电子云
  * Paas (30%)
    * 数据中台：数据的采、存、算、管、用
      * 反观国内，更多关注是数据应用价值，对应的是数据资产管理类产品或数据应用，实施部署起来更多是项目，核心竞争力是从客户学习到横向经验。
    * 智能中台：项目居多，业务形式的有AIGC
    * 连接集成平台：对标国外的MuleSoft，多指数据和应用层面的集成
      * 新型路径钉钉、飞书，点集成
    * 低代码开发平台：主要核心是流程引擎和表单引擎，会结合AI，也有人把RPA往这里面放，解决的就是定制化的问题，以及不同角色信息传导的差异问题。
  * SaaS：渲染、飞书、推荐
    * role-based
    * industry-based: 闷声发小财
* 中美企业软件差异
  * 行业维度
    * 美国是消费型社会，中国仍处于生产型社会
  * 客户维度
    * 行业整体预算大头来自国企，因多种因素更愿意买硬件
  * 人才维度
    * AI、电商、支付领域是领先者
    * 产品营销类人才较为匮乏
  * 公司维度
    * 组织支持：中国更重视销售关系，大包大揽
  * 国内做sass还是难做，saas分为行业的和通用的，创业公司能起来的以行业为主，通用的基本是大厂在做生态，高频打低频
  * [中国真的适合sass吗？](https://www.zhihu.com/question/420454515/answer/2825655168)
    * saas是为了降本增效，估值高的公司真的很多需要saas吗？（医生、律师），受众主要还是中小企业
    * 中国的中小企业：一是没有，二是代表不了先进生产力的方向，三是降本增效不容易带来优势，四是就算有竞争优势，也不好淘汰老旧企业
    * 适合国情的SaaS：大型外包，ToG
* 被宠坏的软件公司要向硬件和服务公司学
  * 要注重产品PFM（product market fit）
  * 提升每个项目毛利，保证净利的正值
  * 经济学指标
    * 扣非净利润：扣除非经常损益后的净利润
    * 毛利率=[(销售收入-销售成本)/销售收入]*100%
    * `净利率=净利润/销售收入*100%=(销售收入-销售成本-各项期间费用-税金)/ 销售收入*100%`
    * 人效比=营业收入/人员总数

![image-20221205211302189](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/tob-data.png)

#### 全局视角分析：[《为什么云厂商销售只会打折？》](https://mp.weixin.qq.com/s/lfZXEh6zJPzorI3cdcqwyg) —— 中间件、多租户等话题

> 文章写的很好，但其实我猜一开始MuseAI没想上云

* 降价，打折，优惠券
  * 0.2到0.95不等的折扣数
  * 阿里云作为唯一公开宣称盈利的厂商，2025财年第一季的 EBITA 利润率约为 8%，还不如做空调的美的利润高
  * **中国云计算被做成了无差别的大宗商品。**云厂商卖虚拟机和 CDN 的方法，同大宗商品交易所卖小麦的方法，基本差不多：价格取决于并且只取决于规格。巴西的二级小麦和乌克兰的二级小麦没有区别，阿里云的 8C16G 和 火山引擎的 8C16G 也没有区别，都被市场视作同一个SKU。这种产品的同质化使得厂商只在一个维度竞争：价格。

* 云计算缺席了客户开发过程
  * 案例：[大模型多云部署怎么玩？阿里创作平台 MuseAI 集团内外落地指南 ](https://www.sohu.com/a/848840646_355140)
  * 爱橙科技为阿里集团开发了一个内部使用的 AIGC 产品 MuseAI，部署于阿里集团的基础设施上，受到欢迎。之后他们拓展集团外用户，对后台和前端代码做了大幅度的修改，前后花了半年时间。这个过程中，云厂商 — 具体地说是阿里云 — 不仅没有帮助，甚至还对他们造成了一些困扰。
  * 云平台并非客户默认开发平台。客户集团内部有一套完整的内部中间件帮助产品团队开发部署新业务。
    * 客户的 **DB** 首选不是阿里云的 PolarDB 而是自研的 TDDL.
    * **配置管理**首选不是阿里云的微服务引擎 MSE 而是自研的 Diamond。
    * 连最基础的**存储**，客户也不用阿里云的 OSS，而选择了没有外部生态的 Pangu。
    * 客户的 **CI/CD 流水线**也不支持阿里云。
    * 我推测原文说的弹内 Schedulerx 也不是阿里云的 **Schedulerx** 服务。
    * ![image-20251007154127473](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/image-20251007154127473.png)

* 多租户服务缺位

  * MuseAI 最开始作为一个内部项目开发，只需要服务阿里员工，后来需要服务多个集团用户，团队就不得不做实现多租户系统（**Multitenancy**）。原文作者说

    > 无论采用哪种方案，都必然会面对一个问题：部分逻辑在不同环境的实现是有差异的。例如，用户体系的差异，内部通过 BUC 可以获取到用户信息，集团外可能是手机号注册等别的链路；

  * 实际上，[**阿里云的 IDaaS**](*https://cn.aliyun.com/product/idaas?from_alibabacloud=*) 正好是解决这个问题的专业服务。MuseAI 的业务代码可以不用和阿里集团的 BUC 系统直接交互，而是和 IDaaS交互。IDaaS 则把阿里集团的 BUC 视作一个[**身份提供方（IdP）**](*https://help.aliyun.com/zh/idaas/eiam/user-guide/idps/*)接入其用户池。在这个架构下，阿里集团只是 MuseAI 的多个租户之一。这样 MuseAI 不仅可以获取更高质量的用户管理系统，而且可以零开发成本的接入其他集团租户

* API管理服务、可观测性服务、安全服务缺位

  * **Agent时代下的新机会**：专注系统可观测性的 Datadog，以及深耕身份认证领域的 Okta，年收入均已突破 20 亿美元



#### 双因素增长模型

> TODO 胡贤彬的blog https://www.jianshu.com/u/350f609099e2

* 案例：阿里云HTTPDNS，0.5人运维，年几千万营收
  * 解决域名解析跳转的问题
  * 规模效应：新品收入 * 活跃用户 * 转化率
* 增长困境
  * 持续增长，理想化是天级别
  * [双因素增长模型](https://www.jianshu.com/p/842640e8a05c)：企业规模价值 = 单客价值 * 客户数量 / 营销费用^2
    * 单客价值：续约、增购
    * 客户数量：客群规模（留存）、拉新
  * 挑战1：国内私有云一次性买断的模式，大客户可持续价值低
    * “维保” 5%~15%
    * 大客户占 90% 以上营收，中长尾三年消失 90%
  * 挑战2：碎片化市场，制约“客群快速增长”
    * 研发定制化（行业/单客）：大厂人力成本高
  * 理想是标准化，否则重服务，大客户项目制（卖产品+定制化）
* 对策
  * 从“卖软件”到“卖服务”
    * 引导公有云、引导专属云（如金融云）、引导私部订阅、优先泛互行业、非泛互非核心业务上云
      * [金融云 by aliyun](https://help.aliyun.com/document_detail/29851.html)
        * 金融云是服务于银行、证券、保险、基金等金融机构的行业云，采用独立的机房集群提供满足一行两会监管要求的云产品，并为金融客户提供更加专业周到的服务。
        * 案例：众安保险
      * 泛互行业：媒体、游戏、工具等
        * 没有等保的准入要求
        * KA大部分用公有云、SMB几乎全部用公有云
        * 泛互决策上云的一个原因是上云很快，几天内就能跑起来（上云速度是一个衡量软件敏捷性的重要指标）
    * 可持续、短期营收规模小
  * 聚焦优质行业
    * 蚂蚁移动开发平台 mPaaS，先专注做金融
  * 行业解决方案“被集成”
    * 做多行业通用的PaaS
    * 行业伙伴：完成行业属性的最后一公里
    * e.g. 微软Azure，70%以上服务由“伙伴”提供
* 云上解决方案：销售驱动 & 产品驱动
  * SLG (Sales-Led-Growth)：大客户销售解决方案，做KA大单（公有云KA本质上是SLG）
    * call high
    * 技术标：差异化能力
    * 商务标：控标项是利润
    * 积累：客户关系（私域客户规模）、增购提高利润
    * Tips:
      * 倾斜泛互行业，主要使用公有云
      * 有合规要求的行业，非核心业务引导上云
      * 行业云
    * e.g. 腾讯服务拼多多
  * PLG (Product-Led-Growth)：SMB
    * 市场线索、销售线索、产品线索
    * PLG的思路，教育市场，从toc到tob，从个人到SMB到KA，先聚焦再泛化
    * e.g. Slack，个人/团队办公提效产品，特点是个人有决策权，形成用户习惯，能口碑传播

#### 新时代 AI ToB：卖给 prosumer

> 用户观点沉淀（2026-08-10），无外部链接

* 定义：AI ToB 的早期买家不再是“企业采购/KA”，而是企业内或独立开发者中拥抱 AI 的强能力个体——prosumer（professional + consumer，生产级使用者）
* 核心判断：产品与系统能力应追求得到 prosumer 的认可，而不是先追求被企业正式采购
  * prosumer 是传播与落地的起点：他们自费试用、主动推荐、把工具带进团队，最终变成企业采购的理由
  * 企业采购可以“慢”，prosumer 认可不能“慢”；产品要先让强能力个体用起来、做出成果
* 与 PLG / SLG 的关系
  * 传统 PLG 是“从个人到 SMB 到 KA，先聚焦再泛化”（Slack 路径），但默认的个人是普通办公用户
  * 新时代 AI ToB 的 PLG 起点更窄、更专业：先拿下高杠杆的 prosumer（工程师、算法、数据、设计、内容等），由他们定义工具标准
  * SLG 仍然存在，但签单只是结果；prosumer 生态是销售前端的“产品化口碑”
* 系统能力标准
  * 以 prosumer 认可为验收：API/CLI 可编程性、可观测性、可集成性、可控性、可复现性
  * 避免只做“面向采购演示的 demo 能力”：prosumer 会拆穿不可用、不可控、不可扩展的包装
  * 参考 Weights&Biases：上一代 AI ToB 里发展最好的公司，本质是先从易用的小团队/个体出发跑出 PLG 感，再成为品类心智

#### PLG 与 SLG：增长模型对照

> 结合现有笔记整理（2026-08-10）；反例视角参考 [Tech-Centric is Just as Bad as Sales-Driven](https://itamargilad.com/product-led/)

* 两种增长引擎
  * SLG（Sales-Led-Growth）：销售驱动，打 KA 大单
    * 适合客单价高、决策链长、需要定制/合规/集成服务的企业市场；公有云 KA 本质上是 SLG
    * 关键能力：call high、技术标差异化、商务标控标、客户关系积累与增购
  * PLG（Product-Led-Growth）：产品驱动，先让个人/小团队自助用起来
    * 适合低摩擦、可自助、能口碑传播的产品；典型路径：个人 → SMB → KA，先聚焦再泛化（Slack 路径）
    * 关键能力：onboarding 极短、免费/自助试用、使用习惯沉淀、从个人决策权长成企业采购
* 不是非此即彼
  * PLG 解决“从 0 到 1 获客与验证”，SLG 解决“从 1 到 N 的规模化收入与复杂交付”；成熟公司通常是混合：产品做漏斗，销售做大单
  * 反例视角：把“产品中心 vs 销售中心”当成二选一会陷入自我中心；更稳的基准是“市场中心”——持续交付价值并捕获价值，产品与销售是同一飞轮的两侧
* AI ToB 的新变化
  * 新时代 AI ToB 的 PLG 起点更窄：先获得 prosumer（企业内/独立开发者中的强能力个体）认可，再倒灌成企业采购，见上方「新时代 AI ToB：卖给 prosumer」

增长路径与收费方式是两条轴：PLG／SLG 回答谁发现、试用和购买产品；订阅、按量、预付额度回答怎样计价与收款。同一家企业可以用 PLG 获客、SLG 签大单，同时采用订阅加用量计费。两条路径最终都要接到[可核对的计量、账单与回款](#从增长路径到可核对的计费与回款)。





#### 定价与成本："下云"运动

* 《[**花钱买罪受的大冤种：逃离云计算妙瓦底**](https://mp.weixin.qq.com/s?__biz=MzU5ODAyNTM5Ng==&mid=2247488951&idx=1&sn=ad3b7b24d99728672728bde480366bd0&scene=21#wechat_redirect)》
* 下云范例
  * 《[**DHH：下云超预期，能省一个亿**](https://mp.weixin.qq.com/s?__biz=MzU5ODAyNTM5Ng==&mid=2247488498&idx=1&sn=9950b036d3ed6ed5880592bd2ce6c8f7&scene=21#wechat_redirect)》
  * 《[**B站HTTPDNS自研降本之道**](https://mp.weixin.qq.com/s?__biz=Mzg3Njc0NTgwMg==&mid=2247492578&idx=1&sn=bb87b1171165720ecdd50f58c6013ba2&scene=21#wechat_redirect)》
* 《[**云计算泥石流：下云合订本**](https://mp.weixin.qq.com/s?__biz=MzU5ODAyNTM5Ng==&mid=2247488410&idx=1&sn=e44705fce4221458244e7705258ca254&scene=21#wechat_redirect)》





### 各种概念和理念

#### IaC (Infrastructure as Code)

概念参考：https://aws.amazon.com/cn/what-is/iac/

用声明式配置描述「基础设施应该长什么样」，再由工具对照真实环境计算差异并执行变更；好处是基础设施能像应用代码一样进版本库、走代码审查、自动验证与回滚，并接入 CI/CD。

##### Terraform：声明式 IaC 的工作模型

> 来源：[Intro to Terraform](https://developer.hashicorp.com/terraform/intro)、[State](https://developer.hashicorp.com/terraform/language/state)、[State Locking](https://developer.hashicorp.com/terraform/language/state/locking)、[Modules](https://developer.hashicorp.com/terraform/language/modules)、[Lifecycle](https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle)、[Terraform vs. Alternatives](https://developer.hashicorp.com/terraform/intro/vs)、[OpenTofu FAQ](https://opentofu.org/faq/)。

* **三阶段工作流 Write → Plan → Apply**：写声明式配置；`plan` 对比「真实基础设施 vs 配置」生成执行计划，说明将要创建 / 修改 / 销毁什么；批准后 `apply` 按依赖顺序执行。配套命令：`init`（拉 provider 与 module）→ `validate` / `plan` → `apply`，回收用 `destroy`。
* **声明式 + 不可变取向**：写的是终态而不是步骤，diff 与依赖排序交给 Terraform 计算——例如改 VPC 属性同时调整其中 VM 数量时，会先重建 VPC 再扩缩 VM；同一份配置可在多环境重复执行，减少手工操作带来的漂移。
* **Provider / Resource / Data Source**：provider 是某个平台 API 的适配插件（registry 上已有大量现成 provider，也可自写）；resource 表示受管对象，data source 做只读查询；provider 地址与版本在 `required_providers` 中声明，实际解析结果写入 `.terraform.lock.hcl`。
* **State 是整套模型的支点**：Terraform 把「配置对象 ↔ 真实资源」的映射存进 state（JSON），它既是环境的事实来源，也是 diff 的依据。官方要求把它放在支持**状态锁定与访问控制**的远程 backend（Consul、HCP Terraform 等；S3 backend 传统上依赖 DynamoDB 表做锁），不要进普通版本库、不要手改文件——修改走 `terraform state`、`import`、`moved` 等受控入口；state 中可能包含密钥等敏感值。
* **漂移（drift）与 plan 的语义**：`plan` 会先刷新真实状态再比对，因此任何绕过 IaC 的控制台手改都会显示成待修正差异；「唯一事实源」成立的前提是没人绕过程序改基础设施。
* **模块与复用**：module 把一组资源封装成可复用单元（本地或 registry），对外只暴露 `variable` / `output` 接口；「一份配置多环境」通常靠 module + 变量 + 独立 state/backend 实现。
* **依赖与并行**：资源之间的引用自动构成依赖图，互不依赖的资源并行创建；需要人为约束顺序时用 `depends_on`。
* **生命周期控制**：`lifecycle` 元参数决定重建与保护策略——`create_before_destroy`（先建后删，减少重建空窗）、`prevent_destroy`（防误删）、`ignore_changes`（容忍真实环境中被外部修改的字段）。
* **常见坑**：state 并发写（必须锁定）；用 `count` 按下标索引，增删元素时引用漂移（优先 `for_each` + 稳定 key）；把密钥写进配置或 state；手工改线上资源造成 drift；把 Terraform 当配置管理工具用（装包、下发配置文件属于 Ansible 这类工具的职责）。
* **生态与替代**：HashiCorp 把 Terraform 从开源协议切到 BUSL 后，社区分叉出 **OpenTofu**（现由 Linux Foundation 项目托管、MPL-2.0、与 Terraform 保持兼容）；此外 Pulumi（用通用语言写 IaC）、AWS CDK（语言 + CloudFormation）、Crossplane（把云资源做成 K8s CRD 持续调谐）、Ansible（过程式配置管理）各占不同位置。
* **托管形态**：不想自己维护 state 与运行环境，可以用 HCP Terraform（原 Terraform Cloud）/ Terraform Enterprise；自建则要自己解决远程 backend、锁、凭据管理与 CI 集成。

##### 厂商实现示例：火山引擎 cc 版本 Terraform

火山引擎基于 CCAPI 自动生成 `volcenginecc` provider（与旧 `volcengine` provider 完全独立），官方推荐 cc 版本；provider 声明、AK/SK 环境变量与资源命名规律（`volcenginecc_<产品>_<资源>`）见 [了解 cc 版本的 Terraform](https://docs.volcengine.com/docs/6706/2275239?lang=zh) / [快速安装和使用 Terraform](https://docs.volcengine.com/docs/6706/2275240?lang=zh)。

#### CNCF (Cloud Native Computing Foundation) 的定义

* 概念：在公有云、私有云和混合云等新型动态环境中，构建和运行可弹性扩展的应用。
* 技术：包括容器、服务网格、微服务、不可变基础设施和声明式 API。
* 效率
  * 基础设施标准化
  * 业务框架抽象化（无状态服务、离线训练任务）
  * 规范流程自动化
  * 交付形态一致化
* 成本
  * 秒级弹性
  * 按需分配
* 未来：containerd + kata + 裸金属





## 云厂商调研

### 定价

#### 机器规格定价

* aws

https://aws.amazon.com/cn/ec2/instance-types/



### 服务能力

#### APM (Application Performance Management)

* [回到网易后开源 APM 技术选型与实战 - 李乐](https://www.infoq.cn/article/apm-pinpoint-practice)
  * 思想源自 Dapper
  * Pinpoint 实战
* [国内首个开源全链路压测平台 Takin](https://cloud.tencent.com/developer/article/1852614)
* [Oracle APM](https://www.oracle.com/manageability/application-performance-monitoring/)

##### APM用于探测服务性能退化 (Paper)

> 《Studying the Effectiveness of Application Performance Management (APM) Tools for Detecting Performance Regressions for Web Applications: An Experience Report》

APM tools处理regression test的缺点：1）mining approaches少；2）定位问题慢，需要manual work；3）难拓展

detect performance anomalies:

* Baseline-based Approach
* Threshold-based Approach
  * Percentage deviation threshold
  * Standard deviation threshold
  * Fixed threshold

Case Study Setup:

* simple mining approaches 是否能满足基础的监测功能
* injected regressions
  * Excessive Memory Usage Regressions: 1) unreleased resources and 2) inefficient use of streams.
  * High CPU Utilization Regressions
  * Inefficient Database Use Regressions: 1) Excessive Data and 2) One-by-one Processing

6.Discussion

6.1 More Mining Approaches are Needed for Reducing Manual Effort

6.2 APM Tools should Provide Better Data Aggregation and Summarization

#### 定制内核功能

* aliyun
  * https://help.aliyun.com/zh/alinux/product-overview/alibaba-cloud-linux-overview?spm=a2c4g.11186623.0.0.6ada55623xzX9G



## 云的基础设施

### Intro

#### 应用和基础设施的关系

> https://mp.weixin.qq.com/s/lfZXEh6zJPzorI3cdcqwyg

* 阿里云的张瓅玶先生提出：应用和基础设施应全面解藕。
  * ![image-20251007172921716](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/image-20251007172921716.png)
  * 阿里巴巴的应用上云前仍然存在应用和基础设施耦合问题，由于采用自建软件基础设施，配置管理、发布升级、监控观测、流量治理等与业务应用耦合在一起，对于运维效率、研发演进效率和稳定性都带来了挑战。我们在上云过程中看到，实现标准的云基础设施和业务应用的全面解耦，将会带来全面的研发运维效率提升。
* 笔者无法赞同。恰恰相反，**大多数团队开发云原生系统时候, 不再区分基础设施和应用代码**：
  1. 把基础设施作为代码管理，此即为 Infra as Code。工具有 Terraform，AWS CDK 和 Kubernetes 的 YAML。尽量避免手动在控制台修改配置。
  2. 利用 CI/CD 把基础设施代码和应用代码的变更用同一个流程管理起来。举例来说， URL **https://magong.se/api/todos** 的域名 magong.se 可能取决于基础设施代码的 DNS 部分，路径 api 取决于基础设施代码的 API Gateway部分，而路径 todos 则取决于应用层代码。对一个良好的 CI/CD 来说， 修改基础设施代码和应用代码，没什么区别，无非就是又一次部署而已。
  3. 管理应用代码的 Dev 也管理基础设施代码。由于 DevOps 的演进，目前大多数云原生开发团队已经没有专门的运维组了。Infra 也是 Dev 在管理。
  4. 我和我的朋友们把这种基础设施和应用的耦合更推进一步，SealOS 的方海涛主张[**《**](https://mp.weixin.qq.com/s?__biz=Mzg5ODkwNTc2Ng==&mid=2247488841&idx=1&sn=ab06e5d17b33f7fcdef9de140fdbe99a&scene=21#wechat_redirect)[**云本应该就是操作系统**](https://mp.weixin.qq.com/s?__biz=Mzg5ODkwNTc2Ng==&mid=2247488841&idx=1&sn=ab06e5d17b33f7fcdef9de140fdbe99a&scene=21#wechat_redirect)》， ClapDB 的李令辉主张《[**云是一台新电脑**](https://mp.weixin.qq.com/s?__biz=Mzg2MDYzOTUzMA==&mid=2247483706&idx=1&sn=68768543f49c6f853043ef5c10abb864&scene=21#wechat_redirect)》。在这个范式下，应用调用云 API 和调用 Syscalls 是类似的。没有人会说要解耦应用和操作系统，同理，也不应该提倡解耦应用和基础设施。

#### Borg, Omega, and Kubernetes

https://skyscribe.github.io/post/2019/07/21/from-borg-to-kubernetes/

https://www.wired.com/2015/09/google-2-billion-lines-codeand-one-place/

Borg was built to manage both long-running services and batch jobs

Omega was driven by a desire to improve the software engineering of the Borg ecosystem.

Kubernetes is accessed exclusively through a domain-specific REST API that applies higher-level versioning, validation, semantics, and policy, in support of a more diverse array of clients.

CONTAINERS

两个重要概念：the runtime isolation and the image

* user-facing jobs reserve more resources
* containers cannot prevent interference in resources that the operating-system kernel doesn’t manage, such as level 3 processor caches and memory bandwidth
* containers need to be supported by an additional security layer (such as virtual machines) to protect against the kinds of malicious actors found in the cloud
* a modern container includes an image

APPLICATION-ORIENTED INFRASTRUCTURE

* This shift of management APIs from machine-oriented to application oriented dramatically improves application deployment and introspection.
* 容器不止利于production，同样有益于development
* The key to making this abstraction work is having a
  hermetic container image that can encapsulate almost all of an application’s dependencies into a package that can be deployed into the container.
* containers's generic APIs
  *  the health check uses a user-specified HTTP endpoint or exec command that runs inside the container.)

典型工作负载对象通过 ObjectMetadata、Spec、Status 分别表达身份、期望与观察结果；并非每种 Kubernetes 资源都具有 spec/status 结构。

* 基于可观察状态的控制循环，降低不同 controller 之间对直接调用和执行顺序的依赖；Kubernetes 本身仍依赖 controller 持续调谐。见 [Controller：声明式目标如何落到实际状态](#controller声明式目标如何落到实际状态)。
* The design of Kubernetes as a combination of microservices and small control loops is an example of control through choreography—achieving a desired emergent behavior by combining the effects of separate, autonomous entities that collaborate. This is a conscious design choice in contrast to a centralized orchestration system, which may be easier to construct at first but tends to become brittle and rigid over time, especially in the presence of unanticipated errors or state changes.
* 声明式API

THINGS TO AVOID

* Don’t make the container system manage port numbers
* Don’t just number containers: give them labels
* Be careful with ownership
* Don't expose raw state

SOME OPEN, HARD PROBLEMS

* Configuration
  * configuration需要，但考虑到separation of computation and data，它的复杂度应该有限度
* Dependency management

### docker

* [docker container run](https://phoenixnap.com/kb/docker-run-command-with-examples)
  * [docker build and run](https://www.freecodecamp.org/news/docker-easy-as-build-run-done-e174cc452599/)
  * [network模式](https://loocode.com/post/docker-network-ru-men-yong-fa)
    * host/none/bridge
    * `docker inspect bridge`
    * `-P`选项Docker会把Dockerfile中的通过EXPOSE指令或`--expose`选项暴露的端口随机映射到临时端口
    * [Docker容器访问宿主机网络](https://jingsam.github.io/2018/10/16/host-in-docker.html)
      * `ip addr show docker0`
      * `host.docker.internal`

#### cgroup

##### cgroup基础

[一篇搞懂容器技术的基石： cgroup](https://segmentfault.com/a/1190000040980305)

* cgroup 的主要作用：管理资源的分配、限制；
* namespace 的主要作用：封装抽象，限制，隔离，使命名空间内的进程看起来拥有他们自己的全局资源；
* Chroot的安全性问题：sudo下，程序在当前目录和系统原本的根目录下可进行切换
* Linux VServer 应用程序：针对 "chroot-again" 类型的攻击没有很好的进行安全保护
* cgroup 主要限制的资源是：
  - CPU
  - 内存
  - 网络
  - 磁盘 I/O
* cgroup 主要有两个组成部分：
  - core - 负责分层组织过程；
  - controller - 通常负责沿层次结构分配特定类型的系统资源。每个 cgroup 都有一个 `cgroup.controllers` 文件，其中列出了所有可供 cgroup 启用的控制器。当在 `cgroup.subtree_control` 中指定多个控制器时，要么全部成功，要么全部失败。在同一个控制器上指定多项操作，那么只有最后一个生效。每个 cgroup 的控制器销毁是异步的，在引用时同样也有着延迟引用的问题；
* cgroup核心文件
  * cgroup.type
  * cgroup.procs
  * cgroup.controllers
  * cgroup.subtree_control
  * cgroup.events
  * cgroup.threads
  * ...

* 跨 cgroup 迁移进程是一项代价昂贵的操作并且有状态的资源限制（例如，内存）不会动态的应用于迁移。因此，经常跨 cgroup 迁移进程只是作为一种手段。不鼓励直接应用不同的资源限制。
  * 当一个进程 fork 出一个子进程时，该进程就诞生在其父亲进程所属的 cgroup 中。

* cgroups
  * 当明确提到多个单独的控制组时，才使用复数形式 “cgroups” 
  * cgroups 形成了树状结构。（一个给定的 cgroup 可能有多个子 cgroup 形成一棵树结构体）每个非根 cgroup 都有一个 `cgroup.events` 文件，其中包含 `populated` 字段指示 cgroup 的子层次结构是否具有实时进程。所有非根的 `cgroup.subtree_control` 文件，只能包含在父级中启用的控制器。
  * **子节点 cgroup 与父节点 cgroup 是否会存在内部进程竞争的情况呢**？
    * 当然不会。cgroup v2 中，设定了非根 cgroup 只能在没有任何进程时才能将域资源分发给子节点的 cgroup。简而言之，只有不包含任何进程的 cgroup 才能在其 `cgroup.subtree_control` 文件中启用域控制器，这就保证了，进程总在叶子节点上。

* 委派和迁移
  * 跨 cgroup 迁移，从委派中，我们可以很明确的得知跨 cgroup 迁移对于普通用户来讲，是有限制条件的。即，是否对目前 cgroup 的 “cgroup.procs” 文件具有写访问权限以及是否对源 cgroup 和目标 cgroup 的**共同祖先的 “cgroup.procs” 文件具有写访问权限**。

* cgroups 的资源分配模型：
  - 权重 - (例如，cpu.weight) 所有权重都在 [1, 10000] 范围内，默认值为 100。按照权重比率来分配资源。
  - 限制 - [0, max] 范围内，默认为“max”，即 noop（例如，io.max）。限制可以被过度使用（子节点限制的总和可能超过父节点可用的资源量）。
  - 保护 - [0, max] 范围内，默认为 0，即 noop（例如，io.low）。保护可以是硬保证或尽力而为的软边界，保护也可能被过度使用。
  - 分配 - [0, max] 范围内，默认为 0，即没有资源。分配不能被过度使用（子节点分配的总和不能超过父节点可用的资源量）。


```shell
➜  ~ docker run --rm -d  --cpus=2 --memory=2g --name=2c2g redis:alpine 
e420a97835d9692df5b90b47e7951bc3fad48269eb2c8b1fa782527e0ae91c8e
➜  ~ cat /sys/fs/cgroup/system.slice/docker-`docker ps -lq --no-trunc`.scope/cpu.max
200000 100000
➜  ~ cat /sys/fs/cgroup/system.slice/docker-`docker ps -lq --no-trunc`.scope/memory.max
2147483648
➜  ~ 
➜  ~ docker run --rm -d  --cpus=0.5 --memory=0.5g --name=0.5c0.5g redis:alpine
8b82790fe0da9d00ab07aac7d6e4ef2f5871d5f3d7d06a5cdb56daaf9f5bc48e
➜  ~ cat /sys/fs/cgroup/system.slice/docker-`docker ps -lq --no-trunc`.scope/cpu.max       
50000 100000
➜  ~ cat /sys/fs/cgroup/system.slice/docker-`docker ps -lq --no-trunc`.scope/memory.max
536870912
```

##### cgroup 资源限制

* https://docs.kernel.org/scheduler/sched-bwc.html

  * cpu.cfs_period_us：设置了每个周期的时长（默认100000us

  * cpu.cfs_quota_us设置了每个周期最多可以用的cpu数量（例如200000us）则表示在每个周期内可以使用两个cpu

  * 在k8s层面：cpu.cfs_quota_us/cpu.cfs_period_us == pod的cpu limit（也就是grafana面板里面 CPU Core (limit) 这个指标）

![1280X1280 (1)](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/cpu-stat.png)

##### [namespace技术](https://segmentfault.com/a/1190000041096866?utm_source=sf-similar-article)

* cgroup namespaces

  * Cgroup namespace 是进程的 cgroups 的虚拟化视图，通过 `/proc/[pid]/cgroup` 和 `/proc/[pid]/mountinfo` 展示。
  * 使用 cgroup namespace 需要内核开启 `CONFIG_CGROUPS` 选项。可通过以下方式验证：`grep CONFIG_CGROUPS /boot/config-$(uname -r) --> CONFIG_CGROUPS=y`

* cgroup namespace 提供了一系列的隔离支持：

  - 防止信息泄漏（容器不应该看到容器外的任何信息）。
  - 简化了容器迁移。
  - 限制容器进程资源，因为它会把 cgroup 文件系统进行挂载，使得容器进程无法获取上层的访问权限。

* 一些类型：cgroup、ipc、network、mount

* init 进程

  * 我们都知道在 Linux 系统中有一个进程比较特殊，所谓的 init 进程，也就是 PID 为 1 的进程。
  * 前面我们已经说了每个 PID namespace 中进程号都是从 1 开始的，那么它有什么特点呢？首先，PID namespace 中的 1 号进程是所有孤立进程的父进程。其次，如果这个进程被终止，内核将调用 `SIGKILL` 发出终止此 namespace 中的所有进程的信号。 **这部分内容与 Kubernetes 中应用的优雅关闭/平滑升级等都有一定的联系。**
  
  * 最后，从 Linux v3.4 内核版本开始，如果在一个 PID namespace 中发生 `reboot()` 的系统调用，则 PID namespace 中的 init 进程会立即退出。**这算是一个比较特殊的技巧，可用于处理高负载机器上容器退出的问题。**
  
* setns(2) 调度：进程只能从父 PID namespace 调度到 子 PID namespace 中

* time namespaces

* user namespaces

* UTS namespaces

* Namespaces API

  * clone(2)

  * unshare(2)

  * setns(2)

* 关键目录

  * /proc/[pid]/ns/

  * /proc/sys/user 目录下的文件记录了各 namespace 的相关限制。当达到限制，相关调用会报错 error ENOSPC 

#### docker.file

* ENV PATH=/usr/lib/bin:${PATH}
  * ENV ABC abc

* [Docker磁盘空间不足如何解决](https://blog.csdn.net/weixin_39505820/article/details/121850984)
  * /var/lib/docker
  * /etc/docker/daemon.json

#### Container 权限技巧

* 常见权限问题：
  * 容器内用户权限不足
  * 挂载卷权限不匹配
  * 需要访问宿主机资源

* 权限控制技巧：
  ```shell
  # 使用非 root 用户运行容器
  docker run --user 1000:1000 myimage
  
  # 挂载时指定权限
  docker run -v /host/path:/container/path:ro myimage  # 只读
  docker run -v /host/path:/container/path:z myimage   # SELinux 标签
  
  # 添加特定权限
  docker run --cap-add NET_ADMIN myimage  # 添加网络管理权限
  
  # 禁用所有权限后按需添加
  docker run --cap-drop all --cap-add CHOWN myimage
  ```

* 安全最佳实践：
  * 最小权限原则
  * 避免使用 --privileged
  * 使用用户命名空间隔离
  * 定期扫描容器镜像漏洞

#### docker-compose

```
docker-compose up -d
```





#### [Docker and the PID 1 zombie reaping problem](https://blog.phusion.nl/2015/01/20/docker-and-the-pid-1-zombie-reaping-problem/)

* Docker does not run processes under a special init process that properly reaps child processes, so that it is possible for the container to end up with zombie processes that cause all sorts of trouble. 

* Docker also does not do anything with syslog so that it's possible for important messages to get silently swallowed, etcetera.

* 问题原理：

  * Unix Process的概念：each process has a parent except for the top-most process.

    * init process, started by the kernel when you boot your system
    * this init process is responsible for starting the rest of the system, such as starting the SSH daemon, starting the Docker daemon, starting Apache/Nginx, starting your GUI desktop environment, etc. Each of them may in turn spawn further child processes.

  * Process terminiate时发生什么

    * "defunct process", also known as a "zombie process".
      * processes that have terminated but have not (yet) been waited for by their parent processes.
    * Unix is designed in such a way that parent processes must explicitly "wait" for child process termination, in order to collect its exit status
    * "reaping": 直到parent process系统调用wait_pid，zombie process才消失
    * e.g.  if bash terminates then the operating system will send a SIGCHLD signal to sshd to wake it up. Sshd notices this and reaps the child process.

  * init process -- PID 1

    * 动机：
      * orphaned process的含义是，Parent process终止，没有wait子进程即结束
      * 需要一个进程来 "adopt" orphaned child processes
    * **the operating system expects the init process to reap adopted children too**.
    * Pretty much all daemon software [expect that daemonized child processes are adopted and reaped by init](http://stackoverflow.com/questions/881388/what-is-the-reason-for-performing-a-double-fork-when-creating-a-daemon).

  * Why zombie processes are harmful

    * 占用内核资源：consume a slot in the kernel process table, and if this table fills, it will not be possible to create further processes

  * 和docker的联系：docker container不是一个完整的init system，需要用户自己确保zombie process被正确reap

  * 解决思路：利用bash的fully init system的能力

    * ```
      方案一：CMD ["/bin/bash", "-c", "set -e && /path-to-your-app"]
      ```

    * 问题：无法传递SIGTERM信号，只能传递SIGKILL signal. SIGKILL cannot be trapped, so there is no way for processes to terminate cleanly

      * Suppose that the app you're running is busy writing a file; the file could get corrupted if the app is terminated uncleanly in the middle of a write.
      * 为什么需要考虑SIGTERM的传递？ 因为docker stop是发送这个信号

    * 方案二：

      * ```
        #!/bin/bash
        function cleanup()
        {
            local pids=`jobs -p`
            if [[ "$pids" != "" ]]; then
                kill $pids >/dev/null 2>/dev/null
            fi
        }
        
        trap cleanup EXIT
        /path-to-your-app
        ```

    * 问题：the init process must also *wait* for child processes to terminate, before terminating itself

    * 最终实现：https://github.com/phusion/baseimage-docker/blob/rel-0.9.16/image/bin/my_init

* 最佳实践：https://forums.docker.com/t/what-the-latest-with-the-zombie-process-reaping-problem/50758/2
  * Docker-compose默认开启 init: true





### Kubernetes

![kubernetes](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/kubernetes.png)

**Kubernetes 架构核心组件**

* ETCD: 存储 K8S 对象
* API Server：API 入口
* Scheduler：任务和资源调度中心
* Controller Manager：对象控制中心
  * 运行多种内置控制循环，不断驱动实际状态趋近用户指定的 Spec；controller 也可以独立运行
  * e.g. 无状态服务的升级、扩容、回滚
* Kubelet：计算节点 
  * 单机层面的agent，负责容器的生命周期管理、单机维度的资源管控
  * 会和其它可拓展插件 (Networking, Container Runtime) 协同



**一切皆对象 (Object)**

先通过 API 保存对象预期状态（Spec），控制循环再持续观察并推动实际状态趋近目标，回报 Status（声明式架构）。Status 是观察结果的报告，与 Spec 不是同一种结构，也可能有延迟。资源不足或依赖失败时，目标可能暂时无法实现。机制见 [Controller](#controller声明式目标如何落到实际状态)。

**基本对象** 

* Pod：最小调度单元，可包含多个 container
* Deployment：无状态服务的抽象
* Node：机器资源抽象
* CRD：自定义业务形态扩展



有状态服务

* 多分片：给每个pod分配shard id
* 持续存储：本地盘/远程盘



#### Controller：声明式目标如何落到实际状态

来源：[Kubernetes Controllers](https://kubernetes.io/docs/concepts/architecture/controller/)、[API Concepts](https://kubernetes.io/docs/reference/using-api/api-concepts/)、[Finalizers](https://kubernetes.io/docs/concepts/overview/working-with-objects/finalizers/)、[Operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/)。实现对照固定为 Kubernetes **v1.32.3**、controller-runtime **v0.20.4** 与 client-go **v0.32.3**，用于说明机制，不代表当前最新版本。

**Controller 是围绕某种资源运行的反馈控制循环：读目标与现状 → 判断差距 → 做必要动作 → 再观察。**一次 Reconcile（调谐）只是循环中的一次检查，不要求一次调用完成部署，也不要求系统永远静止。收敛依赖于目标可实现、调谐能继续被触发、依赖最终可用，以及不同控制器没有持续互相覆盖。

**先保存 desired state，再执行调节，最后回报 observed state。**这句话把持久化意图、落实动作与报告事实分开：

| 环节 | 谁做、保存什么 | 为什么这样安排 |
| --- | --- | --- |
| 保存 desired state（期望状态） | 用户、API 客户端或上层控制器通过 API Server 持久化 `spec`，如 `replicas: 3` | 目标独立于执行进程存在；控制器重启后仍能找回“应该做到什么”。API 写入成功只确认目标已保存 |
| 执行调节（reconcile） | 控制器读取目标与实际状态，通过子资源或外部 API 推动变化 | 每轮重新判断差距，动作应可安全重试；创建请求被接受不等于资源已经可用 |
| 回报 observed state（观察状态） | 相应控制器或节点组件把已观察到的数量、conditions、错误等写入 `status`；适用时注明 `observedGeneration` | 用户和其他控制循环据此判断进展；不能把期望值直接抄成完成结果 |

例如，目标是 3 个可用副本，目前只有 1 个：先保存目标 3，再由各控制循环补齐资源；状态按实际观察报告当前可用数量，可能从 1 → 2 → 3，也可能因故障一直停在 1。**“最后回报”不意味着等全部成功才写 status**：执行期间也要报告进度或失败，调节前同样需要观察现状。Status 是有延迟的观测快照，下一轮仍须检查相关对象或外部系统。

这个顺序让恢复有据可依：目标已保存但尚未执行，下轮可以重新发现差距；动作已成功但报告未写入，下轮应查询并认领已有结果，避免重复创建。它跨越多个组件和多次 API 调用，**并不是一个原子事务，也不自动保证 exactly-once**。具体故障窗口与幂等手段见下文。

以 Deployment 希望运行 3 个副本为例，责任沿对象链分开：

| 角色 | 负责什么 |
| --- | --- |
| Deployment controller | 管理 ReplicaSet 和滚动更新，把副本目标分配给新旧 ReplicaSet |
| ReplicaSet controller | 根据自己的副本目标与受控 Pod 集合，创建或删除 Pod 对象；Pod 被删后补建 |
| Scheduler | 为尚未调度的 Pod 选择 Node，写入绑定结果 |
| kubelet | 在所分配的节点上通过容器运行时落实 Pod，报告状态；按重启策略处理容器退出 |
| API Server / etcd | 前者提供受校验和权限控制的对象 API，后者持久化控制面数据；控制器通常经 API Server 读写 |

因此，“有 3 个 Pod 对象”与“有 3 个可用副本”不同；镜像拉取失败、探针失败或调度失败，要在对应环节处理。Deployment controller 不直接在机器上启动容器。多个小循环通过对象协作，形成上层目标的实现路径。

##### 从事件到调谐：Informer、Workqueue 与 Reconcile

下面是 client-go / controller-runtime 常见结构的简化示意；外部系统的变化还可以通过 webhook 或轮询入队。

```mermaid
flowchart LR
    API[API Server 中的对象] -->|List / Watch| CACHE[Informer 本地缓存]
    CACHE -->|变化通知| MAP[映射到受影响的主对象]
    MAP -->|namespace/name| Q[Workqueue 去重与重试]
    Q --> R[Worker 执行 Reconcile]
    CACHE -->|读取目标与关联对象| R
    R -->|创建、更新、删除对象| API
    R -->|报告 status| API
    R -->|必要时调用| EXT[外部系统 API]
    EXT -->|查询实际状态| R
```

- **List / Watch**：先建立对象集合，再接收变化；连接断开可以重连，历史版本失效（`410 Gone`）时重新列举并继续观察。事件流不充当必须逐条消费的业务日志。新版客户端也可能用流式初始化建立集合，不能把某条传输流程当成 controller 的定义。
- **Informer / Lister**：Informer 维护本地缓存，Lister 从缓存查询，减少直接访问 API Server。缓存最终一致；同一对象看到的状态可跳过中间版本，但保留已看到版本的顺序，不保证不同对象间的全局顺序。普通 resync 可重新通知缓存中的对象，不等于每次重新从服务端拉全量。参见 [SharedInformer 契约](https://github.com/kubernetes/client-go/blob/c106b23895edc59ff05c65770a17e6a6d3caee66/tools/cache/shared_informer.go#L40)。
- **Event handler**：快速计算“谁需要重新检查”，不要在回调里执行慢任务。子对象变化通常映射回主对象：例如 Pod 状态变化触发其所属 ReplicaSet 的检查；自定义控制器也需建立自己的依赖映射。
- **Workqueue**：典型队列放对象 key，合并重复请求并交给 worker。排队期间同一 key 多次变化，可合并为一次检查；不能用通知数量代表业务动作次数。
- **Reconcile**：根据 key 重新读取所需状态，决定要做什么。[默认 Request](https://github.com/kubernetes-sigs/controller-runtime/blob/0f7927c52ef41f261195054ec7f01902357e2c33/pkg/reconcile/reconcile.go#L47)仅含 namespace/name，不含旧对象、新对象和事件类型。读取结果仍可能来自缓存，“重新读”不等于强一致读。

这叫 **level-based reconciliation（按当前状态调谐）**：目标从 3 → 5 → 2，等 worker 真正执行时已经看到 2，就围绕 2 处理；无须机械重放“先加 2，再减 3”。如果每一次变化都是不可省略的业务义务，应另用持久任务或事件记录建模。

[client-go 队列](https://github.com/kubernetes/client-go/blob/c106b23895edc59ff05c65770a17e6a6d3caee66/util/workqueue/queue.go#L234)用 `dirty` 和 `processing` 两个集合处理一个容易漏掉的场景：`Get(key)` 后标记正在执行并清除 dirty；执行期间再次 `Add(key)`，只重新标 dirty；`Done(key)` 发现 dirty，就把它再入队。因此同一队列遵守 Get/Done 协议时，同一 key 不会同时交给两个 worker，又不会漏掉执行期间发生的新变化。**这不是跨进程锁，也不保证副作用恰好一次。**

controller-runtime 的返回值控制后续调度，见固定版本的 [Reconciler 契约](https://github.com/kubernetes-sigs/controller-runtime/blob/0f7927c52ef41f261195054ec7f01902357e2c33/pkg/reconcile/reconcile.go#L104)：

| 返回 | 含义 |
| --- | --- |
| 空 Result，`nil` | 本轮没有主动重排要求；后续变化仍可触发，不代表永久完成 |
| `RequeueAfter: d`，`nil` | 安排延时检查，适合外部操作尚在进行；期间有事件仍可更早触发 |
| 非 `nil` 普通 error | 按队列的限速／退避策略重试；同时返回的 Result 被忽略 |
| `TerminalError` | 该次错误不触发自动退避重试；不是永久封禁这个 key，后续事件仍可再入队 |

重启时内存队列会丢失，控制器依靠重新观察对象恢复待做工作；必须配置足够的 watch、映射或轮询，不能假设任何遗漏都会自动修好。高层框架通常管理 `Done` 与重试状态清理；直接写 client-go worker 时，`Done` 结束本轮占用，限速队列的 `Forget` 清除该 key 的退避记录，两者不能互相替代。

##### 对象协议与失败恢复

| 字段／机制 | 实际含义与易错点 |
| --- | --- |
| `spec` / `status` | 前者描述期望，后者报告实际观察；API 写入成功不等于资源已 Ready。只在内容实际改变时更新 status，避免自触发的无效循环 |
| `metadata.generation` | 期望状态的代次，具体递增规则依资源类型而定；不是所有对象写入的流水号 |
| `observedGeneration` / conditions | 控制器说明状态基于哪一代期望，例如 `Ready=True` 却基于旧 generation，不能证明新配置已就绪。写在顶层 status 还是各条 condition 里依 API 设计；并非所有资源都有相同结构 |
| `metadata.resourceVersion` | 对象版本和并发控制依据。带旧版本更新可能收到 `409 Conflict`，需要重新读、重算；把它视为不透明值，不拿它充当业务序号。普通 Patch 不自动提供所需的并发保护，应明确版本或字段前置条件 |
| `metadata.uid` | 对象这一次生命期的身份；同 namespace/name 删除重建后 UID 改变。外部资源关联与幂等键不能只依赖名字 |
| labels / `ownerReferences` | labels 用于选择与分组，ownerReferences 表达归属并参与垃圾回收；标签相同不自动构成所有权。操作前核对实际 owner，避免接管或删除别人的资源 |
| `deletionTimestamp` / `finalizers` | 删除意图与删除前必须履行的条件；finalizer 是标记，由对应控制器完成工作，不是 API Server 自动执行的脚本 |

generation 与 condition 的定义可核对 [ObjectMeta / Condition](https://github.com/kubernetes/apimachinery/blob/59e9003f02d6f0c8fff53719a7a0604ec82ee9a9/pkg/apis/meta/v1/types.go)。`observedGeneration` 只说明报告对应的代次，仍需结合 condition 的类型、真假和具体语义判断是否达标。

**缓存可以暂时落后，但“缓存没看到”不能直接推出“应该再创建”。**幂等是重复检查仍趋向同一结果，要落实为具体保护，不能只依赖最终一致性。[controller-runtime FAQ](https://github.com/kubernetes-sigs/controller-runtime/blob/0f7927c52ef41f261195054ec7f01902357e2c33/FAQ.md)给出的办法可与版本控制一起理解：

| 场景 | 保护机制 | 缓存落后时怎样工作 |
| --- | --- | --- |
| 创建有稳定身份的对象 | 确定性命名＋服务端唯一性约束 | 两次都创建 `app-2`，第二次收到 `AlreadyExists`；核对 owner UID 与用途后继续调谐。类似数据库唯一键，不能把别人的同名对象当成成功 |
| 创建使用生成名字的对象 | expectations：记录尚未观察到的创建／删除 | 上一批预期未满足时暂缓副本增删，等待缓存追上，避免根据旧数量再补一批 |
| 修改已有对象 | 携带 `resourceVersion` 的条件更新 | 用旧版本更新被拒绝，收到 `409 Conflict` 后重读、重算；Patch 也须明确所需前置条件 |

ReplicaSet 的例子：目标 3、缓存只有 2 → **先记“待观察创建数 = 1”，再创建** → 创建成功但缓存未更新，暂缓增删 → Informer 观察到新 Pod，计数归零并重新入队 → 缓存已有 3，无须再补。先记账可避免通知早于登记；等待期间仍可更新 status。源码对应 [ExpectCreations](https://github.com/kubernetes/kubernetes/blob/32cc146f75aad04beaaa245a7157eb35063a9f99/pkg/controller/replicaset/replica_set.go#L587)、[CreationObserved](https://github.com/kubernetes/kubernetes/blob/32cc146f75aad04beaaa245a7157eb35063a9f99/pkg/controller/replicaset/replica_set.go#L405) 与 [SatisfiedExpectations 门禁](https://github.com/kubernetes/kubernetes/blob/32cc146f75aad04beaaa245a7157eb35063a9f99/pkg/controller/replicaset/replica_set.go#L696)。

expectations 是控制器实现的内存记账，controller-runtime 不会自动提供这层保护；需处理请求失败、重启和通知异常。该版本设有 [5 分钟过期](https://github.com/kubernetes/kubernetes/blob/32cc146f75aad04beaaa245a7157eb35063a9f99/pkg/controller/controller_utils.go#L70)，过期后再次检查可以放行，避免永久等待。**它不保证副本数任何时刻都不超量**；短暂偏差仍可能发生，后续调谐再纠正。

必要时可绕过本地缓存查询 API Server，但“查询 → 写入”之间仍有并发窗口，直接读不能替代唯一身份、条件写入或幂等键。判断缓存方案时追问：**旧读会触发什么副作用、由谁拒绝重复或过时的动作、剩余偏差能否接受并修复？**副本数可以收敛；扣款等副作用需要执行端提供持久幂等或事务保证。

下面是需要外部资源的自定义控制器结构示意，省略具体 API；所有读取、ensure、persist 失败都应返回 error，不继续执行后续步骤。这不是可直接部署的实现：

```text
Reconcile(key):
    obj = read(key)
    if NotFound: return success             # 其余读取错误应返回 error
    if obj.deletionTimestamp is set:
        if ourFinalizer exists:
            ensure external resource absent # 可重复、核对所属 UID
            if cleanup still pending: return RequeueAfter
            persist removal of ourFinalizer # 只移除自己负责的 key
        return success
    if ourFinalizer is absent:
        persist ourFinalizer                # 创建外部资源前先保存清理责任
        schedule another check; return
    actual = observe owned children / external resource
    ensure desired state using obj.spec and stable operation identity
    report observed result and its generation in status
    if operation still pending: return RequeueAfter
    return success
```

删除路径是 `DELETE → 标记 deletionTimestamp → 控制器清理 → 移除 finalizer → 对象最终删除`，还须满足其他 finalizer 和删除宽限期。删除开始后不能再补加 finalizer，因此要在产生需清理的副作用之前持久化它。清理 API 失败可以重试；“外部资源已经不存在”应按成功处理。Finalizer 不能保证外部清理一定成功，控制器失联或依赖不可用都可能令对象长期 Terminating。

| 故障窗口 | 应保留的设计能力 |
| --- | --- |
| Kubernetes 创建请求超时，不知道是否成功 | 按稳定身份重新查询并核对归属；超时不等于未执行 |
| 外部创建成功，写 status 前进程崩溃 | 外部 API 支持按稳定幂等键重试，或能按对象 UID 找回结果；status 里的“未完成”不能证明外部没执行。API 与外部服务之间没有天然的原子事务 |
| 两个控制器修改同一字段 | 明确字段所有权，处理冲突并重算；持续互相覆盖是设计冲突，增加重试无法解决 |
| 删除外部资源成功，移除 finalizer 前崩溃 | 再次清理应安全，确认不存在后继续移除；避免因 NotFound 卡住删除 |
| controller 多副本与 leader 切换 | leader election 降低重复工作；[client-go 明确不保证 fencing](https://github.com/kubernetes/client-go/blob/c106b23895edc59ff05c65770a17e6a6d3caee66/tools/leaderelection/leaderelection.go#L17)。旧执行者的外部请求可能仍在途，必要时由目标系统校验 fencing token／epoch，并保留幂等保护 |

**CRD 定义资源类型，CR 是该类型的对象，controller 实现行为；Operator 则把应用运维知识编码进一个或多个控制循环。**例如数据库 Operator 还需要理解备份、升级顺序、主从切换，而不只是替用户创建一个 StatefulSet；并非每个 controller 都需要 CRD，也不是安装 CRD 就会自动运行调谐。

复习时沿一个问题走完整链路：“目标 3 个副本，删掉 1 个 Pod 后，谁观察、谁入队、谁补建、谁调度、谁启动？”再推演两个窗口：“创建成功但响应丢了”“外部资源删完但 finalizer 未移除”。能解释为何下一轮不会乱建、漏清理或误报 Ready，才抓住 controller 的核心。测试应断言最终状态与副作用约束，不机械断言 Reconcile 次数；`envtest` 可以验证 API 行为，但默认不会替你运行全部内置控制器或真实外部服务。

#### 云原生联调：从声明配置到真实行为

**联调的核心是逐层核对构建产物、集群声明、Pod 有效状态和真实运行行为。** 构建成功不代表部署正确，部署成功不代表应用已加载新配置，入口成功也不代表整条业务链路通过。

##### 控制面与数据面

```text
控制面：操作者身份 → Kubernetes API → 配置对象与工作负载声明
                                     ↓ 控制器 / kubelet 落实
数据面：业务客户端 → 网关 → Service / 服务网格 → 业务 Pod → 下游服务
```

控制面管理 Secret、ConfigMap、镜像、探针和发布状态，也提供对象、事件与日志查询；数据面承载实际请求，Pod 使用自身运行时凭据访问下游。

[kubeconfig](https://kubernetes.io/docs/concepts/configuration/organize-cluster-access-kubeconfig/) 保存集群地址、上下文和身份配置，短期有效的通常是其中引用的令牌或证书。**操作者凭证过期，不会自动删除已创建的对象或停止服务**：控制器和 kubelet 使用各自身份继续工作，业务流量也通常不依赖操作者的凭证。失效的是操作者后续访问 API 的能力；Pod 自身凭证的有效期需独立管理。

##### 配置对象与更新语义

| 对象 | 职责 |
| --- | --- |
| Secret | 保存 API Key、Token、证书等敏感数据，由工作负载通过引用使用 |
| ConfigMap | 保存路由、功能开关等非敏感配置 |
| Deployment / Rollout 等工作负载对象 | 声明镜像、资源、探针及配置引用，决定 Pod 如何创建和更新 |

Secret 的 `data` 字段使用 Base64 编码，**编码不等于加密**；保护仍依赖最小权限、RBAC、审计和静态存储加密。凭据通过 `secretKeyRef` 或卷提供，避免进入代码、发布参数和日志。[Secret 文档](https://kubernetes.io/docs/concepts/configuration/secret/)

配置更新要区分三种情况：

- **环境变量**：不会随 Secret / ConfigMap 更新自动刷新，通常通过滚动重建 Pod 生效。
- **`subPath` 文件挂载**：不会接收对应配置对象的自动更新，通常需要重建 Pod。
- **普通配置卷挂载**：文件最终会更新，但有传播延迟；应用还必须支持重新读取或热加载，文件变了不代表内存配置已变。

仅修改 Secret / ConfigMap 内容通常不会自动触发 Deployment 滚动更新；应明确配置变更如何触发重建或应用重载。[ConfigMap 更新语义](https://kubernetes.io/docs/concepts/configuration/configmap/#mounted-configmaps-are-updated-automatically)

##### 路由与四层验收

一次调用依次受到**环境入口、实例选择、应用内部路由和下游身份授权**约束。它们是组合条件，不是一个“切环境”开关；凭据主要决定访问权限，有时也决定租户或资源范围。

| 层次 | 核验依据 | 常见错位 |
| --- | --- | --- |
| 构建产物 | 代码 revision、镜像 digest、Chart 版本与 values | 镜像来自功能分支，Chart 仍来自默认分支 |
| 集群声明 | 目标集群 / namespace、工作负载模板、配置引用与路由规则 | 新代码配了旧开关或缺少 Secret 引用 |
| Pod 有效状态 | 当前 Pod 的实际镜像、挂载文件、非敏感环境变量与应用加载版本 | 配置对象已更新，进程仍使用旧值 |
| 真实运行行为 | 关联 ID、目标 Pod 访问记录、下游完成事件与业务结果 | 网关接受请求，却进入默认实例或在请求转换阶段失败 |

排障从失败所在层建立证据：Pod 直连下游成功只证明该路径可用，不能排除业务代码的协议转换、凭据选择或响应解析错误；日志命中目标字符串，还需确认它来自输入回显、异常消息还是实际输出。以结构化事件、明确字段和请求关联 ID 证明行为，避免仅靠全文搜索。检查配置时只输出非敏感字段，不直接打印全部环境变量或 Secret。

##### 热修复与可重建修复

**运行时持久**是当前集群状态能继续工作；**声明持久**是源配置能够在下一次发布后重建同样状态。两者需要同时成立。

完整修复顺序：恢复当前有效状态 → 回写 Git / Chart / 发布平台的配置来源 → 验证下一次滚动发布仍能重建并通过业务验收。只修改 Pod 可能被工作负载控制器替换；只修改集群声明，则可能被 GitOps 自愈或后续发布覆盖。普通 Kubernetes 控制器不会自行读取 Git，覆盖取决于实际配置所有者和调和机制，见 [GitOps 与 ArgoCD](#gitops--argocd)。

#### 节点隔离与调度治理：Cordon、Taint / Toleration 与 Drain

节点出现硬件故障、网络异常或需要停机维护时，Kubernetes 通过三个正交原语完成“拉警戒线 → 语义污点隔离 → 排空迁移”，防止故障机器变成反复拉崩后续作业的“黑洞节点”：

| 机制 | 本质与常用命令 | 对新 Pod 与存量 Pod 的影响 |
| --- | --- | --- |
| **`Cordon`** | 拉警戒线（`kubectl cordon <node>`），将节点标为 `SchedulingDisabled`（底层自动加 `node.kubernetes.io/unschedulable:NoSchedule` 污点） | **不再派发新 Pod**；该节点上**正在运行的存量 Pod 保持不动** |
| **`Taint` / `Toleration`** | 给节点贴带**语义原因 + 排斥力度**的污点（如 `kubectl taint nodes <node> gpu-fault=xid48:NoSchedule`） | 普通工作负载一律被挡在门外；**只有显式声明匹配 `Toleration`（容忍）的特权 Pod（如硬件巡检、压测或日志采集 DaemonSet）才允许调度上来** |
| **`Drain`** | 排空节点（`kubectl drain <node> --ignore-daemonsets`），先隐式 `Cordon` 再按驱逐 API 优雅逐出普通 Pod | 触发外层控制器（Deployment / StatefulSet / 训练调度器）在健康节点或热备池重建工作负载 |

**`Taint` 的三种 `effect` 力度**：
- **`NoSchedule`**：硬排斥新 Pod，存量 Pod 不驱逐；
- **`PreferNoSchedule`**：软排斥，调度器尽量避开，无可用节点时仍可调度；
- **`NoExecute`**（最强）：既拒绝新 Pod，也**立即驱逐**当前节点上未声明匹配 `Toleration` 的存量 Pod（可配合 `tolerationSeconds` 设宽限期）。

**标准故障隔离与恢复链路**（如大规模 GPU 训练集群发现坏卡/真 Straggler，见 [GPU 集群容错自愈闭环](./GPU.md#千卡集群-step-time-毛刺与-nccl-watchdog-超时排障决策树)）：
1. 监控探针（如 DCGM / Watchdog）判定节点异常 → 立即 **`Cordon` + 打带具体故障码的 `Taint`**（挡住所有业务作业，同时放行带 `Toleration` 的诊断探针上机复检）；
2. 执行 **`Drain`** 优雅驱逐在跑训练 Pod，由上层编排器从热备池拉起替补节点并从最近 Checkpoint 恢复；
3. 硬件复检或换卡验收通过后，执行 `kubectl uncordon <node>` 并移除故障 `Taint`，重新放回生产调度池。

#### k8s with MLSys

* Persia: https://github.com/PersiaML/tutorials/blob/main/src/kubernetes-integration/index.md
  * [nats operator](https://github.com/nats-io/nats-operator)、mounting volumes、image、configure resources/envs

#### kubectl

```shell
 kubectl get pods
 kubectl get pods -l psm=xxx
 kubectl exec -it xxxxx (-n $namespace) bash
 kubectl cp $container:$path $local_path
 kubectl describe pod $pod_name
 
 kubectl logs -f $pod_name -n $namespace
```

##### 查看pod所在CPU

```shell
kubectl exec -it $pod_name bash
cd $(echo /sys/fs/cgroup/cpu/$(cat /proc/self/cgroup |grep cpu,cpuacct|awk -F':' '{print $NF}'))
cat cpu.cfs_period_us 
cat cpu.cfs_quota_us 
cat cpu.stat
```

### 镜像

#### [火山引擎基于 Dragonfly 加速实践](https://mp.weixin.qq.com/s/NTgMiUZYLaLs_LmlbWZ3pA)

* 术语
  * **ECS**：是一种由CPU、内存、云盘组成的资源集合，每一种资源都会逻辑对应到数据中心的计算硬件实体。
  * **CR**：火山引擎镜像仓库服务。
  * **VKE**：火山引擎通过深度融合新一代云原生技术，提供以容器为核心的高性能 Kubernetes 容器集群管理服务，助力用户快速构建容器化应用。
  * **VCI**：火山一种 Serverless 和容器化的计算服务。当前 VCI 可无缝集成容器服务 VKE，提供 Kubernetes 编排能力。使用 VCI，可以专注于构建应用本身，而无需购买和管理底层云服务器等基础设施，并仅为容器实际运行消耗的资源付费。VCI 还支持秒级启动、高并发创建、沙箱容器安全隔离等能力。
* 千台集群，秒级启动
* 细节
  * 基于机器学习的多场景自适应智能 P2P 节点调度, 为当前下载节点选择最优父节点。

#### docker镜像大小

* [如何给 Docker 镜像瘦身？](https://www.infoq.cn/article/tbiwieu87e*wkunvjdwm)
  * 中间层: docker image history my_image:my_tag

### 多租户系统

多租户隔离同时覆盖业务数据、管理权限与旁路副本。主库访问受限，不代表控制台、迁移任务、日志或支持附件具有同样的租户边界；需独立验证低权限角色不能取得管理能力、跨租户请求被拒绝，以及临时授权失效后不能继续访问。结合公开事件的证据边界与防御审查见 [云数据库的控制平面与旁路数据安全](./Security-Privacy-Cryptography.md#云数据库的控制平面与旁路数据安全)。

#### 阿里云 IDaaS

[**阿里云的 IDaaS**](*https://cn.aliyun.com/product/idaas?from_alibabacloud=*) 正好是解决这个问题的专业服务。MuseAI 的业务代码可以不用和阿里集团的 BUC 系统直接交互，而是和 IDaaS交互。IDaaS 则把阿里集团的 BUC 视作一个[**身份提供方（IdP）**](*https://help.aliyun.com/zh/idaas/eiam/user-guide/idps/*)接入其用户池。在这个架构下，阿里集团只是 MuseAI 的多个租户之一。这样 MuseAI 不仅可以获取更高质量的用户管理系统，而且可以零开发成本的接入其他集团租户

### API Gateway

一般来说，云原生团队开发 Web 服务，都先定义 API，然后再去实现。API 是前端和后端以及不同的后端服务之间的合约。没有这个合约的话，团队只能依靠口头约定 URL，HTTP 方法，参数和返回值，沟通成本非常高。

《阿里 API 网关最佳实践》: *https://static-aliyun-doc.oss-cn-hangzhou.aliyuncs.com/download%2Fpdf%2F68134%2F%25E6%259C%2580%25E4%25BD%25B3%25E5%25AE%259E%25E8%25B7%25B5_cn_zh-CN.pdf*

API网关灰度发布最佳实践: *https://static-aliyun-doc.oss-cn-hangzhou.aliyuncs.com/download%2Fpdf%2F68134%2F%25E6%259C%2580%25E4%25BD%25B3%25E5%25AE%259E%25E8%25B7%25B5_cn_zh-CN.pdf*



### 存储

#### 对象存储TOS

##### tosutil

> [tosutil 概述](https://www.volcengine.com/docs/6349/148775)

火山引擎 TOS 官方命令行工具，用于本地与 TOS 之间的批量数据处理（上云、下载、自动化脚本集成）。

| 类型 | 命令 | 描述 |
|------|------|------|
| 常用 | `ls` | 列举桶/对象/分片上传任务 |
| | `mkdir` | 创建文件夹 |
| | `du` | 计算桶内对象和分片大小与数量 |
| | `mb` | 创建新桶 |
| | `cp` | 上传/下载/复制对象 |
| | `setmeta` | 设置对象元数据 |
| | `stat` | 查询桶或对象属性 |
| | `rm` | 删除桶/对象/分片上传任务 |
| | `share` | 创建对象授权码，通过授权码列举或下载 |
| | `set-acl` | 设置桶或对象的预定义访问策略 |
| | `mount` | 将存储桶挂载为本地文件系统目录 |
| 辅助 | `config` | 查看/更新配置文件 |
| | `probe` | 测试上传及下载速率 |
| | `netdig` | 一键式网络诊断（仅 Linux/macOS） |
| | `hash` | 计算文件哈希值 |
| | `fcp` | 复制本地文件或文件夹 |
| | `clear` | 删除断点记录文件，执行云端清理 |
| | `ping` / `connect` / `traceroute` / `curl` | 网络诊断与 HTTP 请求 |

##### Rclone 访问 TOS
  * [rclone官网](https://rclone.org/docs/)
    * copy
      * `--s3-no-head-object`
      * `rclone copy testdir volces-tos:bucket-demo`  将文件夹内所有文件放到tos
    * ls, lsd, lsl
      * `rclone $远程连接:$一级桶`
    * `rclone sync testdir volces-tos:bucket-demo/testdir`
    * size
    * check
      * `--size-only`：只比较文件大小。
      * `--download`：下载远程文件并对比。
  * `~/.config/rclone/rclone.conf`

```shell
curl -O https://downloads.rclone.org/rclone-current-linux-amd64.zip
unzip rclone-current-linux-amd64.zip
cd rclone-*-linux-amd64

sudo cp rclone /usr/bin/
sudo chown root:root /usr/bin/rclone
sudo chmod 755 /usr/bin/rclone

sudo mkdir -p /usr/local/share/man/man1
sudo cp rclone.1 /usr/local/share/man/man1/
sudo mandb

rclone ls remote:path # lists a remote
rclone copy /local/path remote:path # copies /local/path to the remote
rclone sync -i /local/path remote:path # syncs /local/path to the remote
```

```
[tos]
type = s3
provider = Other
access_key_id = AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
secret_access_key = AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
region = cn-beijing
endpoint = BBBBBBBBBBBBBBBBBBBB
force_path_style = false
disable_http2 = true
no_check_bucket = true

rclone lsd tos:
touch README.txt
rclone copy README.txt tos:ABC --s3-no-head-object
```



#### 托管 MongoDB 服务对比（VolcEngine / 阿里云 / AWS）

* 火山引擎
  * 版本支持：4.2/4.4/5.0/6.0
  * 架构支持：副本集集群、分片集群
  * 规格支持：单规格族（32 分片）
  * 功能：较为丰富
  * AI：暂无
  * 参考：https://www.volcengine.com/

* 阿里云
  * 版本支持：4.4/5.0/6.0/7.0/8.0
  * 架构支持：单节点、副本集集群、分片集群
  * 规格支持：三规格族（32 分片）
  * 功能：较为完善，集群管理/数据迁移产品生态更全
  * AI：暂无
  * 参考：https://cn.aliyun.com/product/mongodb

* AWS（DocumentDB）
  * 兼容：兼容到 MongoDB 5.0 API（并非所有特性兼容）
  * 规格支持：32 分片 16 副本
  * 功能：与扩展产品交互良好；提供 Point-in-Time 恢复能力
  * AI：支持向量检索
  * 参考：https://aws.amazon.com/documentdb/

* 选型提示
  * 完全兼容诉求：优先原生 MongoDB 托管（版本/特性覆盖更稳）。
  * 生态整合诉求：DocumentDB 与 AWS 生态结合度高，但需评估 API/特性差异。
  * 规模与成本：关注分片/副本规格与存储-计算分离能力，结合迁移工具与备份恢复能力。
  * 备份与恢复：托管服务通常提供自动快照与时间点恢复（PITR）能力；AWS DocumentDB 已支持 PITR。自管部署需结合快照+oplog回放方案（详见 Database.md“备份与恢复”）。

#### MongoDB 应用场景

- 文档数据库：CMS 内容、评论、图片等半结构化/非结构化数据。
- 位置信息存储：地理空间索引与位置查询分析。
  - 参考：MongoDB 地理空间查询与索引 https://www.mongodb.com/docs/manual/geospatial-queries/
- 用户/设备信息存储：用户 profile、IoT 设备日志，支持在线密度分析与索引查询。
- AI 场景：语义检索、个性化推荐、聊天机器人，结合向量检索能力。

### k8s 下的系统性能

#### 主机超售

* k8s/docker容器技术的原理是，通过namespace限制进程可见性，通过cgroup限制资源quota，同一个主机上的所有pod共享同一个内核；除此之外，在主机的视角里，pod内的进程和普通进程并没有多大差别。 由于内核是共享的，也就是所有pod内的进程运行在同一个操作系统中，因此相对于虚拟机而言，一个pod更容易受同一个主机上的其他pod影响 --- 正如同一个主机上，一个进程会受另一个进程的影响一样。
  * 例如：主机上所有进程共享TLB和CPU 缓存，和其他进程的激烈竞争，会导致TLB和CPU缓存命中率降低；所有进程都受同一个内核的调度，和其他进程的激烈竞争，会提高进程被非自愿抢占的频率，增加进程在CPU上排队的延迟。

* 衡量主机超售对业务pod影响的性能指标和衡量CPU是否成为了性能瓶颈的指标相同：

  - 主机CPU频率

  - IPC

  - CPU队列长度

  - task调度延迟

  - task非自愿抢占

* 最简单的确认方式：控制有/无其它租户，做控制变量，测量e2e指标和微架构指标

### 安全服务

![image-20251007155027318](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/image-20251007155027318.png)



## DevOps --> 「Software-Engineering」

### Cloud Native Dev Tools

#### Nocalhost

* **定位**：云原生开发环境工具，旨在解决微服务开发中的“Inner Loop”效率问题。
* **核心功能**：
  * **一键开发环境 (DevMode)**：直接在 K8s 集群中启动开发容器，替换原有的工作负载（Workload）。
  * **实时代码同步**：本地代码修改后，自动同步到远程开发容器，无需重新构建镜像和部署。
  * **调试支持**：支持远程调试（Remote Debug），直接在 IDE 中断点调试集群中的代码。
* **Quick Start 流程**：
  1.  **准备环境**：K8s 集群（Minikube/TKE/EKS 等）、kubectl、Helm、VS Code。
  2.  **安装插件**：在 VS Code 中安装 Nocalhost 插件。
  3.  **连接集群**：通过 KubeConfig 连接到目标 K8s 集群。
  4.  **启动 DevMode**：
      *   选择目标 Workload（如 Deployment）。
      *   点击 "Start DevMode"，选择源码目录。
      *   Nocalhost 会自动将本地源码同步到容器，并替换原有镜像为开发镜像。
  5.  **开发与调试**：
      *   修改本地代码 -> 自动同步 -> 容器内热加载/重启 -> 验证效果。
      *   设置断点 -> 启动 Debug 模式 -> 触发请求 -> 命中本地断点。
* **优势**：
  *   **快**：告别 "Coding -> Build -> Push -> Pull -> Redeploy" 的漫长循环。
  *   **省**：本地无需运行完整的微服务全家桶，只需运行当前开发的微服务，其他依赖复用集群环境。
  *   **真**：开发环境即类生产环境，减少“本地能跑，上线就挂”的问题。

#### KubeVPN

* **定位**：轻量级的 Kubernetes 网络隧道工具，主打**双向网络互通**。
* **核心功能**：
  * **本地访问云端 (Local to Remote)**：本地开发机可直接访问 K8s 集群内的 Service/Pod IP，仿佛在同一内网。
  * **云端访问本地 (Remote to Local)**：将本地服务注册到集群网络中，让集群内的其他 Pod 能访问本地启动的服务（便于联调）。
  * **Docker 运行模式**：利用本地 Docker 运行远程镜像，但网络层无缝对接集群。
* **Quick Start 流程**：
  1.  **安装 Client**：本地安装 `kubevpn` 命令行工具。
  2.  **安装 Server (可选)**：`helm install kubevpn`（若不手动安装，Client 连接时会自动安装）。
  3.  **连接集群**：
      ```bash
      kubevpn connect --namespace test
      ```
  4.  **验证连接**：直接 `ping $POD_IP` 或 `curl $SERVICE_IP`。
  5.  **开发/代理模式**：
      *   `kubevpn proxy deployment/productpage`：劫持特定流量到本地。
* **对比 Nocalhost**：
  *   **KubeVPN** 更侧重于**网络层面的打通**（VPN 体验），适合需要频繁访问多个集群服务或需要被集群反向访问的场景。
  * **Nocalhost** 更侧重于**容器替换与文件同步**（IDE 体验），适合单个微服务的深度开发与代码热更。
* **常见问题**
  * **Prometheus/VMP 监控缺失**
    * **现象**：本地通过 Kubevpn 启动服务后，无法在监控面板看到打点数据。
    * **原理**：监控系统（Prometheus/VMP）默认采用 **Pull（拉取）模式**，即 Server 主动连接 Client（Pod）的 Metrics 接口。
    * **解释**：Kubevpn 虽然劫持了集群内的业务流量（Service IP）转发到本地，但监控系统通常直接通过 Pod IP 抓取数据。本地开发机的进程并不存在于 K8s 集群的网络平面中（没有 Pod IP），且 VMP Server 无法主动建立到本地开发机的连接，导致采集失败。

### GitOps & ArgoCD

Git 与集群一致只证明声明同步；发布验收还需核对 Pod 有效配置与真实业务行为，见 [云原生联调](#云原生联调从声明配置到真实行为)。

ArgoCD 负责让集群中的声明趋近 Git 配置；Deployment、ReplicaSet 等 controller 再推动工作负载实际状态趋近声明。它们是不同层次的[调谐循环](#controller声明式目标如何落到实际状态)，因此 `Synced` 不能代替应用健康检查。

#### GitOps 理念

* **核心定义**：以 Git 仓库作为基础设施和应用程序配置的**唯一事实来源（Single Source of Truth）**。
* **工作流**：
  * 开发者修改代码 -> Push 到 Git。
  * CI 流水线构建镜像 -> Push 到 Registry -> 修改 Helm/Kustomize 配置仓库 (Config Repo)。
  * CD 系统（如 ArgoCD）监测 Config Repo 变化 -> 自动同步到 Kubernetes 集群。

#### ArgoCD

* **定位**：Kubernetes 原生的声明式持续交付（CD）工具。
* **核心组件**：
  * **API Server**：处理 API 请求。
  * **Repository Server**：缓存 Git 仓库内容，生成 K8s Manifests (Helm/Kustomize)。
  * **Application Controller**：核心控制器，对比 Git 状态与集群实际状态 (Live State)，执行同步 (Sync)。
* **关键概念**：
  * **Application**：定义源（Source: Git Repo + Path）和目标（Destination: Cluster + Namespace）。
  * **Sync Status**：
    * `Synced`：状态一致。
    * `OutOfSync`：Git 配置与集群状态不一致。
  * **Health Status**：
    * `Healthy`：资源运行正常。
    * `Degraded`：资源运行异常（如 Pod CrashLoopBackOff）。
    * `Progressing`：资源正在部署中。
* **常用功能**：
  * **Auto Sync**：自动监测 Git 变化并应用。
  * **Prune**：自动删除 Git 中已不存在的资源。
  * **Self Heal**：当集群资源被手动修改（Drift）时，自动还原回 Git 定义的状态。
* **最佳实践**：
  * **配置分离**：源代码仓库 (App Repo) 与配置仓库 (Config Repo) 分离，避免 CI 循环触发。
  * **Kustomize / Helm**：使用模板引擎管理多环境（Dev/Staging/Prod）差异。

## 云产品

### ToB 产品 Overview

#### Intro

* [一篇分析 ToB 与 ToC 技术上区别的文章](https://zhuanlan.zhihu.com/p/341358485)
  * tob更注重数据设计、数据一致性
  * toc：分布式解决方案、花式存储、异步化
* 标准化 v.s. 服务类产品
  * 产品线相对可控，单个产品硬件成本低、可以开渠道做销售。需要的营销方向的人手相对少。渠道要分润，所以毛利低，项目周期相对短一些。
    * 渠道不是越多越好：市场中渠道太多，区域市场价格竞争激烈，渠道毛利就会降低，渠道伙伴不赚钱，就没有积极性。
  * 服务类：做项目服务业务，产品方向多，难以标准化，单个产品硬件成本高，需要很多人手。需要自己做项目交付，所以毛利高项目周期长。

这里的产品／服务划分描述交付形态；“服务类毛利高”不能直接当作经营规律。项目收入还须扣除实施、定制、支持和后续维护的成本，并保持一致的成本归类，才能与订阅产品比较。

#### 客户结构、定制化与规模效应

**拿到头部客户，证明了某种交付能力，却不自动证明产品能规模化盈利。** 企业软件需要同时找到有付费需求的客户、可复用的需求，以及能被收入覆盖的交付方式。客户数量、合同额和标杆名单只覆盖其中一部分。

来源：[Noe1017 原帖](https://x.com/noe1017_monad/status/2122257323150475573)，2026-11-16 读取完整可见主帖。原帖先转述王慧文关于中国企业分布与餐饮软件的观点，再据此推论飞书的经营约束；两层论证应分开看。下文经营分析是对这一机制的展开，不是飞书的已核验财务结论。

##### 天子星案例：标杆客户可能没有带来相应利润

按原帖转述，美团当年选择天子星，是因为它在头部餐饮商家中的占有率较高，认为头部商家的选择可以代表产品竞争力。但收购后发现其财务状况较差，进一步比较后，反而是头部客户占比较低的同行财务状况更好。原帖将原因归于：大商家议价能力强、定制要求多，而不断进入的供应商又愿意低价承接，以换取一个标杆案例。

这条叙事里的因果链是：**标杆背书吸引供应商竞争 → 低价承接专属需求 → 开发与服务成本难以摊薄 → 大合同未必留下足够利润。** 一些供应商因此先做头部标杆，再向需求更接近、适合复用产品的腰部客户销售。若这个客群不够大，标杆带来的获客优势仍不足以支撑经营。

这是原帖提供的历史案例与解释。本次未核对原始课堂录音、天子星单体财报或各同行的可比数据，不能把财务排序及其原因视为独立验证的事实。案例的价值在于提醒：客户声望、产品能力、收入规模与利润是四件不同的事。

##### 大、中、小客户，约束分别在哪里

| 客群 | 原帖提出的主要约束 | 经营上需要进一步核验的问题 |
| --- | --- | --- |
| 头部／大型企业 | 议价能力强，需求复杂；可能已有自研系统，替换和迁移困难 | 合同能否覆盖集成、定制与长期维护？新能力能否复用？谁承担迁移风险？ |
| 腰部企业 | 较可能同时需要软件、具备预算、接受一定程度的标准化，但原帖认为这类客户不足 | 同一行业、同一工作流下的可服务客户究竟有多少？留存、增购与获客成本能否支撑产品？ |
| 尾部／小微企业 | 单客预算有限，部分企业缺少相应的复杂管理需求 | 是否存在明确的高频刚需？能否自助购买和使用，使每客支持成本足够低？ |

“中国腰部企业少”在原帖中是一项结构性解释，没有给出企业规模定义、分行业统计或时间序列。不能据此写成“中国没有中小企业”，也不能把所有行业、大客户或小客户一概而论。真正要估算的是：**有同类问题、愿意付费、可被同一产品经济地服务的客户规模**，而非泛泛的企业总数。

##### 飞书推论：流量优势需要转化为交付优势

原帖把上述逻辑延伸到飞书：服务大企业要面对内部既有系统、切换阻力与定制要求；小企业可能没有足够的管理需求或预算；腰部客群又未必足以支撑大规模团队。作者据此认为，字节的流量与规模优势难以直接兑现，昂贵的人力可能被消耗在类似外包的项目中。

可保留的判断是：**获客便宜，不等于交付便宜；研发团队大，也不等于每多服务一个客户的成本会下降。** 若每签一家客户都要重写流程、维护专属版本，新增收入就可能持续绑定新增人力。流量、渠道、品牌和生态仍可能减少获客或集成成本，但要分别验证这些优势抵消了多少交付成本。

“定制化完全反规模效应”则过于绝对。需要区分三种形态：

- **一次性专属开发**：只为单客使用，持续分叉和维护，复用空间小。
- **共性产品能力**：从客户问题中抽出可复用模块，后续客户可直接使用，可能积累规模效应。
- **配置与生态扩展**：通过配置、接口或伙伴完成最后一公里；可减少主产品分叉，但成本仍存在，只是由不同角色承担。

飞书究竟处于哪一种组合、能否盈利，仍需合同、续费、产品复用程度、销售费用和交付成本等证据。原帖没有提供这些数据，不能从餐饮软件个案直接推出飞书必然失败。

##### 判断标准：新增客户能否留下可重复的收益

看一个客户是否值得做，至少同时核对：收入与回款、获客投入、实施与集成、专属研发、持续支持，以及该客户带来的共性能力能被多少后续客户采用。标杆带来的转介绍和渠道收益可以计入判断，但不能只算声望，不算实现与维护它的成本。

产品化的关键也不只是“代码相同”：共享版本能否持续升级、需求能否通过配置表达、销售承诺是否受产品边界约束，都会影响后续客户的真实交付成本。与[PLG／SLG](#plg-与-slg增长模型对照)和[双因素增长模型](#双因素增长模型)一起看，才能把客群、单客价值、获客与交付连起来。

#### 标准化软件的终结

* Agentic Coding 对软件行业的影响：
  * 传统标准化软件的局限性：一个产品满足所有用户需求，但实际上用户需求高度个性化
  * AI 编程的新范式：由 AI 根据用户特定需求定制化开发，而非使用标准化产品
  * 价值创造的转移：从生产标准化软件转向通过 AI 快速满足个性化需求

* 核心观点：
  * 标准化软件不再是唯一最优解
  * 个性化、定制化将成为主流
  * 开发效率极大提升，使得定制化成本大幅降低

**这一节是关于 AI 定制化的方向判断，不代表标准化的经济价值已经消失。** AI 可能降低写代码的成本，但需求澄清、权限与数据治理、系统集成、验收、升级和责任承担仍需计入成本。若每个客户都形成独立分叉，生成得快也可能留下更大的维护负担；若生成过程沉淀为共性模块和配置能力，才可能同时得到个性化与复用。应结合上节的客户结构和完整交付成本判断，而非只比较首次开发速度。

#### ToB 阶段

* PMF Product Market Fit / 产品符合市场匹配

  * B端产品（硬件或软件）达到PMF的一种判断标准可能是获得20-30个企业级付费

  * 验证点：

    * 核心卖点
      * 如何打动客户
    * 报价清单
      * 客户愿意为哪些关键特性付费

  * 各环节状态

    * 销售
    * 报价
    * 案例
    * 优劣势认知
    * 产品销售模式（免费、捆绑、付费）

  * 新进入者定价：

    * B端：行业领导者的70%
    * C端：行业领导者的50%

  * 周期：

    * 12-18个月

  * 其它：

    * 小微客户SMB的付费不能作为PMF的一个验证标准
    * 企业级：1000人以上的企业和组织

    

上面的“20–30 个企业客户”“小微客户付费不能作为验证”等，是既有企业级销售经验的口径，不是所有产品的 PMF 定律。面向个人、prosumer 或小团队的 AI 产品，同样可以用持续付费、留存和复购验证目标客群需求；但付费客户数本身仍不能证明交付成本、获客成本与长期单位经济成立。见[付费证据与可重复交付](#ai-商业化付费证据交付与收入基础设施)。

### AI-ToB

阅读顺序：[模型供给与 MaaS 市场](#maas市场结构与竞争壁垒) → [推理服务的成本与回款](#推理服务的经济账调用量毛利与现金流) → [付费、交付与收入基础设施](#ai-商业化付费证据交付与收入基础设施) → [垂类 Agent 的结果交付](#垂类-agent从卖服务到卖结果) → [厂商产品与商业化案例](#火山ai-force大会)。

#### Intro

![image-20250616165500735](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/image-20250616165500735.png)

##### 火山云的应用：体验、数据、智能

* 云+体验：内容存储分发加工推荐创作
  * 内容获取
  * 内容加工
  * 内容分发
  * 内容消费
  * 数据分析
* 云+数据
  * 数据驱动业务优化->分析评估->业务过程数字化->数据生产沉淀
  * 要解决的：高密度计算问题、数仓问题
  * 底层是湖仓一体
* 云+智能
  * “我的长沙”APP：“融媒体+城市服务”融合平台

![image-20211202153930004](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/rec-value.png)



#### MaaS：市场结构与竞争壁垒

> 来源：[IDC：中国 MaaS 市场实现近 9 倍增长——高增速下厂商加速涌入，未来竞争壁垒在哪？](https://www.idc.com/resource-center/blog/中国maas市场实现近9倍增长-高增速下厂商加速涌/)（2026-10-29），引用《中国 AI 软件市场半年度追踪，26H1》。已读公开正文与五张统计图，未取得完整付费报告及统计方法附件。以下市场数据均为 IDC 口径。

**MaaS 正从模型试用入口进入企业生产预算，竞争也从模型发布和 API 降价，扩展到可持续的算力供给、推理效率与业务交付。**看市场格局时，先分清营收与调用量、全部模态与大语言模型、公有云与私有化；不同口径会得出不同的领先厂商。

##### 规模：收入增长快于 Token，但不能直接解释为涨价

| 指标 | 2025H1 | 2025H2 | 2026H1 |
| --- | ---: | ---: | ---: |
| 中国 MaaS 营收（亿元人民币） | 10.75 | 19.96 | 106.3 |
| Token 调用量（万亿） | 536.7 | 1,404.4 | 2,857.9 |
| 占中国公有云 PaaS 营收比重 | 原文未列 | 5.2% | 21.0% |

前两行历史值由原图单位换算并取舍小数；2026H1 正文报告营收同比 **+889.4%**、Token 同比约 **+432.5%**。增长 889.4% 表示增加约 8.9 倍、达到原来的约 **9.9 倍**，不能沿用正文“扩张至近 9 倍体量”的表述。PaaS 占比则是在相邻两个半年间提高 **15.8 个百分点**，不是同比增长率。

营收与 Token 增速的差异提示收入结构发生变化，但**不等于同一模型的每 Token 售价上涨**：模型档位、缓存、订阅与资源预定、多模态计量均可能影响两者关系，公开文章没有提供统一的价格分解。视频生成收入也不能直接套文本 Token 单价估算。

##### 增长机制：能力跨门槛、场景放量、模态扩容

- **模型升级打开可付费任务。**旗舰模型增强推理、编程、Agent 和长上下文能力，从辅助办公进入生产环节；Flash/轻量模型达到可用门槛，让成本敏感行业也能规模化调用。两条路径分别扩大任务上界与可负担用户群。
- **场景从大并发底盘向长业务链扩展。**推荐、搜索、对话、Coding 构成既有收入底盘；办公自动化/投研报告、更多行业的客服、终端助手与 IT 运维接力。更长上下文与更多推理步骤使单任务调用量、客单价增加，前提是任务确实产生业务价值。
- **视频生成已经影响市场排序。**2026H1 营收中，大语言模型占 **47.0%**，视频生成占 **32.7%**，其他模态占 **20.2%**（合计 99.9% 为展示舍入）。IDC 将 Seedance 2.0 等带来的可用率提升，与短剧、广告、电商的批量生产需求联系起来；LLM 是最大单类，但已不是营收过半的市场。

##### 竞争格局：整体第一，不等于大语言模型第一

整体 MaaS 营收份额中，**火山引擎 45.1%、阿里巴巴 25.2%**；只看大语言模型，变为 **阿里巴巴 46.6%、智谱 10.6%、火山引擎 10.2%、百度 6.7%**。模态组合会明显改变总体排名，不能把整体份额当成文本模型优势，也不能把营收份额当成 Token 份额。图中保留其他厂商与长尾数据。

![IDC：中国 MaaS 全模态营收份额，2026H1](./云原生-ToB/idc-maas-2026h1-revenue-share.png)

![IDC：中国 MaaS 大语言模型营收份额，2026H1](./云原生-ToB/idc-maas-2026h1-llm-revenue-share.png)

*原图来源：上述 IDC 文章；两张图均按营收统计，但市场分母不同。*

| 玩家 | IDC 概括的切入优势 |
| --- | --- |
| 云厂商 | 算力、模型矩阵与工具链，形成企业整体方案 |
| 大模型公司 | 模型领先、快速迭代、定价与订阅，将模型品牌转成平台流量 |
| 推理服务商 | 多模型聚合、推理效率和性价比，承接溢出需求 |
| 运营商 | 全国算力布局与政企渠道 |

IDC 的壁垒判断分为两个时间尺度：**短期看模型效果与推理效率，长期看算力的规模、单位成本、异构适配和供应链确定性。**PD 分离、推理框架与集群调度的商业意义，是在同等算力下供给更多有效吞吐，支撑价格与毛利；长期缺乏算力自主性的厂商，可能更多转向模型授权和生态合作。后者是 IDC 的产业判断，不能由这一期份额直接证明，更不能简化为“GPU 越多就一定胜出”。

##### 交付与变现：从调用入口走向业务结果

公有云 MaaS 之外，**大模型平台私有化市场为 28.8 亿元，同比 +108.4%**；营收份额前三为百度 **15.2%**、商汤 **9.4%**、电信 AI 公司 **7.8%**，其他厂商合计 **59.5%**，明显更分散。该口径与上面的 106.3 亿元并列，不能直接混成一个 MaaS 排名。政务、制造、能源、金融客户重视数据安全、定制、自主可控与信创适配，采购重心转向生产效果、工程交付和长期运维；“应用 + 模型”一体机与多期复购是其落地形式。

商业模式对应不同的客户关系：**按量 API 降低进入门槛 → Coding Plan / 预定资源换取承诺消费 → 按效果付费 / 合作分润绑定业务成果。**标准 API 仍是主流；IDC 对未来 18 个月“价值锚定计费走向主流”的表述是展望，文章未公布各模式的收入占比。与应用层的[垂类 Agent 卖结果](#垂类-agent从卖服务到卖结果)相关，但模型供应商若要按结果收费，还需要明确结果验收、归因与交付责任。

IDC 认为先发 Coding 大并发场景逐渐接近饱和，新增量来自视频、更广泛办公、此前“不敢用/不便用”的核心业务，以及海外市场。它提出用专有云推理、数据不出域降低前一类客户的接入障碍，并看好海外付费习惯和定价空间；这些是后续方向判断，不能解释为所有 Coding 需求已饱和，或所有出海业务天然高毛利。

**留给选型与经营判断的问题**：模型是否真的跨过任务可用门槛？收入增长来自调用量、产品组合还是价格？算力优势有没有变成稳定且可盈利的交付？客户按 Token、资源承诺，还是可验收结果付费？市场增长本身不能代替这些答案。公司层面的量价、毛利与云端转型，可对照[智谱中期业绩](./AI-Agent-Product&PE.md#智谱-2026-中期业绩从卖模型到卖任务结果)。

##### 同一个模型，怎么比较不同云厂商的推理服务

DeepSeek-R1 开源后，客户有了一个很好的对照实验。几家云厂商都说自己部署了 671B 版本，拿同一批业务请求去跑，谁能在高峰期按时、完整地答对，完成一件事要花多少钱？

[虎嗅黄青春对火山引擎智能算法负责人吴迪的访谈《DeepSeek凶猛，抖音暗渡陈仓》](https://www.huxiu.com/article/4079324.html)（2025-03-05）里，吴迪以官方版为参照，把准确率达到官方版的 95%～100% 称为“满血”，称火山能达到 95%。这是受访者的比较口径。**假设官方版 100 题答对 80 题，某个部署答对 76 题，后者保留了前者 95% 的得分，实际答对率是 76%。** 这组数字是算例，原文未披露逐题结果。

实际选型时，固定模型版本、题集、提示词、采样参数和输出长度上限，在相同并发下重复测试。把吴迪提到的几个指标拆开看。

| 要验证的问题 | 怎么测 | 容易误判的地方 |
| --- | --- | --- |
| 请求能否跑完 | 用全部请求作分母，统计无报错、无中断、无截断的完整回复率 | 只给成功返回的请求打分，会漏掉线上失败最多的那部分任务 |
| 回答是否可用 | 分别测代码、数理题、长报告分析，再用业务样本统计全部请求中完整且合格的比例 | 数学题的排名不能直接外推到长文分析。得分下降也不能单凭结果归因于降低计算精度 |
| 用户要等多久 | 分开记录首个 Token 等待时间、后续每个 Token 的生成间隔、整次请求耗时和服务总吞吐 | 长推理要连续生成大量 Token，平台每秒能服务更多人，单个用户仍可能等很久 |

吴迪称在保证准确率的前提下，火山的吞吐速度是多家同行的 2～3 倍。采访没有给出可复测的硬件、负载和延迟分布。采购时可以把失败重试、人工复核和调用费都计入总成本，再除以最终按时验收的任务数，和[业务现场的验收标准](#火山引擎如何让企业从试用走到复用)对齐。

#### 推理服务的经济账：调用量、毛利与现金流

> 材料：[于莹／创业最前线：PPTV 创始人再创业做“算力版滴滴”，日均消耗 token 超万亿，却难赚到钱？](https://mp.weixin.qq.com/s/Ma484V9cPJh_fwHl1DIx-w)（2026-11-01）。已读正文，并以派想未来集团（PPLabs Technology Limited，旗下派欧云／PPIO）2026-06-10 的[港交所申请版本](https://www.hkexnews.hk/app/sehk/2026/108628/2026061000046_c.htm)核对相关业务、财务表与条款。申请版本为可变更的草稿；以下是历史披露案例，核验日期为 2026-12-01，不代表最新经营结果或最终上市文件。

**推理服务商的价值，在于把分散的算力变成稳定、可付费的模型服务；调用量增长只是其中一环。**还要看降本能否留下毛利、毛利能否覆盖研发与交付，以及收入多久才能收回现金。派欧云的案例同时呈现了这几层约束，不能只归纳成“Token 越卖越亏”。

##### 从分散资源到可交付服务

“算力版滴滴”描述的是供需匹配：整合第三方分散、闲置、异构的资源，通过统一调度对外提供标准服务，减少客户自购服务器、适配和运维的负担。公司 2018 年成立、最初经营边缘云，2023 年进入 AI 云。两类业务的工作负载与计费方式有区别：

| 业务 | 交付内容 | 计费与技术价值 |
| --- | --- | --- |
| 边缘云 | 边缘节点、边缘 CDN；存储、音视频处理、转码与分发 | 按资源使用量、流量、带宽等计费；靠近用户以改善内容传输与时延 |
| AI 云 | GPU 云、模型 API、自定义模型托管 | GPU 云按使用时数；模型 API 按输入／输出 Token、图片数或视频时长等计费；价值来自资源整合、模型适配、推理优化与稳定交付 |

“轻资产”不等于没有设备或没有容量成本。原文引用创始人的“不持有大规模 GPU 与数据中心”说法，强调外部采购整合；财务披露仍有自有服务器及设备折旧。为未来需求预留资源、服务扩容和维护，也可能先于对应收入发生。[业务，pp.126–127、151–152、157–158](https://www.hkexnews.hk/app/sehk/2026/108628/a133866/sehk26061000065_c.pdf)；[财务资料，pp.225–226、231](https://www.hkexnews.hk/app/sehk/2026/108628/a133866/sehk26061000072_c.pdf)。

规模与效率数字必须带口径：

- 截至 **2025-12-31**，网络覆盖**全球** 1,340 多个县市、4,600 多个计算节点。这是整体网络，不是 4,600 个 GPU 集群；原文“全国”口径不准确。
- 公司引用灼识咨询：按 **2025 年收入**计，为中国最大独立**边缘云**服务商；按 **2025 年日均 Token 消耗量**计，在中国独立 **AI 云**服务商中第一。两项排名的分母不同。
- **2026 年 4 月**日均 Token 消耗量为 **10,280 亿**；截至 4 月 30 日注册开发者超 **57.4 万**。不能用当月用量乘 365，再除以前一年的收入来推算 Token 单价；注册人数也不是付费人数。
- 招股书称 2025 年平均 GPU 利用率高于 **75%**，灼识给出的行业平均为 **40%–50%**；并称通过任务合并、计算逻辑优化、推测性采样等，使模型输出效率提高 **7 倍以上**、理论运营成本降低 **85.7%**。这些是公司披露及其引用的行业比较，相关段落未给出可复现实验配置、统一负载和完整基线；不能理解为已经证明全公司成本或客户账单下降 85.7%。调度提高资源利用率与推理优化提高每卡吞吐，也是两个不同机制。[概要，pp.1–2](https://www.hkexnews.hk/app/sehk/2026/108628/a133866/sehk26061000053_c.pdf)；[业务，p.151](https://www.hkexnews.hk/app/sehk/2026/108628/a133866/sehk26061000065_c.pdf)。

##### 增长、毛利与亏损要分开看

以下金额统一为**人民币百万元**；负数表示亏损或现金净流出，收入占比与毛利率按披露值列示。

| 指标 | 2023 | 2024 | 2025 |
| --- | ---: | ---: | ---: |
| 总收入 | 358.385 | 558.037 | 770.345 |
| 边缘云收入 | 358.120 | 547.650 | 651.128 |
| AI 云收入 | 0.265 | 10.387 | 119.217 |
| AI 云收入占比 | 0.1% | 1.9% | 15.5% |
| 边缘云毛利率 | 17.8% | 14.4% | 13.0% |
| AI 云毛利率 | −91.3% | −95.1% | −10.7% |
| 综合毛利率 | 17.7% | 12.3% | 9.4% |
| 毛利额 | 63.517 | 68.847 | 72.039 |
| 净利润／亏损 | −189.377 | −293.512 | −222.949 |
| 经调整净利润／亏损（公司定义） | −37.081 | −61.617 | −104.604 |
| 经营活动现金流净额 | −35.442 | −41.300 | −135.546 |

来源：[财务资料，pp.222–227、239](https://www.hkexnews.hk/app/sehk/2026/108628/a133866/sehk26061000072_c.pdf)。总收入两年达到原来的约 **2.15 倍**，复合年增长率为 **46.6%**；2025 年 AI 云收入达到 2024 年的约 **11.48 倍**，同比增加约 **1,047.7%**，仍只占集团收入 15.5%。边缘云也不只是 CDN：2025 年边缘节点服务收入 **502.645**，CDN 收入 **148.483**，前者才是大头。

毛利是收入减销售成本，尚未扣研发、销售、行政等期间费用。这里毛利率持续下降，但毛利额仍略增；净亏损也并非逐年扩大。经调整净亏损则逐年增加，公司主要调整了优先股公允价值亏损、股份支付及上市相关开支，属于非香港财务报告准则口径，不能替代净利润或现金流。

综合毛利率的下降包含两件事：**边缘云自身毛利率下降，以及低于边缘云毛利率的 AI 云占比上升。**以两业务口径作恒等分解：

$$
g_{\mathrm{total}}=g_{\mathrm{edge}}+s_{\mathrm{AI}}\bigl(g_{\mathrm{AI}}-g_{\mathrm{edge}}\bigr)
$$

其中 $g$ 为毛利率、$s_{\mathrm{AI}}$ 为 AI 云收入占比。按未舍入金额计算，2024→2025 年边缘云毛利率下降约 **1.35 个百分点**；相对边缘云的业务组合拖累由约 **2.04** 扩大至 **3.67 个百分点**。两项合计使综合毛利率下降约 **2.99 个百分点**。这是描述性分解，不是对竞争与投资各自影响的因果估计。公司将边缘云毛利率下降归因于价格正常化及竞争性定价；将 AI 云毛损归因于早期扩张、设置成本和预留计算资源。[财务资料，pp.231–233](https://www.hkexnews.hk/app/sehk/2026/108628/a133866/sehk26061000072_c.pdf)。

2025 年 AI 云的账本更直观：收入 **119.217**，计算资源成本 **117.394**，再加云服务 **8.328**、折旧 **5.250**、员工成本 **0.984**，销售成本合计 **131.956**，毛损 **12.739**。原文把 117.394 称作“GPU 资源成本”，招股书表中实际名称是**计算资源成本**，其定义包含服务器、电力、维护等综合服务，不能直接全部当成逐 Token 的 GPU 租金。

![派想未来申请版本：边缘云与 AI 云销售成本，2023–2025 年](./云原生-ToB/ppio-20260610-sales-costs-p226.png)

*来源：2026-06-10 申请版本「财务资料」p.226。两张表的百分比均为各业务销售成本的构成，不是成本占收入比重。*

按静态账本、其他条件不变计算，AI 云达到毛利为零，需要收入提高约 **10.7%**，或销售成本降低约 **9.7%**。这是算术门槛，不是经营预测；真实扩张会同时改变利用率、价格、模型组合和资源采购。“每新增一个 Token 都亏钱”需要边际收入和边际成本证据，不能从年度平均毛利率为负直接推出。

原文据部分 API 与模型官方同价，判断服务商缺少定价权，进一步断言“租卡—转售 Token”天然低毛利。价格竞争与可替换性确实构成压力，但**某时点同价不等于永远无定价权，当前毛损也不证明商业模式必然不成立**。需要继续核对同模型、同质量、同延迟与可用性下的实际成交价、有效吞吐、容量承诺和服务成本；公开材料没有给出这些完整数据。技术降本最终由客户降价、供应商还是服务商留存，也不能只看吞吐量判断。

##### 回款和融资：利润账之外的约束

| 指标 | 2023 | 2024 | 2025 |
| --- | ---: | ---: | ---: |
| 前五大客户收入占比 | 92.5% | 89.5% | 79.0% |
| 最大客户收入占比 | 44.1% | 35.2% | 30.0% |
| 贸易应收款项（人民币百万元） | 90.862 | 150.130 | 168.195 |
| 应收款周转天数 | 83 | 79 | 75 |
| 计息银行借款（人民币百万元） | 43.500 | 74.000 | 80.494 |
| 年末现金及现金等价物（人民币百万元） | 45.772 | 113.987 | 194.596 |

来源：[业务，pp.158–159](https://www.hkexnews.hk/app/sehk/2026/108628/a133866/sehk26061000065_c.pdf)；[财务资料，pp.236、239–242](https://www.hkexnews.hk/app/sehk/2026/108628/a133866/sehk26061000072_c.pdf)。集中度虽下降，2025 年前五大客户仍贡献近八成收入。边缘云通常给 1–3 个月账期；AI 云通常预付，部分大客户有 1–2 个月账期。应收款周转天数在改善，不能把应收款金额增长直接解释为回款恶化。截至 2026-04-30，2025 年末应收款已有 **94.4%** 结清。

账期错配会占用营运资金，但不是负经营现金流的唯一原因。2025 年**营运资金变动前**经营现金流已经是 **−109.771 百万元**，营运资金再占用 **25.775 百万元**，合计 **−135.546 百万元**；其中应收增加、应付及票据减少均有影响。即使追回全部应收，也不等于主营经营已经能自我供血。2025 年融资活动净流入 **325.792 百万元**，其中发行可转可赎优先股流入 **328.864 百万元**，银行借款同时有新增和偿还；现金余额与亏损不能互相替代。[财务资料，pp.239–241](https://www.hkexnews.hk/app/sehk/2026/108628/a133866/sehk26061000072_c.pdf)。

##### 赎回条款：会计计量、行权条件与实际付款是三件事

原文将上市迫切性与投资人的赎回权联系起来。附录披露的历史条款确实包括：B 轮在 2025 年 4 月发行后五年未完成合资格上市，或有关控制／合并受控实体的合约无效、严重违约、终止且未达成解决方案时，相关投资人可要求赎回；价格为原投资额 **150%** 加应计未付股息。2025 年 6 月补充协议还记载，提交上市申请后停止行使，至申请被拒、不再上市，或未能于 **2026-12-31** 前完成上市等情形发生。[会计师报告，附注 24，p.I-41](https://www.hkexnews.hk/app/sehk/2026/108628/a133866/sehk26061000077_c.pdf)。

但同一申请版本的[「历史、发展及公司架构」p.117](https://www.hkexnews.hk/app/sehk/2026/108628/a133866/sehk26061000064_c.pdf)又写明，撤资权及任命董事权在紧接提交申请前已即时终止，其余特别权利在上市完成后终止。**正文与附录的表述需要结合协议版本核对**；未取得完整协议、后续变更与最终上市文件，不能据文章“仅剩两个月”断言当前确定存在到期立即付款的义务，也不能反过来断言风险已经消失。

2023–2025 年优先股公允价值亏损分别为 **145.048／221.750／88.272 百万元**。该工具被列作金融负债，重估损失会影响账面净亏损，但不等于当年付出了相同金额的现金。融资估值、财报负债余额、赎回价格、实际可行权时间和偿付安排，应分别核验。公司计划把上市募集资金用于技术与 AI 云升级、海外扩张、战略投资收购及营运资金；计划用途不能当作盈利改善已经发生。

这个案例补充了前面的 [MaaS 壁垒讨论](#maas市场结构与竞争壁垒)：**有效吞吐能否降低完整交付成本，成本优势能否变成毛利，毛利能否覆盖持续投入，回款能否支持扩张**，需要逐层回答。日均万亿 Token、技术利用率、收入增长和融资估值，各自证明的事情不同。

#### AI 商业化：付费证据、交付与收入基础设施

> 来源：[Airwallex：高光回顾｜AI Revenue Lab 激荡外滩，Airwallex SH/FT 上海站的奇点瞬间](https://mp.weixin.qq.com/s/zQoFI0q5K1Ho3R2CQQ9ewA)，2026-11-27 发布、11-30 修改，回顾 11-26 的活动。已读可见正文及相关观点卡、产品演示配图；另核对官方 Billing 与 AgentOS 文档（2026-12-02）。这是一篇主办方活动回顾：嘉宾观点、客户案例自述和产品 Demo 分别记录，不视为独立实验或实际接入验收。

**技术可用、有人需要、愿意持续付费、能够盈利，是相互连接但不能互相替代的四层证据。** AI 产品从 Demo 进入经营，要同时完成两条链：让客户在真实流程中反复得到价值；把已交付的价值准确计价、开账单、收款并对账。计费基础设施减少漏收和财务摩擦，却不能替产品创造需求，也不能仅凭收款额判断利润。

##### 从尝鲜到付费：先确定要验证哪件事

卡兹克把技术、需求与生意分开：模型指标说明某种能力，不直接说明客户有该问题，更不说明愿意长期付费。在内容供给快速增加、注意力有限的条件下，他认为 IP 积累的注意力与信任可以成为渠道，再连接咨询、MCN、投资等业务；但 IP 自身不易规模化。这是他的经营判断，不是“人际信任永远无法被技术替代”的已证结论。

三个问题适合用来检查产品的持续价值：**大模型再次升级后，产品还保留什么价值？供给增加后，稀缺性在哪里？对应需求是否仍在增长？** 回答应落到工作流、数据、交付、渠道或信任等具体资产，并保留反例，不能只用“更懂用户”作解释。

创投圆桌用“100 个付费用户与一万个免费用户”展开讨论：免费使用能提供反馈，付费增加了需求证据，但两者价值取决于阶段。爆红、下载和注册可以验证传播，持续使用、留存、复购与可持续付费更接近产品与市场匹配（PMF）。**这些都不能用一个固定人数替代，也不能忽略折扣、免费额度、获客与支持成本。** 原文提出的“未来 30 天与 30 位潜客各聊半小时、尽量进入目标市场、筛选高质量产业社群”，是发现需求的行动建议，不是已经完成的调研或保证增长的配方。

##### 让产品进入业务流程：使用者、决策者与验收者

现场案例的共同点，是把“模型有什么能力”转换成“客户怎样采用、谁确认有效”。以下保留嘉宾的说法及其证据边界：

| 场景／嘉宾 | 可迁移的经营机制 | 不能直接推出的结论 |
| --- | --- | --- |
| 跨境法律合规／吉芸 | AI 承担检索和合同审阅；输出与资深法务、海外律师相互印证，最终风险取舍由专业人员结合商业目标决定 | 文章没有准确率、误判分布或司法辖区对照，不能据此认定 AI 已全面替代法律服务 |
| AI 视频／ChatCut，Alima | 创始人与管理层亲自用产品；一部分团队稳定现有业务，另一部分保留探索自由 | 服务百余国家是嘉宾自述，不等于各市场均已形成稳定收入或同等交付能力 |
| Agent 通信／EigenFlux，凯瑞 | 希望通过网络让 Agent 互通能力、匹配任务；用脱离持续人工接管的运行能力，以及与人工方案可比的效果衡量成熟度 | 这是产品目标与评价标准，文章未给自主运行时长、成功率或协作网络实测 |
| 云资源优化／CloudPilot AI，刘卓奇 | 运维要降本，业务要稳定；客户的决策者、使用者、验收者常不是同一批人，项目初期就应共同确定验收标准 | 局部资源节省不等于整体 ROI；仍要计入稳定性、迁移、运维及支持成本 |
| 语音／VUI Labs 的 Luna，宋奕 | TTS 接入海外 AI 社交 App，以客户业务指标做 7 天 A/B 测试；嘉宾报告语音积分消耗增加 **38.6%**，复听率与等级成长也上升 | 积分消耗不是收入或利润。文章没有样本量、随机分组、显著性、积分价格／赠送情况及同期成本，不能把 38.6% 写成营收增幅 |
| 云出海／陈璐莎 | ToB 难点还在采购、落地与交付；需要按目标市场调整打法，定期复盘一线需求 | 关于美国与东南亚机会、私有化客户从金融医药扩展至制造政企，是其一线观察，不是完整市场统计 |
| Agentic Cloud／PPIO，李星星 | 关注决策链短、懂技术的 AI 初创，以及有预算和技术指标需求的 Neo Labs；社区、生态和营销背书参与海外信任建立 | 这是该公司的客群与渠道判断，不能推成所有 AI ToB 的永久画像，或认为传统销售已不需要 |

一项“降本”交付可以由各方先约定：在同一负载、服务质量和稳定性约束下，对比完整成本；一项“增收”交付则要继续追到实际付费、留存和新增成本。前者不能只看空闲资源减少，后者不能只看功能消耗量。这里是对案例的验收操作化，不是文章已经提供的完整实验协议。

##### 从增长路径到可核对的计费与回款

原文的 Airwallex Billing 演示以**虚构企业 AI Revenue Lab**为例，展示三类收入流程。它们可以组合，并非互斥商业模式：

| 流程 | 文章展示的能力 | 经营上需要对齐的规则 |
| --- | --- | --- |
| PLG 自助订阅 | 试用、优惠、套餐升降级、自动扣款及失败支付挽回 | 试用到付费的转换、变更生效时间、扣款失败与服务状态是否一致 |
| SLG 合同计费 | Kai 从合同提取计费信息，生成账单，再由财务复核确认后对外签发 | 合同条款与系统价格的版本、开账单与收款的状态；合同解析结果不能直接当最终计费授权 |
| 按用量计费 | Token、API、图片、视频时长等消耗事件，多维费率、预付额度或后付账单 | 谁产生用量、计什么单位、按什么维度和费率聚合，以及错误或迟到事件怎样对账 |

[官方 UBB 入门](https://www.airwallex.com/docs/billing/usage-based-billing/get-started-with-usage-based-billing)把用量计费拆成可区分的对象：**Usage Event** 记录一次消耗；**Meter** 按周期聚合数量；**Product／Price** 定义销售项目及金额、币种、周期；**Rate Card** 根据模型、Token 类型等维度定价；**Subscription** 管理周期，最终生成账单。按量消费并不天然等于客户价值，只有计量单位与付费理由匹配时，才可能建立有效定价。

一个容易出错的接口细节是：**事件被接受，不代表它已按预期分组计价。** [Usage events 文档](https://www.airwallex.com/docs/billing/usage-based-billing/usage-events)规定，`properties` 里的 `quantity` 可供 Meter 聚合；`model`、`token_type`、`mode` 等只有被声明为该 Meter 的 dimension keys，才参与维度分组。未声明字段只是元数据；缺少维度字段也不会仅因此拒绝事件。同一个事件还能被多个 Meter 使用。应用后端仍是用量来源，实时上报或本地预聚合都需要与账单对账。

账单冻结后，修正事件与修正已签发账单也是两件事。按 2026-12-02 所读文档：

- 用量型订阅在账期结束后有 **1 小时**迟到事件宽限期；之后账单成为 `FINALIZED`，迟到事件不会自动补入旧账单。
- 文档例子中，两条事件的 `happened_at` 都在 1 月 10 日 23:55；分别于次日 00:10、01:05 上报，只有前者赶上 01:00 的冻结。只记录消费时间、不监控入账时间，仍可能漏收。
- 已发送事件可在过去 **35 天**范围内作废，作废后退出聚合，但不会追溯修改已冻结账单；多收需开 credit note（贷项通知单），少收需另开一次性账单。

这使“实时计费”的含义更具体：不仅是有一个 Token 计数器，还需要计量与价格规则、账期边界、错误更正和应收对账。账单、实际收款、当地税务凭证与申报也应分别核对，不能从自动生成 invoice 推出全部财税义务已经完成。

##### 财务 Agent：产品演示与生产权限的边界

文章展示两种入口：Kai 是账户 Web 端的智能金融助手，聚合多主体、多币种余额与交易，处理查询、账单和公司卡等任务；AgentOS 让企业自建 Agent 连接账户能力。其经营价值在于减少跨账户信息割裂，把合同、用量、账单和财务操作串起来。**自然语言识别合同、生成草稿、获准写入、资金实际转出与最终对账，应保留不同状态。**

这里需要以当前文档限定活动中的能力叙述：[AgentOS 官方指南](https://www.airwallex.com/docs/developer-tools/ai/agentos.md)区分可用于生产／沙箱的 CLI、连接生产账户的 AgentOS MCP，以及仅用于文档或沙箱开发的 Developer connectors；Skills 当时标为 **beta**。文档明确声明组件不代为发起 money-out（转账、换汇、付款），即使底层 API 支持，也明确要求组件不要执行。因此，文章“在授权范围内发起付款”的演示描述，不能直接写成当前默认可执行能力，更不能由接入 MCP 推出付款已获批或已完成。

指南要求按用途授予 OAuth scopes、逐次人工批准工具调用，写后到官方 Web／App 确认实际资源；还明确提醒合同与网页的间接提示注入风险。**只读调用也可能泄露账户数据**；把具有账户权限的 Agent 放进多人频道，还可能让无相同账户权限的人借提示使用其权限。连接权限、客户端审批、金融业务审批和结果读回，需要分别验证。上述是官方文档声明与使用约束，本次没有审计实现，也没有证明它们都由服务端强制执行。

引入这类平台仍有准备与持续成本：客户／产品／价格映射、用量埋点、账期与差错对账、权限配置及地区可用性验证；运行期则持续产生计费、收款、支付失败处理、换汇和运维等工作或费用。原文没有给出可比报价、支付与汇兑费率、维护工时或总拥有成本，不能据 Demo 估算节省金额。Global Stack 生态包与 **90 天 Global GTM Sprint** 是主办方的出海支持方案，不是完成 PMF、规模化或持续盈利的保证。本次仅整理与核验公开文档，未安装、连接账户、签发账单或执行资金操作。

#### AI-ToB产品

* [Palantir](https://www.palantir.com/)

* [C3.ai](https://c3.ai/#null)

#### 垂类 Agent：从卖服务到卖结果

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

#### 火山AI Force大会

* https://www.volcengine.com/event/force-2506
  * 刊例价 70元/1000万 token
  * 16.4万亿 token 等于 1.15亿元
* [晚点 LatePost：字节跳动的 AI 账本](https://mp.weixin.qq.com/s/Bp6k_ZzYA04ic87AhtsuYw) 补充了火山 MaaS / Seedance 商业化的成本侧视角：豆包 App 大规模免费使用带来持续推理成本，Seedance 则依靠企业 API、视频生产场景和更可摊薄的训练投入形成约 70% 毛利。火山 AI 的商业重心不只是“把豆包能力卖出去”，而是把模型、推理容量和生产力工作流打包成企业可计 ROI 的服务。
* [读佳独家：Seedance 迎独立平台，火山引擎内测 Seedance Studio](https://mp.weixin.qq.com/s/8zobEkIfcwKVfv9WVwpU8w)（2026-08-19）补充了 Seedance 的产品分层：火山引擎小范围邀测面向影视创作的独立工作台「Seedance Studio」，Slogan 是 "Give it a seed. Grow into a film"（种子既指创意起点，也指 AI 生成里的 seed 参数）。
  * 定位：介于 C 端轻工具（豆包 / 即梦 / 小云雀，快速出短片段）与 B 端方舟 API（需自己搭界面和素材流程）之间的专业创作者工作台——项目制管理，覆盖需求理解、创作规划、项目组织、内容生成、迭代修改到成片推进，从“生成一段视频”走向“做一部片子”。
  * 商业逻辑：API 收入与调用量挂钩、客户多为技术公司；影视 / MCN / 独立创作团队愿意为完整工具与工作流付费，却不会对接 API。把模型能力封装成开箱即用成品工具，是模型厂商从卖调用量走向卖生产结果的新付费客户入口。
  * 市场与竞争：高盛预计全球 AI 视频生成市场 2030 年约 290 亿美元（五年约 10 倍）；广发预计 AI 视频模型行业收入 2026 年 77 亿美元、2030 年 827 亿美元。同期阿里推出 HappyHorse，爱诗科技完成 C+ 轮融资（估值约 20 亿美元），快手确认可灵独立分拆融资。
  * 待验证：能否真正融入影视行业既有工作流，角色一致性、长叙事逻辑仍是 AI 视频固有痛点；开放节奏与收费模式未公布。

![image-20250616164911048](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/image-20250616164911048.png)

![image-20250616165347724](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/image-20250616165347724.png)



* * 

#### 火山引擎 [V-moment特别版](https://www.volcengine.com/docs/search?q=%E7%89%B9%E5%88%AB%E7%89%88)

* [一篇从火山引擎出发的ToB市场分析文章](https://zhuanlan.zhihu.com/p/519653936)
  * 在音视频基础编辑、智能编辑、CV、创意商城四个方面都拥有突出优势
  * 巨头选择了不同类型差异化的道路，比如阿里云的大而全；比如腾讯云是以微信小程序搭建作为突破口，形成自己的体系优势；比如说百度智能云的AI能力；比如说华为云的政企服务等等。
  * 火山引擎公布的十三家核心客户中，抖音，头条和西瓜三个是字节自家的应用，其他包括：中信银行，美的，得到，虎扑，悟空租车，彩云科技，故事，不背，网眼，和STARLINK

##### 火山引擎如何让企业从试用走到复用

**降价让客户敢多试几个场景。能不能把第一个场景做成，再把交付经验用到第二个场景，决定了客户会用多深。** [虎嗅《字节打响关键一战》](https://m.huxiu.com/article/3806093.html?type=text)（2024-12-18，王欣采访火山引擎总裁谭待）和[《DeepSeek凶猛，抖音暗渡陈仓》](https://www.huxiu.com/article/4079324.html)（2025-03-05，黄青春采访吴迪）讲了这件事的两面。

**谁来找到值得做的场景？** 据谭待回忆，做推荐服务时，OPPO、vivo 愿意为平台配合算法服务带来的变现提升付费。到了大模型阶段，连该把模型用在哪一步，客户自己往往也没有把握。火山在原有算法服务团队上补充提示词工程、行业和技术支持人员，和客户一起做三件事。

1. 先按业务价值和实现难度筛选，优先验证价值高、难度低的环节。客户的敏感数据无法提供时，团队按场景合成数据做优化。验收仍应由客户用真实样本完成，才能发现合成数据漏掉的情况。
2. 把反复出现的解法做成模板。谭待称当时已上线 100 个最佳实践模板。常见问题可以复用已有方案，服务人员腾出时间处理更难的需求。衡量复用效果，可以看下一家客户上线还需要多少人天。
3. 模型升级后，重试原先做不了的环节。例如游戏客户已经把模型用在非玩家角色（NPC）上，还可以尝试游戏辅助、地图生成。谭待举的场景覆盖率从 5% 到 50% 是期望，采访没有给出实际增幅。

**为什么自研豆包，还要托管 DeepSeek？** 按吴迪当时的介绍，Flow 和火山共享豆包模型与基础工程，前者做消费产品体验，后者面向企业和开发者。抖音视频页出现豆包入口，能让用户接触到产品。企业选型则要看具体任务，推理可以测 R1，文案、信息抽取和视觉理解可以测豆包。金融客户要求私有化时，火山还通过基于 veStack 的一体机交付两类模型及部署、微调、推理和应用开发能力。

吴迪举了一个熟食店的例子。摄像头看到托盘露底就通知补货，以前为此要做专用视觉模型，现在可以试用通用视觉模型。沿着这个例子做验收，要查**该补货时漏报了几次、没必要补货时误报了几次、从露底到通知用了多久**，再和原方案比较每店每天的运行和维护成本。即使[模型服务评测](#同一个模型怎么比较不同云厂商的推理服务)过关，频繁误报也足以让店员忽略提醒。采访未提供门店对照数据。

**调用量和收入各说明什么？** 谭待观察到部分客户从训练转向推理，从自建开源模型转向模型即服务（MaaS），从聊天扩展到需要推理、多模型或多个 Agent 协作的生产任务。火山内部用“双 10”识别深度使用的客户，即单个客户日均使用 10 亿 Token，且有 10 个 Agent 使用场景。吴迪提到的 2024 年 12 月豆包全系列日耗 4 万亿 Token **包含字节自用**。前者看单客使用深度，后者看总体负载。两项数据都无法推算外部付费客户数、营收份额或利润。

回看试错成本，虎嗅报道的 2024 年 5 月豆包和通义千问主力模型报价分别折合每百万 Token 0.8 元和 0.5 元。谭待在 12 月提到的视频理解报价折合每百万 Token 3 元。模型、模态和输入输出计费条件有差异，这些历史报价只说明当时的试用门槛。供给侧除了优化模型结构，火山还把负载高峰错开的业务放在一起调度，减少闲置，并将处理输入的预填充（Prefill）和逐个生成 Token 的解码（Decode）分开调度。谭待估计混合调度可能“省三到四倍”，未交代比较基线和节省的是哪项资源，无法据此推算客户账单或平台毛利。

##### 火山引擎公有云的阿喀琉斯之踵

> [公有云，火山引擎的阿喀琉斯之踵](https://mp.weixin.qq.com/s/zsKitb3H80QsloEXFafv4g)

* **现状**：
  * 火山引擎在AI方面高歌猛进（SeeDance 2.0、春晚亮相），技术积累、团队、现金、数据优势显著
  * 从公有云切入市场，积累了近百亿规模
  * 但因AI快速发展，全部资源投入AI产品，对公有云关注度明显降低

* **未来形态判断**：
  * 云和AI将是一体的，数据在云上，AI即软件
  * 即便模型再厉害，没有云也无法完成业务闭环

* **火山云当前的问题**：
  * 兼容性、适配性、可用性、可达性等与头部玩家（AWS、阿里云）差距大
  * 更多用于纯服务器场景或边缘不重要应用
  * 复杂应用、重要应用、高可靠性/访问量要求的应用，大多数人不会选择

* **恶性循环**：
  * 用户少 → 产品能力提升缓慢困难 → 差距进一步拉大

* **未来风险**：
  * 客户两种选择：火山AI+友商云，或直接转向友商云+AI一体解决方案
  * 若火山公有云达不到需求，客户更多可能选择后者
  * 最终可能在AI上看似胜出，但败在公有云上

* **具体能力瓶颈预判（基于行业对比）**：

  **基础能力层面**：
  * **计算服务**：
    - 实例规格丰富度：与阿里云/ AWS相比，实例类型（如GPU实例族、内存优化型、计算优化型等）可能不够全面
    - 地域覆盖：数据中心节点数量和地域覆盖广度不足，影响低延迟访问和跨地域容灾
  * **存储服务**：
    - 对象存储：TOS在跨区域复制、生命周期管理、冷归档存储等高级特性上可能与OSS/S3有差距
    - 块存储：云盘性能（IOPS、吞吐量）、快照管理、跨可用区迁移能力
  * **网络服务**：
    - VPC功能：NAT网关、负载均衡（SLB/CLB）的高级特性（如会话保持、权重配置、SSL证书管理）
    - CDN：节点覆盖、缓存策略、HTTPS加速、视频点播/直播优化
  * **数据库服务**：
    - 托管数据库种类：关系型数据库（MySQL/PostgreSQL/Oracle）、NoSQL数据库（MongoDB/Redis/Cassandra）、NewSQL数据库的版本支持和功能完善度（参考笔记中MongoDB对比：阿里云支持到8.0，火山到6.0）
    - 高级功能：读写分离、自动扩容、备份恢复（PITR时间点恢复）、性能诊断工具

  **高级能力层面**：
  * **云原生服务**：
    - Kubernetes托管服务（VKE vs ACK/EKS）：节点自动扩缩容、集群升级策略、多集群管理、服务网格（Istio）集成
    - Serverless服务：函数计算（FC）的冷启动时间、触发器支持、运行时环境多样性
  * **AI基础设施**：
    - GPU集群调度：RDMA网络支持、分布式训练框架（PyTorch/TensorFlow）优化、弹性训练作业管理
    - 向量数据库：托管向量检索服务的性能、规模、与大模型的集成度
  * **安全与合规**：
    - 等保合规：等保三级/四级认证覆盖范围、安全审计日志、漏洞扫描、WAF防护
    - 身份认证：IDaaS多租户身份管理、SSO集成、权限管理细粒度
  * **可观测性与运维**：
    - 监控服务：Prometheus/VMP集成、应用性能监控（APM）、日志服务（SLS）、全链路追踪
    - 自动化运维：云监控告警、自动弹性伸缩、故障自愈能力
  * **生态与集成**：
    - 第三方服务集成：Marketplace应用市场丰富度、与开源工具（Terraform、Helm）的兼容性
    - 迁移工具：从友商云（阿里云/AWS）迁移到火山云的工具链完善度和成本

* **恶性循环强化机制**：
  * 头部客户（金融、汽车、游戏等）选择阿里云/AWS（参考IDC报告：阿里云金融43%、汽车40%、游戏41%）
  * 缺少头部客户反馈 → 产品迭代慢 → 能力差距进一步拉大
  * 未来云+AI一体化场景（数据在云上、AI即软件）需要更强的基础设施协同，火山云可能难以支撑

##### 

##### [第一期|云上视界新看法](https://www.volcengine.com/docs/6703/101619) 视频云

* 定义：制作、存储、处理、分发、分析、审核、检索、推荐、理解等
  * 完整的市场包括：公有云、私有云、混合云基础设施、视频内容分发网络、面向视频应用场景的云解决方案
* 场景：远程特点
  * 点播：编解码、存储分发
  * 直播：基于直播，有上行加速、WebRTC方案
  * 音视频通信：增加了时延、稳定性要求
* 市场：70亿美元量级
  * 未来五年增长方向：传统行业的视频云需求
  * 技术演进方向：高清、交互、with AI
  * 医疗行业的碎片化，让视频云应用不易
* 对内到对外角色的转化
  * 专精 -> 通用：更清晰地划分业务层次，需要做原子化拆分、设计更精细的API
  * 客户考核发生变化：以前是结果导向，现在需要考虑最佳实践方案和行业通用方案对齐
  * 灵活性：更多的适配工作
  * 团队人员思维转变：由专精到更注重全面性、服务性

##### [特别版第一期|效率竞争时代，如何构建敏捷的数字化生产力](https://www.volcengine.com/docs/6703/130251)

* 不确定的外部环境：阵地在，敌人没了
* 数字化的意义，提升企业的“变”的能力：1. 对外业务效果；2. 对内管理效率
* 深势科技联合创始人兼首席科学家张林峰
  * AI for science，分子动力学、蛋白结构预测
  * 痛点是规模化，上云是被推着走
  * 技术方案的复杂度和业务规模挂钩 --> 上成熟的云，能减少踩坑，帮助在业务的一些关键点获取突破
* 火山引擎的效率优势
  * 软硬件技术创新，运营技术（大规模并池）
  * 敏捷性，云原生全栈能力
    * 核心云原生基础
    * 融合化：云原生+ML；云原生+数仓
    * 敏捷的概念是相对的，行业内部比较的（我的理解，云/平台等，让行业内卷。。。）
  * 行业抽象：金融等
* 云原生改造能力：利用云上最新的技术特性，进行业务实践改造，帮助满足增长需求
  * 容器、微服务、存算分离、低代码、serverless
  * 改造期间需要保证原有架构的运行，因此需要长期规划
    * 无状态服务容器化 -> 有状态服务 -> 多云适配 -> 微服务治理
    * 敏捷问题 -> 成本问题 -> 治理问题
  * e.g. 弹性能力解决业务扩缩容问题
  * e.g. 本土到全球化发布的改造问题
  * e.g. 创新业务，利用特色能力
* 面向未来的数字化合作模式：深势 with VolEngine
  * 突破舒适区，互相学习提升认知
  * 深势的痛点是idea的快速落地，因此给创新的土壤以更好的生态
  * 聪明的客户，从“自发”到“自觉”
*  火山引擎的业务优势：服务“聪明的客户”，提供合适的特性，帮助客户“主动进化”，和客户共同成长
  * 多云时代，云和业务发展的适应性，比如Paas接入多种IaaS的能力、cdn和rpc等能力
  * 内容和创意上的特性：数分、Machine Learning
  * 如何和业务共同成长，并发挥自己的差异化优势
    * 产品设计中的同理心，在内部有演进，对外服务的时候同样能有演进

##### [第二期|火山引擎支招应对云原生实践难点](https://www.volcengine.com/docs/6703/130703)

* 国内云原生的发展阶段：强调企业的整体应用面向云去设计
  * “开发+设计+运维”的理念
  * 以15-20年为周期，目前处于1/4~1/3的阶段，成长期

* 行业视角：**老问题老办法，新问题新办法**
  * 传统行业：金融电信政府交通，有自己的IT系统，单体架构可能经过了大量的迭代，比较成熟了
  * 传统行业中的新领域：自动驾驶、仿真
  * e.g. 晶泰科技，AI药物研发
  * e.g. 华联证券海豚股票APP
    * z世代，内容视频化、功能智能化、体验游戏化、平台社交化、推送个性化
    * 需求：内容连续性+弹性+内容服务
* 为什么海量算力问题是难题？
  * 算力哪里来
  * 如何管理海量算力
    * 潮汐问题

  * 如何提高算力的使用效率
    * 弹性调度：资源分配调度器、二进制分发（影响任务的拉起时间）
      * 用VKE解决二进制分发问题

    * GPU集群调度：网络要求高，云上RDMA
      * 192节点 4*200G RDMA集群

  * 如何判断是否充分发挥了算力价值

* 底层高效稳定，上层灵活多变
  * 如何实现上层对底层的infra awareness：容器平台、k8s调度平台
    * k8s知道底层设施状态
    * node discovery function

  * 软硬一体、异构计算，让算力更高效
    * 针对workload优化：intel crypto-ni、avx512、取多列数据

* 关于高可用
  * 分两个层面，一是基础设施层面，二是架构设计层面

  * 全生命周期管理：软件开发运维测试发布
    * design for failure: k8s的设计理念
    * 兼容性的设计，比如容器内静态IP的能力，满足传统应用的发现、调度、特定运维需求

  * 多机房容灾

* 关于弹性
  * 单体应用的互动性设计的bottleneck是瞬息万变的，不容易做弹性
  * 微服务：解耦复杂问题
* 云原生的发展
  * 容器 -> k8s -> 函数计算、无服务计算、云原生引擎（WebAssembly, Dapr）
  * 调度引擎
  * 从应用的角度：云原生在往上走（往企业产生价值的部分走）
  * AIOps
  * 软硬一体
  * 2025年中国数字化转型的费用规模将达到5000亿元


##### [特别版第二期|“内容为王”的时代，体验创新如何助力业务增长](https://www.volcengine.com/docs/6703/130862)

* 泰康保险
  * 移动互联网时代，先是保险上手机端，然后提升内容能力与用户互动
  * 信息源：官宣类、营销类
    * 火山引擎提供的内容加工能力，能快速结合，官方消息+企业自己的理解，进行二次创作
    * 释放剪映的PaaS能力
  * 好的商业模式 + 好的大规模科技能力
    * 取长补短，最重要的是自己的产品
  * 是否要从非数字原生企业改造为数字原生企业？
    * 现有的：金融属性 -> 保险+医养康宁服务（大健康生态企业）
    * 当战略布局变化后，利用数字化进行一系列的重组重构，形成最有效率的商业模式
    * 数字原生不是0和1，而是一条线
* 云上增长三要素：体验创新+数据驱动+敏捷迭代（泰康视角）
  * 体验创新：字节提供数据驱动下体验迭代的技术体系，文字、图片、视频、直播、元宇宙
  * 数据驱动：非数字原生企业的玩法完全不一样，存在线下特征
    * 线下数据加点：公司/经纪人/客户
    * 关键点在数据采集端，如何做好“数字孪生”
    * 从O2O到OMO 结合线上与线下 [ref1](https://www.sohu.com/a/609824185_121124322), [ref2](https://blog.shopline.hk/what-is-omo/)
    * 具体措施：
      * 作业在手机端完成（前提是合规）
      * abtest的应用
      * 三大在线：客户在线（3kw）、代理人在线、员工在线
    * 获客：从公域（微信系、字节系）到私域
      * 能否打通公域和私域？
        * 公私域的概念是相对的
        * 私域侧重服务
        * 数据效率：联邦学习、隐私计算等技术
  * 敏捷迭代
* 字节角度
  * 和“趋势型企业”合作共创，思考多方的优劣势
  * tob称竞品、toc称友商，经常有多个巨头服务同一个客户
  * 既解决大规模的问题，又解决小而美的问题
* 泰康视角点评各大云服务，很圆滑。。
  * 字节：内容
  * 腾讯：社交
  * 阿里：金融、电商
  * 百度：AI

##### [特别版第三期|数字经济时代，如何让数据真正驱动业务增长](https://www.volcengine.com/docs/6703/158929)

* 人物
  * 伊利集团数字化中心总经理尚直虎
  * 财经作家、890新商学以及蓝狮子出版创始人吴晓波
* 云服务对制造业企业的重要性
  * 云作为底座：IaaS
  * 云作为平台：PaaS（对外、对内）、Saas（运营、营销）
  * 云厂商的生态相比技术对实体企业更有意义
  * 互联网公司已经和实体经济耦合在一起
* 伊利
  * 大营销+大工业
  * 转型过程：从单点到多点到系统聚合，2019年启动
    * 核心：拥抱云、持续沉淀高价值数据资产
    * 各种数字化技术：会员系统、供应链系统、制造智能化、消费者触达能力、产品多元化
    * VR探索工厂设备检测
  * 用了一两年做数字化转型，先规划数据架构，再建设数据治理体系，再沉淀出“普惠高效智能”
  * 如何面对有的中层干部用不好数字技术的问题
    * 答的角度挺有意思，说从普惠的角度，要降低数字技术的使用门槛
  * 与字节的合作：短期任务驱动、长期产品战略驱动，POC->Project->Product->Platform
    * 抖音上面食品最大的品牌，兴趣电商
    * AR足球营销
    * 数据：从EIP系统到数据中台，人们总是短期高估长期低估技术价值
    * “须尽欢”冰淇淋，找合适的KOL，数据驱动从30多个创意实现2、3个创意方向
* 德国经验：先做云仓储，数字化工厂；   中国习惯是先解决终端问题
  * 区别的原因在于增长率
  * 生产端与营销端
* 不同体量的公司，提供的ToB能力有什么区别？
  * 小公司：对营销更关注，标准化的方案（比如直播间怎么做装修）
* 如何利用数据：一是“数据飞轮”，分四步；二是企业文化
  * 业务数字化
    * 背景：数字化转型，整个ToB市场有30%的客户白花钱了
    * 平台提供解决方案还是任务给客户？
      * 取决于平台自己是否Know-how，是否能起到coach的角色
    * 通用工具：数字埋点埋在哪是行业Know-how，埋点更精准和数据治理是平台能力
    * 做的好坏，老板和中层干部很重要
  * 数字协同
    * 打通不同部门，涉及组织变化
    * 数据权限问题（腰部中层能很好地利用数据）
    * 具体技术：流式计算、实时数仓、分库分表，ByteHouse
  * 数字创新
  * 数据评估
    * abtest
    * 积累数据
  * 再回到业务数字化
  * 关于企业文化
    * 业务部门和数据部门如何协同
    * 数据部门分为数据系统和数据业务BP，数据BP提升业务团队和数据团队的配合能力
* [字节跳动杨震原：抖音电商是如何实现数据驱动的？](https://zhuanlan.zhihu.com/p/546045914)
  * 实时数仓：实时大屏、实时分析、实时预警、实时营销
    * 数据一致性问题
  * 数据BP的标准“0987”：1）支持业务敏捷迭代；2）通过量化指标度量数据中台的工作
    * “0”：第一维度，关注稳定性指标，指数据中台产生数据要稳定，做到故障数SLA故障清零；
    * 数据丢了、数据错了（埋点错了、顺序错了）
    * “9”：第二维度，关注需求满足度，业务需求满足率要达到90%；
    * “8”：第三维度，关注数据中台数仓完善度，分析师查询覆盖率达到80%；
    * 数据覆盖问题，比如提前join之类的，利用ML、软硬加速等
    * “7“：第四维度，关注用户满意度，我们用NPS指标来看服务满意度，向业务同学收集调查问卷，目标NPS是70%。
      * [关于客户体验你必须知道的3大指标：CSAT/NPS/CES](https://zhuanlan.zhihu.com/p/30268198)
  * 数据治理
    * 分布式治理：要有治理委员会去制定各种标准，这些标准也都是从业务上传，在每个业务中也会有专人负责治理工作，让治理工作自下而上产生出来。
    * 经验复用
    * 经验沉淀到工具（DataLeap）

![img](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/bytedance-data-platform.png)

* 如何将抖音的能力融入火山中
  * 火山做的包括公域和私域的一些事情，比如素材层面的剪映、投放层面通过火山引擎获得更细的用户画像颗粒度、直播间的装修、达人的匹配
  * [火山“万有计划”](https://www.volcengine.com/docs/6359/129308)
    * 抖音集团 资源、商机、品牌、产品、技术、政策与运营 等七大价值

##### TODO [2023第一期|如何通过大模型应用，创新用户体验](https://www.volcengine.com/docs/6703/1113728)

##### [火山引擎领跑Gartner®全球AI应⽤开发平台「挑战者」象限](https://mp.weixin.qq.com/s/Ehdo0fUzQEcd1jKPkrQMfQ)

* Gartner® 2025年度全球《AI应用开发平台魔力象限》报告将火山引擎评为“挑战者”，其“执行能力”维度位列全球第五、中国第一。
* 核心产品：豆包大模型、火山方舟大模型服务平台 (MaaS)。
    * IDC报告显示，2025年上半年中国公有云大模型服务市场，火山引擎以49.2%的份额位居第一。此处旧引用未注明营收/调用量及模态范围，不与[2026H1 营收份额](#maas市场结构与竞争壁垒)直接作同比比较。
    * 豆包大模型家族拥有全模态、全尺寸，日均处理30万亿 Tokens。
* 火山方舟平台围绕“用好模型”，推出一系列框架、工具、产品，支撑AI应用更易落地，解决复杂 Agent 任务。
    * 开源强化学习框架 `veRL`。
    * 上下文工程产品：`PromptPilot`、`Responses API`、`Viking` 记忆库。

<img src="./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/image-20251119172603849.png" alt="image-20251119172603849" style="zoom:50%;" />

##### [2024 冬季 Force 原动力大会：AI Cloud 与 Agent 战略](https://mp.weixin.qq.com/s/5gctyoqHWGHF0aDInW5Swg)

* **战略升级与决心**
  * **营收目标上调**：2021 年定下的千亿元年营收目标，金额上调数百亿元（实现周期 2029-2031 年不变）。
  * **信心来源**：MaaS 收入超预期；豆包大模型能力提升带动 Token 增长。
  * **竞争态势**：
    * **后发优势**：“后发有劣势也有优势，关键是把手里的牌打好。”
    * **加速度最重要**：基础大模型追赶 + 业务规模追赶。
    * **ToC/ToB 协同**：品牌优势 + 积累的 know-how（不仅仅是卖云，而是输出经验）。
    * **市场地位**：日均 Token 处理量超 50 万亿（2025.12），外部万亿 Token 客户超 100 家（>AWS 2倍）。
* **技术演进：从 MaaS 到 Agent 全栈**
  * **开发范式变革**：从 `if-else` 定义工作流 $\rightarrow$ 基于 Prompt 和模型驱动 Agent。
  * **运维范式变革**：从管理服务器 (Ops) $\rightarrow$ 运营数字员工 (Agent Ops)。
  * **全栈体系**：搭建 MaaS $\rightarrow$ Agent 开发 $\rightarrow$ 运营的全栈产品；封装 Agent API（对话、搜索、思考），降低调用门槛。
* **模型产品升级**
  * **豆包 1.8**：
    * 强化多轮指令遵循与 OS Agent 能力。
    * **长视频理解**：支持 1.5 小时视频（5秒1帧）。场景举例：小区车被划，模型可处理监控长视频快速定位事实片段。
  * **Seedance 1.5 pro（视频生成）**：
    * **核心差异**：细节（音画同步、多语言、方言）。
    * **能力**：解决中文对口型难题，支持四川话/陕西话等方言，多人多语言对话，电影级质感。
  * **豆包 2.0**：训练中，预期在功能和表现上有“非常大的跃迁”。
  * **豆包手机助手**：GUI 操作能力（对外开放谨慎）；视觉理解能力提升。
* **商业化与新定价逻辑**
  * **“节省计划”**：从“单点降价”转向“整体 ROI”。
  * **覆盖范围**：豆包系列、DeepSeek/Moonshot 等开源模型、向量数据库、Trae 等周边产品。
  * **逻辑**：客户深入使用 AI 会调用多种模型组合，整体打包降低试错成本（用得越多，省得更多）。






### ML ToB

>  [Z Potentials｜高策，27岁离开腾讯字节创业，如何5个月获300万下载和品类第一的弯道超车？](https://mp.weixin.qq.com/s/S9wnlCt89cSn_7N4QCPOeQ)

* 回顾历史，所有关注workflow、分布式、并行的公司发展得都没有那么好，而Weights&Biases可能是上一代AI里面发展最好的公司，我觉得最大的原因就是关注到了一个别人没有关注到的点。它从易用性、从小团队出发，跑出了类似于PLG的感觉，大家现在一想到experiement checking都会想到Weights&Biases。
* Cases
  * 还有一个例子是HashiCorp。它就是靠着自己前瞻性的想法，把多云这件事情做得特别早，在只有一个云的时候就开始做了。在2012年它就做了非常多的多云工具，比如terraform，没有任何竞争。那个时候我会觉得这东西真是没用，但是现在大家一想到多云肯定都会先想到它，同时它的易用性做的真的太好了。
  * envd深度参考了HashiCorp的第一个开源的项目，Vagrant。它产生的背景是在没有docker的时候让用户通过声明式的方式写一个类似docker file的描述文件，构建一个基于虚拟机的开发环境出来。虽然比较重而且要花五六分钟，但是在当时是一个非常革命性的东西。当时配置开发环境是非常复杂的，没有docker也没有环境隔离。有了Vagrant之后，他们可以在虚拟机里做，并且可以只描述想要的东西而不关心实现和安装。
* serverless inference
  * 大家都发现这是一个很好的市场。因为它是全托管的，类似于公有云，技术优化可以降低成本，而且通过降低成本产生的利润完全是自己保留的，商业模式非常类似于Snowflake。
  * 相应地，竞争激烈、替换成本低
* LLM给ML ToB带来的变化
  * 在上一代AI中，通常是一个团队负责整个流程。团队中有数据科学家和机器学习工程师，数据科学家负责训练模型，机器学习工程师负责部署模型，但整体是一个团队。最大的问题在于，真正产生商业价值的是数据科学家，也就是负责训练的人。因为只有通过训练才能获得一个好的模型，这些模型才能产生业务价值。因此，训练人员在团队中有最大的发言权，并决定团队需要什么样的工具。
    * 这些训练人员在训练时往往是单机操作、针对具体问题建模，需要深厚的经验和特定领域知识，如神经网络结构设计和数据预处理等。很多时候，他们并不是计算机科学出身，而是专门学机器学习或数学的，他们是真正产生价值的人。
  * 现在使用模型训练的人，更多是架构师+算法
  * 现在使用推理的受众，和以前有很大不同，更广泛
    * 他们不再需要传统意义上的高易用性工具，而是需要一些新的工具，比如AI Gateway，它强调的是上线后和开发运维（DevOps）环节的应用，而不是开发过程中的效率提升。

#### GPU、火山引擎

* [火山引擎 ML 平台 PR 文章](https://hub.baai.ac.cn/view/19131)
  * 性能优化、资源调度、开发机、硬件矩阵等优势

##### Intro

* spot instances + gpu fractionalization技术是组合拳
  * ![image-20250915181313568](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/image-20250915181313568.png)

##### Spot Instance

> https://www.youtube.com/watch?v=4tHr75KKIeU

![image-20250915180613681](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/image-20250915180613681.png)

![image-20250915181050757](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/image-20250915181050757.png)

![image-20250915181105619](./%E4%BA%91%E5%8E%9F%E7%94%9F-ToB/image-20250915181105619.png)

#### 推荐系统

BytePlus: https://www.byteplus.com/en/product/recommend

#### 其它

* [一篇 AIoT ToB 的文章，讲人脸识别打卡上班系统](https://mp.weixin.qq.com/s/wSl8KOp48ntDjggo0FLQxA)
  * 核心的问题是许多项目都是不同的场景和方向，后台产研资源无法统筹规划，所以很难走上规模化的道路。
  * 营销中用了“减法”思路。先把业务方向聚敛到**一个核心场景**——刷脸通行。**四个方案场景**——企业刷脸+迎宾、写字楼刷脸+访客、写字楼刷脸+电梯控制、企业刷脸+考勤
    * 确定刷脸通行场景是因为我司的技术能力强，在不同光线条件下的精度是行业顶尖的。这部分算法的研发和数据资源很充足，不需要负担额外的成本。
    * 选择企业和写字楼是因为这类客户是高端客户，价格敏感度低。
  * 选择做标准产品。同时把方案和项目开放给渠道伙伴。
  * 砍渠道：对每家渠道都做了能力评定和准入要求，提供商机，做技术支持和辅导
    * 评估回购渠道自己开发的解决方案，在渠道平台共享销售

* Google Pixel 的一些功能
  * More people than ever rely on their phone cameras to record their daily lives and for artistic expression. The clever application of ML to computational photography has continued to advance the capabilities of phone cameras, making them easier to use, improving performance, and resulting in higher-quality images. Advances, such as [improved HDR+](https://ai.googleblog.com/2021/04/hdr-with-bracketing-on-pixel-phones.html), the ability to [take pictures in very low light](https://ai.googleblog.com/2019/11/astrophotography-with-night-sight-on.html), better handling of [portraits](https://ai.googleblog.com/2018/11/learning-to-predict-depth-on-pixel-3.html), and efforts to make cameras more inclusive [so they work for all skin tones](https://store.google.com/intl/en/discover/realtone/), yield better photos that are more true to the photographer’s vision and to their subjects. Such photos can be further improved using the powerful ML-based tools now available in Google Photos, like [cinematic photos](https://ai.googleblog.com/2021/02/the-technology-behind-cinematic-photos.html), [noise and blur reduction](https://ai.googleblog.com/2021/06/take-all-your-pictures-to-cleaners-with.html), and the [Magic Eraser](https://blog.google/products/photos/magic-eraser/).
  * In addition to using their phones for creative expression, many people rely on them to help communicate with others across languages and modalities in real-time using [Live Translate](https://blog.google/products/pixel/meet-pixel-6-pixel-6-pro/) in messaging apps and [Live Caption](https://support.google.com/accessibility/android/answer/9350862?hl=en#) for [phone calls](https://blog.google/outreach-initiatives/accessibility/live-relay-phone-calls-io/). Speech recognition accuracy has continued to make substantial improvements thanks to techniques like [self-supervised learning](https://arxiv.org/abs/2010.10504) and [noisy student training](https://arxiv.org/abs/2005.09629), with marked improvements for accented speech, [noisy conditions or environments with overlapping speech](https://ai.googleblog.com/2020/11/improving-on-device-speech-recognition.html), and across many languages. Building on advances in text-to-speech synthesis, people can listen to web pages and articles using our [Read Aloud](https://youtu.be/psEX5jPkYiw) technology on a [growing number](https://blog.google/intl/en-in/company-news/outreach-initiatives/partnering-jio-help-bring-promise-internet-connectivity-and-affordability-everyone/) of [platforms](https://blog.google/products/chromebooks/accessibility-features/), making information more available across barriers of modality and languages. Live speech translations in the [Google Translate](https://blog.google/products/translate/one-billion-installs/) app have become significantly better by [stabilizing the translations](https://ai.googleblog.com/2021/01/stabilizing-live-speech-translation-in.html) that are generated on-the-fly, and high quality, robust and responsible [direct speech-to-speech translation](https://ai.googleblog.com/2021/09/high-quality-robust-and-responsible.html) provides a much better user experience in communicating with people speaking a different language. New work on combining ML with traditional codec approaches in the [Lyra speech codec](https://ai.googleblog.com/2021/02/lyra-new-very-low-bitrate-codec-for.html) and the more general [SoundStream audio codec](https://ai.googleblog.com/2021/08/soundstream-end-to-end-neural-audio.html) enables higher fidelity speech, music, and other sounds to be communicated reliably at much lower bitrate.
  * Everyday interactions are becoming much more natural with features like [automatic call screening](https://blog.google/products/pixel/phone-app-updates/) and ML agents that will [wait on hold for you](https://blog.google/products/pixel/phone-app-updates/), thanks to [advances in Duplex](https://blog.google/technology/ai/duplex-helpful-updates/). Even short tasks that users may perform frequently have been improved with tools such as [Smart Text Selection](https://ai.googleblog.com/2021/11/predicting-text-selections-with.html), which automatically selects entities like phone numbers or addresses for easy copy and pasting, and [grammar correction as you type](https://ai.googleblog.com/2021/10/grammar-correction-as-you-type-on-pixel.html) on Pixel 6 phones. In addition, [Screen Attention](https://support.google.com/pixelphone/answer/6111557?hl=en) prevents the phone screen from dimming when you are looking at it and [improvements in gaze recognition](https://ai.googleblog.com/2021/05/accelerating-eye-movement-research-for.html) are opening up new use cases for accessibility and for [improved wellness and health](https://www.nature.com/articles/s41746-021-00415-6). ML is also enabling new methods for ensuring the safety of people and communities. For example, [Suspicious Message Alerts](https://support.google.com/messages/answer/11231641?hl=en) warn against possible phishing attacks and [Safer Routing](https://blog.google/products/maps/google-maps-101-ai-power-new-features-io-2021/) detects hard-braking events to suggest alternate routes.
