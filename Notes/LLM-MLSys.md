# LLM MLSys

[toc]

> https://cs.stanford.edu/~chrismre/#papers

## 训推系统

### Intro

#### 推理系统 Overview

![image-20251004020634191](./LLM-MLSys/image-20251004020634191.png)

![image-20251005030023014](./LLM-MLSys/image-20251005030023014.png)

#### 系统、算法、数据的共同演进

* **研究即工程**：Gemini 3 负责人指出，大模型研发已不再是单纯训练一个网络，而是构建一个围绕神经网络的**复杂系统**（System）。
* 算法与系统的边界日益模糊，硬件架构（如 TPU Pods）与模型架构（如 MoE）需协同设计。

> 来源：zartbot（署名“渣B”），[《置身 AI 内：读懂 AI 竞赛，必须读懂 AI 组织》](https://mp.weixin.qq.com/s/2WsGoQ9inC7Z7htCaSWGlw)，2026-10-12，§1.2–1.3、§2.2。组织分析属于作者观点；下列一手资料支持具体技术关系，不证明组织模式有普遍因果效果。

> 模型结构会改变通信模式，通信能力会影响并行策略，并行策略会影响显存占用和训练效率。数据的长度分布会改变计算负载，数据配比又会影响模型收敛。一个看起来属于算法的问题，到头来可能要靠调整通信来解决；一个看起来属于存储的问题，也可能要通过改变数据组织方式才能解决。算法、数据和基础设施之间，存在大量相互影响的关系。

**按端到端训练问题诊断，不能按部门归属提前确定解法。**表面症状所在层，不一定是最有效的修改层；各层的局部指标合格，也不代表整个实验足够快、稳定或有效。

| 耦合关系 | 共同判断的对象 |
| --- | --- |
| 模型结构 → 通信模式 → 并行策略 | 张量划分、专家路由、激活交换与网络拓扑共同决定通信量、频率及可重叠程度；平台当前不支持某条路径，不等于算法本身不可行。 |
| 并行策略 → 显存与训练效率 | 参数、梯度、优化器状态和激活如何分布；分片节省显存，同时改变通信、重算和流水线等待。不能只看单卡是否装得下。 |
| 长度分布 → 计算负载 | 在给定截断、padding／packing 与 batch 策略下，长度分布影响实际 token 工作量、负载偏斜与等待；改善吞吐时要检查是否改变样本语义。 |
| 数据配比 → 学习效果与达标成本 | 领域采样权重改变训练分布与能力表现；吞吐更高不自动意味着以更少时间达到同一质量目标。 |
| 数据组织 → 存储访问与预处理 | 小文件、随机访问、shuffle、分片和缓存会改变读取放大与等待；存储瓶颈可能需要重组数据管线，不能只靠扩容。 |

两个具体技术例证：

- [Megatron Core：Context Parallelism](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/features/context_parallel.html)沿序列维度切分输入与激活，以 KV 交换支持 attention；MQA／GQA 可减少 KV 通信量。增大 TP 虽可缓解 OOM，也可能缩短单层计算、降低隐藏通信延迟的空间。这正是模型、并行、显存与通信的联合取舍。2026-10-13 读取文档正文，未复现性能。
- [Anthropic：Distributed Shuffle](https://www.anthropic.com/research/engineering-challenges-interpretability)的早期实现让每个输出任务扫描全量数据，数据扩大后读取成为瓶颈；后改为多轮分片读取、局部打散与再分组。改变数据组织解决了工程阻塞，也让研究继续扩大。该文的可视化管线同样通过增加按数据分片的一轮整理，改善后续按 feature 读取。

[DoReMi v4 摘要](https://arxiv.org/abs/2305.10429v4)提供数据配比的研究例证：先用小代理模型估计领域权重，再重采样训练大模型；它支持“配比影响达标所需训练步骤”的判断，不能推出任意重配都会改善收敛。此次仅核对摘要。

优化记录应同时保留模型／数据版本、并行与拓扑配置、质量目标、step 时间分布、数据等待、通信暴露时间、显存峰值及故障重算。评价对象是完成可信实验或达到同一质量目标的总成本；部门 GPU 利用率、平均带宽与存储顺序吞吐只是诊断输入。协作安排见[研究协作](./非技术知识.md#研究协作工单交付与共同定义问题)。

跨层诊断与故障边界见[共同假设检查](#跨层诊断重新检查共同假设与故障边界)；组织层面的资源、激励、研究团队与 AI 应用框架见[AI 组织](./非技术知识.md#ai-组织资源信息激励与探索)。

![image-20251005213702242](./LLM-MLSys/image-20251005213702242.png)

#### 硬件，内存互连、异构协同很关键

* LLM推理到底需要什么样的芯片？ https://wallstreetcn.com/articles/3709523
* 分离式架构按瓶颈拆资源：PD 分离拆推理阶段，[AFD](#attention-ffn-disaggregation-afd)拆层内算子；两者都要把通信、调度和状态驻留代价计入端到端收益。新硬件还需同时维护[通用编程模型与专用加速的边界](#通用编程模型与专用加速的边界)。
* 大规模在线推理的优化对象已经从单机 engine 扩展到跨集群协同系统：阶段分离、并行策略、KV 存储、负载均衡、故障转移和 API 编解码共同决定有效吞吐。生产案例见 [DeepInfer](#deepinfer生产推理系统不只是模型执行引擎)。

![image-20251005214302319](./LLM-MLSys/image-20251005214302319.png)

### 技术发展

* Memory Efficient Attention with Online Softmax (2021) -> FlashAttention in Megatron-LM (2022) 
* Continuous Batching (2022), Paged Attention (2023) -> vLLM, TensorRT-LLM (2023) 
* Speculative Sampling (2023) -> Everywhere in LLM Serving (2023)
* Sequence Parallel (2023) ->  Megatron-LLM (2023) 

### 业务目标：MFU、故障率等

> https://mp.weixin.qq.com/s/llalxX6miJRxy0-Vk8Ezpg

* MFU（Model FLOPs Utilization）
* 故障率：在大规模的集群中，推理请求的故障率，因为在一万张卡的集群中，如果每几分钟就有一张卡挂掉，那么这会影响整体效率，或者说看故障时间占在整个有效训练时间的占比，如果说是故障的时间占训练时间比例超过30%，也非常影响效率；

### LLM模型&资源决策

> * 微调的显存消耗小
> * 对于许多不需要 H 系列所有高级功能（如最高带宽的 NVLink、全面的 ECC 内存、特定的虚拟化支持或单卡最大显存）的场景，4090 是一个更经济的选择
>   * 注意4090功耗&散热吃亏，32B+ 模型需高功率电源（1000W+）和散热系统

![image-20250507030154296](./LLM-MLSys/image-20250507030154296.png)

* **低配使用（计算资源有限）**
  * Int4量化，约2K上下文

<table align="left">
<thead>
<tr>
<th style="text-align:center">模型（int4）</th>
<th style="text-align:center">所需显存GB</th>
<th>推荐GPU</th>
<th>参考模型</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align:center">0.5B</td>
<td style="text-align:center">&lt;5G</td>
<td></td>
<td>Qwen2-0.5B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">1.5B</td>
<td style="text-align:center">&lt;3G</td>
<td></td>
<td>Qwen-1_8B-Chat, Qwen2-1.5B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">6B</td>
<td style="text-align:center">4G</td>
<td></td>
<td>Yi-6B-Chat-4bits</td>
</tr>
<tr>
<td style="text-align:center">7B</td>
<td style="text-align:center">&lt;11G</td>
<td></td>
<td>Qwen2-7B-Instruct，Qwen-7B-Chat-Int4</td>
</tr>
<tr>
<td style="text-align:center">14B</td>
<td style="text-align:center">13G</td>
<td></td>
<td>Qwen-14B-Chat-Int4</td>
</tr>
<tr>
<td style="text-align:center">34B</td>
<td style="text-align:center">20G</td>
<td></td>
<td>Yi-34B-Chat-4bits</td>
</tr>
<tr>
<td style="text-align:center">57B</td>
<td style="text-align:center">&lt;35G</td>
<td></td>
<td>Qwen2-57B-A14B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">72B</td>
<td style="text-align:center">&lt;47G</td>
<td></td>
<td>Qwen2-72B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">130B</td>
<td style="text-align:center">-</td>
<td>8 * RTX 2080 Ti(11G) <br> 4 * RTX 3090(24G)</td>
<td>GLM-130B</td>
</tr>
<tr>
<td style="text-align:center">236B</td>
<td style="text-align:center">130G</td>
<td>8xA100(80G)</td>
<td>DeepSeek-V2-Chat</td>
</tr>
</tbody>
</table>
























* 中配
  * int8、4k/6k上下文

<table align="left">
<thead>
<tr>
<th style="text-align:center">模型（int8）</th>
<th style="text-align:center">所需显存GB</th>
<th>推荐GPU</th>
<th>参考模型</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align:center">0.5B</td>
<td style="text-align:center">6G</td>
<td></td>
<td>Qwen2-0.5B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">1.5B</td>
<td style="text-align:center">8G</td>
<td></td>
<td>Qwen2-1.5B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">6B</td>
<td style="text-align:center">8G</td>
<td></td>
<td>Yi-6B-Chat-8bits</td>
</tr>
<tr>
<td style="text-align:center">7B</td>
<td style="text-align:center">14G</td>
<td></td>
<td>Qwen2-7B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">14B</td>
<td style="text-align:center">27G</td>
<td></td>
<td>Qwen-14B-Chat-Int8</td>
</tr>
<tr>
<td style="text-align:center">34B</td>
<td style="text-align:center">38G</td>
<td></td>
<td>Yi-34B-Chat-8bits</td>
</tr>
<tr>
<td style="text-align:center">57B</td>
<td style="text-align:center">117G (bf16)</td>
<td></td>
<td>Qwen2-57B-A14B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">72B</td>
<td style="text-align:center">80G</td>
<td></td>
<td>Qwen2-72B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">130B</td>
<td style="text-align:center">-</td>
<td>8xRTX3090 (24G)</td>
<td>GLM-130B</td>
</tr>
<tr>
<td style="text-align:center">236B</td>
<td style="text-align:center">490G(bf16)</td>
<td>8xA100 (80G)</td>
<td>DeepSeek-V2-Chat</td>
</tr>
<tr>
<td style="text-align:center">340B</td>
<td style="text-align:center">-</td>
<td>16xA100(80G) <br>  16xH100(80G) <br>  8xH200</td>
<td>Nemotron-4-340B-Instruct</td>
</tr>
</tbody>
</table>




























* 高配
  * Bf16，32K上下文

<table align="left">
<thead>
<tr>
<th style="text-align:center">模型（fb16）</th>
<th style="text-align:center">所需显存GB</th>
<th>推荐GPU</th>
<th>参考模型</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align:center">0.5B</td>
<td style="text-align:center">27G</td>
<td></td>
<td>Qwen2-0.5B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">1.5B</td>
<td style="text-align:center">30G</td>
<td></td>
<td>Qwen2-1.5B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">6B</td>
<td style="text-align:center">20G</td>
<td></td>
<td>Yi-6B-200K</td>
</tr>
<tr>
<td style="text-align:center">7B</td>
<td style="text-align:center">43G</td>
<td></td>
<td>Qwen2-7B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">14B</td>
<td style="text-align:center">39G(8k)</td>
<td></td>
<td>Qwen-14B-Chat</td>
</tr>
<tr>
<td style="text-align:center">34B</td>
<td style="text-align:center">200G(200k)</td>
<td>4 x A800 (80 GB)</td>
<td>Yi-34B-200K</td>
</tr>
<tr>
<td style="text-align:center">57B</td>
<td style="text-align:center">117G</td>
<td></td>
<td>Qwen2-57B-A14B-Instruct</td>
</tr>
<tr>
<td style="text-align:center">72B</td>
<td style="text-align:center">209G</td>
<td></td>
<td>Qwen2-72B-Instruct</td>
</tr>
</tbody>
</table>























### DeepSeek-V3 (MoE)

* prefill
  * The minimum deployment unit of the prefilling stage consists of 4 nodes with 32 GPUs. The
    attention part employs 4-way Tensor Parallelism (TP4) with Sequence Parallelism (SP), com-
    bined with 8-way Data Parallelism (DP8). Its small TP size of 4 limits the overhead of TP
    communication. For the MoE part, we use 32-way Expert Parallelism (EP32), which ensures that
    each expert processes a sufficiently large batch size, thereby enhancing computational efficiency.
    For the MoE all-to-all communication, we use the same method as in training: first transferring
    tokens across nodes via IB, and then forwarding among the intra-node GPUs via NVLink. In
    particular, we use 1-way Tensor Parallelism for the dense MLPs in shallow layers to save TP
    communication.
    * **redundant experts**：For each GPU, besides the original 8 experts it
      hosts, it will also host one additional redundant expert
  * simultaneously process two micro-batches with similar computational workloads, **overlapping the attention and MoE of one micro-batch with the dispatch and combine of another.**
    * exploring a dynamic redundancy strategy for experts, where each GPU hosts
      more experts (e.g., 16 experts), but only 9 will be activated during each inference step

* decoding
  * The minimum deployment unit of the decoding stage consists of 40 nodes with 320 GPUs.
  * The attention part employs TP4 with SP, combined with DP80,
  * the MoE part uses EP320.
    * each GPU hosts only one expert, and 64 GPUs
      are responsible for hosting redundant experts and shared experts
    * the batch size per expert is relatively small (usually within 256 tokens), and the bottleneck is memory access rather than computation
      * **allocate only a small portion of SMs to dispatch+MoE+combine.**
  * 通信优化
    * DeepEp：leverage the IBGDA (NVIDIA, 2022) technology to further minimize latency and enhance communication efficiency.
    * **overlap the attention of one micro-batch with the dispatch+MoE+combine of another.**

### GLM-5.3-Flash (Ox-Alpha)：成本前沿架构与国芯推理

> 来源：智谱（Z.AI，2513.HK）2026 中期业绩公告（2026-08-31）；与 GLM-5.3 能力上界互补，Flash 面向高频、大规模、成本敏感调用。

* 架构
  * 总参 320B / 激活 18B / 45 层；**稀疏注意力 + 线性注意力混合**（保长上下文精度的同时大幅降低长上下文服务成本）
  * **mHC（manifold-constrained Hyperconnection，流形约束超连接）** 提升 Scaling 能力
  * 30T 级多模态预训练语料；正式发布前以匿名模型 Ox-Alpha 在 OpenCode / OpenRouter 接受真实调用检验
  * 上线首日冲至 OpenRouter 榜首并刷新单日 Token 用量纪录；6 天 Token 调用量超 62 万亿，带动平台整体调用量 +20%
  * 价格为 GLM-5.2 的 1/10，基准与实际应用中均优于 GLM-5.2
* 国芯推理（GLM-5.3-Flash 首次在超大流量中全面使用国产芯片集群，芯片间自研高带宽互联）
  * 规模：10 万级国产芯片，单位 Token 推理成本较年初下降 80%
  * 约束与解法：国产芯片内存容量/带宽受限，1M 上下文尤难 → 在 SGLang 基础上构建专用推理引擎，**以算力换带宽、以通信换显存**的定制优化
  * 集群层面：生产级 **Encode-Prefill-Decode 分离式架构**（多模态编码、prompt 预填充、逐 Token 解码拆成可独立调度/独立扩缩容的工作池）
  * 效果：与同一硬件初始基线相比端到端服务性能提升 3 倍；编码场景单 Token 国产芯片推理成本与主流进口卡性价比相当
  * 构建方式本身是 co-work 内部验证：推理引擎由 GLM-5.3 驱动的 infra agent 协助工程师开发优化算子、诊断性能瓶颈、改进部署栈，算子开发周期缩短一半
* 推理基建全过程与 RSI 叙事（Z.ai 2026-09 官方复盘）
  * 来源：Z.ai 官方 [Toward Recursive Self-Improvement: How GLM Built Its Own Inference Infrastructure](https://z.ai/blog/glm-built-its-inference-infrastructure)；中文二手整理：[智猩猩AI](https://mp.weixin.qq.com/s/79RNnZqgR4fth-wCtkHc6Q)（2026-09-17）
  * 规模与节奏：在 **10 万+ 国产 AI 加速器**集群上从零搭完整生产级推理服务，承载 GLM-5.3-Flash **全部**生产流量；从首次跑通到承担全部生产流量**不到两周**，端到端吞吐相对初始基线约 **3×**（中文稿写 3.2×）
  * 官方列举的技术栈：linear attention 与 LM Head 的**节点内张量并行**、**ReplaySSM**、**W8A8 量化**、INT8/FP8/BF16 混合精度 cache 量化、**Layer Split**，外加 **EPD（Encode-Prefill-Decode）解耦**架构；配合「以算力换带宽、以通信换显存」的定制优化，硬件利用率与单 Token 成本达到与主流 NVIDIA GPU 相当的水平
  * 环境约束（原文自述）：此前无人部署过这个规模的国产加速器集群；内存容量与带宽受限，同时还要支持新架构、1M 上下文与多模态请求，生态不成熟、kernel 支持不完整、大量本该有文档的地方只能靠推断
  * Ox-Alpha 匿名测试期：上线一周内成为 OpenCode 与 OpenRouter 上使用量最高的模型，6 天处理 **超过 62 万亿 Token**
  * agent 侧机制（dense feedback 三层 + 三个 case）见 [AI-Agent-Engineering.md - GLM Infra Agent](./AI-Agent-Engineering.md#glm-infra-agent把端到端指标拆成可归因的-dense-feedback-闭环)
* Scaling deep 判断（详见 AI-Algorithms）：推理成本已超训练成本（模型每天被调用数十亿次），最优点向「更小、训练更久」移动；MoE 把参数拆成总参（记多少）与激活参/深度（想多深）

## 成本和性能评估

* Intro
  * AIGC是大国的游戏
    * 欧洲受欧盟法案影响，ai发展没跟上

  * AI系统：记录数据、与人交互、机器学习分析、预测、干预人的决策

### MFU、HFU

* Hardware FLOPS Utilization

  * 考虑了计算换空间

* MFU（Model FLOPs Utilization）：

  * 评估GPU算力的有效利用率

* | 模型          | 参数规模 | MFU    | 硬件配置   |
  | ------------- | -------- | ------ | ---------- |
  | PaLM          | 540B     | 46.2%  | 6144 TPUv4 |
  | Megatron-LM   | 530B     | 56.0％ | 3072 A100  |
  | Mosaic ML     | 70B      | 43.36% | 128 H100   |
  | 字节MegaScale | 175B     | 55.2%  | 12,288 GPU |

### FLOPS

#### 从矩阵形状数参数与前向计算量

参数量数的是要存多少个权重，FLOPs 数的是这些权重和输入参与了多少次浮点运算。一次乘加按 2 FLOPs 计。设批大小为 $B$，每条序列长 $S$，隐藏维为 $h$。一个批次有 $BS$ 个 token，共用同一套权重。两个矩阵相乘时，有 $mn$ 个输出，每个输出是长度为 $k$ 的点积：

$$
(m\times k)(k\times n)\quad\Rightarrow\quad F\approx 2mkn.
$$

以一层标准多头注意力（MHA）加 SwiGLU 为例，只数主要矩阵乘，暂略偏置、归一化、softmax 和逐元素运算。

- **注意力投影**。Q、K、V 和输出投影 O 各有一个 $h\times h$ 的权重矩阵，每个 token 都用到这四个矩阵。
- **注意力打分与加权**。每个头用 $QK^\top$ 算位置之间的分数，再用概率矩阵 $P$ 乘 $V$ 汇总内容。按完整方阵计算，每条序列有 $S^2$ 对位置，各头的维度之和为 $h$。这两次乘法消耗算力，却没有新增可训练权重。
- **SwiGLU**。Gate 和 Up 各把 $h$ 维输入投影到 $d_{ff}$ 维，中间结果逐元素相乘后，Down 再投影回 $h$ 维。三个矩阵各有相同数量的权重。

$$
\begin{aligned}
N_{\rm proj}&=4h^2,                & F_{\rm proj}&\approx 8BSh^2,\\
N_{\rm score+mix}&=0,              & F_{\rm score+mix}&\approx 4BS^2h,\\
N_{\rm SwiGLU}&=3hd_{ff},          & F_{\rm SwiGLU}&\approx 6BShd_{ff}.
\end{aligned}
$$

![传统 GELU FFN 的串行投影与 SwiGLU 的双分支门控结构](./LLM-MLSys/gelu-ffn-vs-swiglu.svg)

**SwiGLU 的中间宽度为什么常取隐藏维的 $8/3$ 倍？** 图中 $d=d_{ff}$。忽略偏置，传统 FFN 的两块权重分别用于升维和降维。SwiGLU 多一块 Gate 权重，SiLU 和逐元素乘法都不增加参数。令两种 FFN 的权重总数相同：

$$
\underbrace{h(4h)+(4h)h}_{\text{传统 FFN}}
=\underbrace{h d_{ff}+h d_{ff}+d_{ff}h}_{\text{SwiGLU：Gate、Up、Down}}
\quad\Longrightarrow\quad
8h^2=3h d_{ff}
\quad\Longrightarrow\quad
d_{ff}=\tfrac83h.
$$

等预算下，中间宽度取原来 $4h$ 的三分之二。实际模型可按硬件对齐要求取整，所以估算时写作近似值。

**上下文多长时，注意力打分与加权才与所有线性投影一样贵？** 令前面算出的打分与加权 FLOPs 等于 Q/K/V/O 投影和 SwiGLU 的 FLOPs 之和，再代入等预算宽度：

$$
S_* = 2h+\tfrac32 d_{ff},\qquad d_{ff}\approx\tfrac83h\ \Rightarrow\ S_*\approx 6h.
$$

下面的逐算子代码沿用 $C=h$、$T=S$，使用两层投影、中间宽度为 $4C$ 的 GELU FFN。每层大矩阵共 $12C^2$ 个权重；计入原例的偏置和两组 LayerNorm 后为 $12C^2+13C$。按完整方阵计算，打分与加权在 $T=6C$ 时占一半，短于交点时线性投影占多数，远短于交点时才适合忽略二次项。原笔记的 GPT-3 175B 尺寸算例取 $C=12288$、$T=8192$，代入得 10%。若因果注意力内核跳过上三角，实际计算的位置对约减半，交点也随之变化。

$$
F_{\rm layer,fwd}\approx 24BTC^2+4BCT^2,\qquad
\frac{F_{\rm score+mix}}{F_{\rm layer,fwd}}\approx\frac{T}{6C+T}.
$$

```Python
# x : [B, T, C]
# B : batch_size
# T : seq_len
# C : dimension

x = layernorm(x)
q, k, v = qkv_proj(x).split()
# [B, T, C] x [C, 3C] -> [B, T, 3C]: 6BTC^2 FLOPS
attn = q @ k.T
# [B, T, C] x [B, C, T] = [B, T, T] : 2BT^2C FLOPS
attn = softmax(attn)
# 3BT^2*n_h, softmax计算量被忽略
y = attn @ v
# [B, T, T] x [B, T, C] -> [B,T, C] : 2BT^2C FLOPS
y = proj(y)
# [B, T, C] x [C, C] -> [B, T, C] : 2BTC^2
y = layernorm(y)
y = fc1(y)
# [B, T, C] x [C, 4C] -> [B, T, 4C] : 8BTC^2
y = gelu(y)
y = fc2(y)
# [B, T, 4C] x [4C, C] -> [B, T, C] : 8BTC^2
```

#### 从前向传播估算训练 FLOPs

设线性层输出为 $Y=XW$，上游传来的梯度为 $G$。反向传播要回答两个问题：输入变化会怎样影响损失，权重又该怎样更新？两者各需要一次与前向同量级的矩阵乘。

$$
\nabla_X L=GW^\top,\qquad \nabla_W L=X^\top G.
$$

因此一个参与计算的线性权重，每处理一个 token，前向约花 2 FLOPs，反向两次乘法再花 4 FLOPs。设 $N_{\rm active}$ 为每个 token 用到的主要线性权重数，$D$ 为处理的 token 总数。估单步时，$D$ 取这次更新在全部设备和梯度累积微批上合计处理的数据 token 数；估整轮训练时，取累计值。若完整重算一次前向以节省激活显存，每个权重、每个 token 再加约 2 FLOPs：

$$
F_{\rm train}\approx 6N_{\rm active}D,\qquad
F_{\rm train,full\ recompute}\approx 8N_{\rm active}D.
$$

这两式估的是线性层占主导时的训练计算量。选择性检查点只加实际重算的算子；长序列要另计上面的注意力二次项。词嵌入查表也不能按整张表每个 token 都做一次乘加来算。DeepSeek‑V3 共 671B 参数，每个 token 激活约 37B；据此粗估，每 token 的主要训练矩阵乘约 222 GFLOPs。未选中的专家仍需保存权重，容量按[训练显存](#训练显存)另算。[Kaplan 等，§2.1](https://arxiv.org/html/2001.08361v1) · [DeepSeek-V3 技术报告](https://arxiv.org/abs/2412.19437)

#### 从一次训练的 FLOPs 上界能反推什么

**Anthropic 披露的是整次训练的数量级。** 2026 年 12 月 4 日（北京时间 12 月 5 日），联合创始人 Sam McCandlish 表示，Anthropic 当年发布的多数 Claude 模型，单次训练的计算量低于 $10^{26}$ FLOPs，其中包括推动能力前沿的模型，很多还明显低于这条线。他在回复中明确说，统计范围包括预训练和强化学习（RL）。公开信息没有逐款给出数值或阶段占比，也没有交代教师生成合成数据、RL 采样推理等子项的具体归账方式。这个上界限定了所述模型的单次训练，公司的探索实验、消融和线上服务需要各自核算。[McCandlish 原帖](https://x.com/Sam_McCandlish/status/2128885908955160845) · [关于预训练和 RL 的直接回复](https://x.com/Sam_McCandlish/status/2128954716768104668) · [Anthropic 官方说明](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)

同一轮讨论里还有一张容易混淆的图。11 月 22 日，OpenAI 的 Jakub Pachocki 公布了模型在固定内部代码数据上的预训练交叉熵随时间的变化。12 月 4 日，Anthropic 的 Jared Kaplan 也公布了自家的曲线。**FLOPs 数训练做了多少次浮点运算，loss 衡量模型对评测文本的预测误差。** 两家公司用的评测集不同，曲线高度不能横向比较。即使在同一家，Claude 3.5、3.6、3.7 Sonnet 的预训练 loss 近乎相同，内部综合能力指数 AECI 却分别为 130、133、140。单看 loss 或训练 FLOPs 都推不出后训练带来的能力增量。[OpenAI 原文及脚注 3](https://openai.com/index/perplexity-and-intelligence/) · [Anthropic 图 1–3](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)

**先用有账可查的模型正算一遍。** DeepSeek‑V3 公布了每 token 激活约 37B 参数、预训练 14.8T token，以及预训练阶段 266.4 万 H800 卡时。把前两项代入线性层近似，再除以同一阶段的设备秒数：

$$
\begin{aligned}
C_{\rm pre,linear}
&\approx 6\times(37\times10^9)\times(14.8\times10^{12})
 =3.29\times10^{24}\ \mathrm{FLOPs},\\
P_{\rm effective}
&\approx \frac{3.2856\times10^{24}}{2.664\times10^6\times3600}
 \approx343\ \mathrm{TFLOP/s\ per\ GPU}.
\end{aligned}
$$

343 TFLOP/s 是按主要矩阵乘折算出的平均有效吞吐。长序列注意力、多 token 预测等额外计算没有逐项纳入，不能当成硬件计数器读数。报告中 278.8 万卡时还包括上下文扩展和后训练，用它作分母就混入了另外两个阶段。这里能做估算，是因为参数、token 和同阶段卡时三项都有公开值。[DeepSeek‑V3 技术报告，表 1](https://arxiv.org/html/2412.19437v2#S1)

**反过来，只知道总量，能算出多少预训练 token？** 设整次训练量为 $C_{\rm run}$，预训练占其中的比例为 $f$。在线性层主导、忽略重算与额外算子的预算模型下：

$$
6N_{\rm active}D_{\rm pre}\approx fC_{\rm run},\qquad
D_{\rm pre}\approx\frac{fC_{\rm run}}{6N_{\rm active}}.
$$

下表把**假想预算**放在 $10^{26}$ FLOPs 这条边界上。第一列预算把算力全部用来预训练，第二列预留 40% 给其他阶段。按相同激活参数量、相同阶段占比，实际预算若只有边界的一半，两列的 token 数也都减半。表中的参数量和占比均为教学假设。

| 每 token 激活参数 | 全部用于预训练 | 60% 用于预训练 |
| --- | ---: | ---: |
| 100B | 约 167T token | 100T token |
| 200B | 约 83T token | 50T token |

同一笔预算下，100B 激活参数训练 100T token，与 200B 训练 50T token，主要线性层消耗相同。对 MoE 还需知道每个 token 实际经过哪些专家，才能把激活参数换成总参数。**披露一个上界，只能约束这些量的组合。** RL 还有另一层区别：策略生成回答时主要做前向，随后用于梯度更新的 token 才经历前向和反向。同一个提示可以采多条回答，一条轨迹也可能被多次用于更新。把整次训练统一除以每 token 的训练 FLOPs，所得只是一笔等价预算，无法据此还原预训练语料量或 RL 生成量。

**再把预算换成集群时间。** FLOPs 是运算总量，FLOP/s 是每秒完成的运算数。设每卡在这类负载上、与分子统计口径一致的持续有效吞吐为 $P_{\rm eff}$，集群有 $G$ 张卡。已经使用有效吞吐时无需再乘一次利用率：

$$
H_{\rm GPU}=\frac{C}{3600P_{\rm eff}},\qquad
t_{\rm days}=\frac{H_{\rm GPU}}{24G}.
$$

举例，取边界值 $10^{26}$ FLOPs，假设每卡全程平均有效吞吐为 400 TFLOP/s，可折成约 **6944 万卡时**。1 万张卡持续工作约需 **289 天**；要在 100 天完成，约需 **2.89 万张卡**。这里没有指定 Claude 的芯片或集群。如果同一批卡在 RL 采样阶段受显存带宽限制，就要用各阶段自己的有效吞吐分别折算卡时再求和。要进一步估费用，还缺实际卡时单价；估电量，则缺实际平均功耗与机房开销。

#### 自回归解码的单步计算量

* GPT decoder推理
  * 结合GPU的FLOPS和DRAM内存带宽，容易计算得到GPT的训练是compute bound，推理是MBW bound

```Python
# qkv_cache : [B, T-1, 3C]
# x : [B, 1, C]
# B : batch_size
# T : seq_len
# C : dimension

x = layernorm(x)
qkv = qkv_proj(x)
# [B, 1, C] x [C, 3C] -> [B, 1, 3C]: 6BC^2 FLOPS
qkv = concat(qkv, qkv_cache)
# [B, 1, 3C], [B, T-1, 3C] -> [B, T, 3C]
q, k, v = qkv.split()
attn = q[:, -1, :] @ k.T
# [B, 1, C] x [B, C, T] = [B, 1, T] : 2BTC FLOPS
attn = softmax(attn)
y = attn @ v
# [B, 1, T] x [B, T, C] -> [B,1, C] : 2BTC FLOPS
y = proj(y)
# [B, 1, C] x [C, C] -> [B, 1, C] : 2BC^2
y = layernorm(y)
y = fc1(y)
# [B, 1, C] x [C, 4C] -> [B, 1, 4C] : 8BC^2
y = gelu(y)
y = fc2(y)
# [B, 1, 4C] x [4C, C] -> [B, 1, C] : 8BC^2
```



### 显存

#### 训练显存

MoE 的路由按 token 选择专家，而全参数训练要为所有专家保存模型状态。以 ZeRO 论文讨论的混合精度 Adam 为例，一份完整模型的每个参数占 16 字节：低精度权重和梯度各 2 字节，FP32 主权重、一阶矩和二阶矩各 4 字节。把这个配置用于 671B 总参数的模型，单份逻辑模型状态约为 10.74 TB（十进制）：

$$
M_{\rm states}=(2+2+4+4+4)N_{\rm total}\ \text{bytes}.
$$

这是给定精度和优化器的容量算例。估单卡峰值还要看哪些状态被分片、哪些在数据并行副本中重复驻留，再加上激活和临时缓冲区。DeepSeek-V3 报告给出的 37B 描述单个 token 的计算路径，不能据此推出实际每张卡占用多少显存。[ZeRO，§3](https://arxiv.org/html/1910.02054v3) · [DeepSeek-V3 技术报告](https://arxiv.org/abs/2412.19437)

![image-20250416153914190](./LLM-MLSys/image-20250416153914190.png)

* 7B模型：
  
  * float32: 70*10^8 * 4B = 26.7GB
  * 微调：考虑中间结果，100GB以上
* gpt-3：
  * Fp32参数：175B * 4 = 700GB
    * Fp16参数：326GB
  * 算上adam优化器2100GB
  * 混合精度训练：
    * fp16参数、fp32参数copy、fp16梯度、fp32梯度、fp32历史梯度滑动平均、fp32历史梯度平方和滑动平均
      * fp16梯度 在转换为 fp32梯度 后可以被释放
      * fp16参数 在fwd之后可以释放（事实上PyTorch的amp实现并不会这样）
    * 保守估计：`(1+2+1+2+2+2)*2*175=20*175=3500 GB`
    * 激进估计：`(2+2+2+2)*2*175=16*175GB`
  
* the 1.5B parameter GPT-2 model trained with sequence length of 1K and batch size of 32 requires about 60 GB of memory. 
  
  * Activation checkpointing reduce the activation memory by approximately the square root of the total activations. -> 8GB
  
  * For a GPT-2 like architecture the total activations is about 12 × hidden dim × batch × seq length × transformer layers.

#### 推理显存

![image-20251005140306148](./LLM-MLSys/image-20251005140306148.png)

* 8bit量化模型： 参数量1B 占用 1G 显存以上

### Token

```python
import tiktoken

def count_tokens(prompt):
    encoding = tiktoken.get_encoding("cl100k_base")
    num_tokens = len(encoding.encode(prompt))
    return num_tokens

prompt_text = "这是一个示例prompt"
token_count = count_tokens(prompt_text)
print(f"Prompt的token数量为: {token_count}")
```

### 性能、延时

* TTFT：time to first token，和input token长度相关
* TPOT / ITL
* TBT: time between tokens

#### 上下文写入参数的摊销成本

[SHINE](./AI-Algorithms.md#shine上下文到参数的超网络) 把文档先编码成可复用 LoRA，问答阶段省去原文。它把部分成本从每次问答移到写入阶段，并增加离线超网络训练、adapter 存储 / 加载 / 路由成本。比较时可以用以下核算式（工程分解，不是论文公式）：

$$
C_{\mathrm{param}}(Q)=\frac{C_{\mathrm{writer\ train}}}{K}
+C_{\mathrm{encode}}+C_{\mathrm{load}}+C_{\mathrm{store}}+Q\,C_{\mathrm{answer}},
$$

其中 $K$ 是训练成果实际服务的文档数，$Q$ 是同一 adapter 的问答次数，各项应统一为资源费用或 GPU 时间口径；离线训练的摊销费用不能直接加成在线请求延迟。ICL 基线应包括无缓存与 prefix-cache 命中两种情况；命中缓存可以复用文档 prefill，但 decode 仍需读取相关 KV。SHINE 也仍有文档编码计算、问题与历史的 prefill，以及 adapter 加载、额外计算与调度开销。

论文 Table 1 的适配 / 生成时间是 SHINE 0.3 / 11.0 秒，ICL 0 / 14.2 秒，SFT 29.3 / 11.0 秒；“约 98 倍”只对应指定 SFT 基线的适配时间比。SHINE / ICL 的 QA F1 为 55.6 / 69.4，不能视为同质量的端到端加速。实际服务应固定硬件、精度、输出长度、并发和质量阈值，分别测首次请求、warm adapter、缓存命中率、TTFT、TPOT、吞吐和总费用；复用次数多也不能自动弥补质量缺口。来源：[SHINE v3，Table 1](https://arxiv.org/html/2602.06358v3)。

### 训练成本

* O(10k) 规模的 GPU / TPU 集群
* LLaMA：2048 A100 21d
  * a100一个月几十刀，训一个几十万
* 人力成本：训练基础大模型，团队20人
  * 6个月准备、6个月训练、6个月微调，18个月训模型
  * 上下文能力提升之后，时效性会显著增强

* Note
  * 和芯片的对比：This “growth” is strikingly similar to the one involved in chip evolution where as the number of transistors increases (higher density on a chip) the cost for plants manufacturing  those chips skyrocket.  In  the case of chip manufacturing  the economics remained viable because new plants did cost more but they also produced many more chips so that till the middle lf the last decade the cost per chip was actually  decreasing generation over generation (one effect captured in the Moore’s law).
  * As with chips one may  wonder if there is a limit to the economic affordability (there sure is, it is just difficult  to pinpoint!).
  * TODO: https://www.wired.com/story/openai-ceo-sam-altman-the-age-of-giant-ai-models-is-already-over/

### 全球GPU供给

* 存量和增量

![image-20241019195324985](./LLM-MLSys/image-20241019195324985.png)

* 分布：

![image-20241019195345714](./LLM-MLSys/image-20241019195345714.png)

### 能源

* 一张H100 = 700W * 61% 年利用率 = 2.51个人的美国家庭

![image-20251007005621688](./LLM-MLSys/image-20251007005621688.png)

### 售价

* https://tiktoken.aigc2d.com/
  * 统计token数量
  * GPT-4o
    * output：15刀/1M token
    * input：5刀/1M token

## AI对话系统

### Intro

![image-20251005013903889](./LLM-MLSys/image-20251005013903889.png)

### 从故事续写到AI对话

#### Chat Template

![image-20251005012753518](./LLM-MLSys/image-20251005012753518.png)



#### 会话记忆 = kv cache

* ![image-20251005013326741](./LLM-MLSys/image-20251005013326741.png)

#### 「调度优化」

## Long-Context优化

### Intro

![image-20251005174802221](./LLM-MLSys/image-20251005174802221.png)

**Agent-based 方案**：MemAgent（ICLR 2026，字节 Seed + 清华 AIR）引入固定长度 memory panel + overwrite strategy，用 Multi-Conv RL 训练 memory update 策略，8K 上下文训练模型在 3.5M token 任务上性能损失 <5%，复杂度从 $$O(N^2)$$ 降为 $$O(N)$$。核心洞察：长上下文的本质不是更大窗口，而是"读、记、忘"的 memory policy。详见 [AI-Applied-Algorithms.md - Context-Engineering](./AI-Applied-Algorithms.md)

### 稀疏注意力：算法、Indexer 与并行工程

> 来源：[vLLM PR #54951](https://github.com/vllm-project/vllm/pull/54951)、合入版本的 [`PrefillRowShard`](https://github.com/vllm-project/vllm/blob/a9fd692db809fc31ea76cbc451c35a25873dd539/vllm/model_executor/layers/sparse_attn_indexer.py#L330-L369)、[分片规划器](https://github.com/vllm-project/vllm/blob/a9fd692db809fc31ea76cbc451c35a25873dd539/vllm/v1/attention/backends/mla/indexer.py#L208-L266)与[聚焦测试](https://github.com/vllm-project/vllm/blob/a9fd692db809fc31ea76cbc451c35a25873dd539/tests/v1/attention/test_indexer_tp_row_shard.py)。背景讨论：[为什么 M2 是 Full Attention](https://www.xiaohongshu.com/explore/69018843000000000703bb85)

#### 从 causal attention 到 row-wise top-k

设第 $l$ 层第 $i$ 个位置的输入为 $h_i^{l-1}$：

$$
q_i^l=W_Qh_i^{l-1},\qquad k_j^l=W_Kh_j^{l-1},\qquad v_j^l=W_Vh_j^{l-1}
$$

Dense causal attention 的第 $i$ 行只允许读取 $j\le i$ 的 Key / Value：

$$
o_i^l=\sum_{j\le i}\operatorname{softmax}_j\left(\frac{q_i^l(k_j^l)^\top}{\sqrt d}\right)v_j^l
$$

因果性限制的是每一行可见的列，并不要求先得到同层的 $o_{i-1}^l$ 才能计算 $o_i^l$。真正的数据依赖是：

$$
h_i^l\leftarrow \{h_1^{l-1},\ldots,h_i^{l-1}\},
\qquad
h_i^l\not\leftarrow h_{i-1}^l
$$

因此 Transformer layer 必须依次执行，但一个 layer 内已知 query token 的多行可以并行。Prefill 的 prompt token 全部已知；decode 则必须先生成 $x_i$，才能以它为输入预测 $x_{i+1}$。两者的执行边界详见「[Prefill、Decode 与 token 维并行](#prefilldecode-与-token-维并行)」。

稀疏注意力不再让每行读取全部历史位置。Indexer 先为第 $i$ 行生成候选分数并选出索引：

$$
I_i=\operatorname{TopK}_{j\le i}(s_{ij},k),
\qquad
o_i=\sum_{j\in I_i}\alpha_{ij}v_j
$$

这里的 top-k 是“为每个 query 选择历史 KV 位置”，不同于生成采样中的 top-k vocabulary filtering。每行 $I_i$ 只依赖本行 query、可见 Key 与 causal bounds，不读取 $I_{i-1}$；各行候选范围虽然不同，top-k 结果却没有行间数据依赖。

稀疏化也不是免费午餐：attention 主计算只读取 top-k KV，但 indexer 仍可能要扫描很长的压缩 Key 历史并做 MQA（Multi-Query Attention）scoring。上下文越长，选择器本身越可能成为 TTFT 瓶颈；PR #54951 优化的正是“选哪些 KV”的 indexer，而非后续 sparse-attention kernel。

还要区分两个并行轴：

| 分片方式 | 每个 rank 拥有什么 | 合并方式 |
| --- | --- | --- |
| 按 query row 分片 | 一部分完整行、这些行所需的完整 Key 历史 | 按行拼接最终结果 |
| 按 Key 列分片 | 所有 query、部分 Key 候选 | 每个 rank 先做 local top-k，再做 global top-k merge |

PR #54951 使用第一种方式，所以 rank 之间交换的是已经排好序的最终索引，不是局部候选，也不需要再次归并 top-k。

#### vLLM #54951：跨 TP rank 分片 prefill query rows

该优化针对 GLM-5.3-Flash / DSA indexer 的一个具体冗余：原路径在每个 tensor-parallel rank 上复制相同的 prefill query rows，每个 rank 都对全部可见 Key 做 MQA scoring 与 row-wise top-k。PR 将完整行分给不同 rank，每行仍读取完整历史，最后用 `all_gatherv` 恢复全局行序。它没有改变模型权重、KV cache、采样或 attention 定义，也没有引入新的注意力近似。

![vLLM sparse indexer prefill query-row sharding](./LLM-MLSys/vllm-sparse-indexer-prefill-row-sharding.png)

*图：依据合入代码生成的 Codex 示意图，不是 GPU 实测图。TP4、fresh 64K prefill、pool size 4 时，按累计评分工作量得到 `[32768, 13573, 10414, 8781]`；后面的行能看到更长历史，所以行数更少。*

完整控制流：

1. Planner 读取每个请求的 `seq_len`、本轮 `query_len` 和压缩比 $\rho$，用该行可见的 pooled-Key 数估算工作量：

   $$
   c_i\approx \left\lfloor\frac{\text{first\_key}+\text{row\_in\_request}}{\rho}\right\rfloor
   $$

   再对 $c_i$ 求前缀和，在总工作量的 $1/p,2/p,\ldots$ 位置切出连续区间。它平衡的是 MQA work，不是机械均分行数。
2. `PrefillRowShard.narrow()` 将 rank 的全局行区间与各 prefill chunk 求交，同时切出这些行自己的 `cu_seqlen_ks / cu_seqlen_ke` causal bounds。每个真实 prefill row 恰好归一个 rank；开头的 decode rows 和尾部 CUDA Graph padding 不动。
3. 每个 rank 对自己拥有的行执行原来的量化 MQA scoring、causal masking 和 top-k。Key workspace 仍完整保留，因为后续 chunk 会复用它。
4. `exchange_topk()` 对最终 `int32` 索引执行一次变长 `all_gatherv`，让每个 rank 恢复原全局行布局。GLM k-pool 路径还要交换 incomplete tail，宽度为 `2048 + 4 - 1 = 2051`。
5. 代码随后才进入独立的 decode branch；分片起点显式加上 `num_decode_tokens`，所以它并没有并行化同一序列的自回归 decode step。

这项优化成立的条件是“省掉的重复 scoring”大于“新增的索引通信”：

$$
\text{before}\approx p\sum_i c_i,
\qquad
\text{after}\approx \sum_i c_i+\operatorname{AllGatherV}(N\times k\times4\text{ bytes})
$$

随着 context 变长，可见 Key 历史与 $c_i$ 增长；每行交换的索引宽度 $k$ 固定，所以长上下文更容易摊薄通信。这也解释了它主要改善 prefill TTFT，而不是 decode TPOT。

通信本身并不小：GLM 的 64K 示例中，完整 gathered result 为 `[65,536, 2,051]` 个 `int32`，约 512.75 MiB / indexer layer。代码在 dummy profiling 时按“两份完整 buffer”预留最坏临时空间；这是用显存与固定宽度通信换掉重复长历史 scoring，而不是零成本并行。

安全门禁也反映了这一成本模型：只在 CUDA、TP $>1$、MQA prefill 且当前 batch 至少有 `16,384 × TP` 个 scheduled query rows 时启用；TP4 即至少 65,536 行。门禁看本轮 batch rows，不看请求累计 context length；多个短请求也可能共同达到。DCP、PCP、部分 collective / CUDA Graph 配置、小 prefill，以及 DeepSeek V4.1 的两级 `candidate_blocks` 路径保留原实现。Dummy profiling 还会预留 staging copy 与 gathered tensor 的最坏临时显存，防止真实执行 `all_gatherv` 时才 OOM。

作者在 4×H200、TP4、C1、batch budget 65,536、固定输出 256 token 的 GLM-5.3-Flash 配置上报告：

| 输入长度 | Server TTFT：基线 → 优化 | TTFT 降幅 | total tok/s 增幅 |
| --- | --- | ---: | ---: |
| 64K | 2.316s → 2.281s | 1.51% | 0.87% |
| 128K | 4.782s → 4.605s | 3.69% | 2.79% |
| 256K | 10.154s → 9.372s | 7.70% | 7.07% |
| 512K | 22.760s → 19.418s | 14.68% | 15.78% |
| 1M | 54.154s → 40.388s | 25.42% | 32.59% |

![vLLM sparse indexer reported TTFT](./LLM-MLSys/vllm-sparse-indexer-reported-ttft.png)

*图：由 PR 表格重绘。作者报告的 A/B 基于实现 revision `16934c6`，不是最终 merge head 的独立性能复测。*

结果边界：1K–32K 未达到分片门槛，点估计在噪声附近，其中 2K TTFT 慢 2.84% 且区间跨零；1M 的 server TPOT 为 6.631 → 6.633 ms/token，没有直接 decode 加速。检索探针的 expected-answer presence 为 132/132 → 132/132，但每个长度只有三个不同任务并跨进程重复，不能代替广泛质量评测；top-k 集合一致也不等于输出顺序 bitwise 一致。PR 已于 2026-10-11 合入，CI 与聚焦测试覆盖了行区间完整性、分片门禁、layout gather 和临时显存预留。

### 分布式并行注意力

#### Ring Attention —— Sequence Parallel Attention Across Devices

> GPU Mode Lecture 13 https://www.youtube.com/watch?v=ws7angQYIxI

* 显存：flash-attn的显存随seq-len线性增长
  * flash-attn将显存从O(s^2)降到了O(s)
  * ![image-20250512023151453](./LLM-MLSys/image-20250512023151453.png)

* 长上下文FLOPS
  * ![image-20250512024143990](./LLM-MLSys/image-20250512024143990.png)

* blockwise attn
  * 动画：https://www.youtube.com/watch?v=JhR_xo9S0_E
  * ![image-20250513215122201](./LLM-MLSys/image-20250513215122201.png)

* SP
  * 参考「MLSys.md ——并行训练 —— SP」

* ring-attn

  * ![image-20250513225747367](./LLM-MLSys/image-20250513225747367.png)
  * ![image-20250514001654067](./LLM-MLSys/image-20250514001654067.png)

  * ring attention的问题：idle worker
    * ![image-20250514002313692](./LLM-MLSys/image-20250514002313692.png)
    * ![image-20250514002501925](./LLM-MLSys/image-20250514002501925.png)

#### Striped Attention (Reorder QKV)

![image-20250514003125607](./LLM-MLSys/image-20250514003125607.png)

![image-20250514003221884](./LLM-MLSys/image-20250514003221884.png)

### 算子SM利用率优化

#### Flash-Decoding (For Long-Context)

> 思路：parallelize KV计算，用满GPU

* 解决的问题：
  * **FlashAttention is Sub-optimal for Long-Context Inference**
    * parallelizes across blocks of queries and batch size only, and does not manage to occupy the entire GPU during token-by-token decoding.

* https://crfm.stanford.edu/2023/10/12/flashdecoding.html 有动画

#### POD-Attention: Unlocking Full Prefill-Decode Overlap

* Intro
  * 动机：hybrid batching时，放在一起的prefill attn和decode attn没有任何重用，是跨请求各自独立的，能否有优化空间？
  * Goal: Overlap compute-heavy prefill with memory-banedwidth-heavy
    decode to fully utilize GPU resources.
    * 让prefill kernel和decode kernel共享同一个SM的资源

![image-20251005174305512](./LLM-MLSys/image-20251005174305512.png)

##### 现有kernel fusion技术的局限性

![image-20251005175614866](./LLM-MLSys/image-20251005175614866.png)

* CTA-parallel和kernel-parallel：无法保证同一SM执行
  * ![image-20251005175900584](./LLM-MLSys/image-20251005175900584.png)
* warp-parallel：负载不均衡比较严重
* intra-thread：同步开销大

##### POD-Attention

* POD-Attention: Combines prefills and decodes into a single kernel with guaranteed SM co-location.
* Key idea: SM-aware CTA scheduling
  * Guarantees each SM runs prefill and decode CTAs in parallel
  * Enables the CTA scheduler to overlap the two operations
  * Utilizes compute and memory bandwidth simultaneously.

![image-20251005180053939](./LLM-MLSys/image-20251005180053939.png)

![image-20251005181013683](./LLM-MLSys/image-20251005181013683.png)

* 结论：
  * ![image-20251005181218437](./LLM-MLSys/image-20251005181218437.png)
  * ![image-20251005181252622](./LLM-MLSys/image-20251005181252622.png)





## 训练调度

### 异构GPU集群调度器

#### Metis: Heterogeneous GPUs + DP + TP + PP

> InfiniTensor Paper讲解：https://www.bilibili.com/video/BV1oEZ1Y6EBv

* Today's Practice: Auto-parallelier to find optimal parallelissm plans on homogeneous GPUs (e.g., **Alpa**)
* ![image-20251005212433711](./LLM-MLSys/image-20251005212433711.png)

* ![image-20251005212728814](./LLM-MLSys/image-20251005212728814.png)

* 异构（A100/V100）需要考虑的事情：
  * load balancing，比如PP更多layer放到A100上
  * break 2d-abstraction，比如4 V100 = 2 A100
* 解法：planner规划器
  * ![image-20251005213015879](./LLM-MLSys/image-20251005213015879.png)
  * ![image-20251005213121093](./LLM-MLSys/image-20251005213121093.png)



## 推理调度

### Continuous Batching: Orca

> Orca: A distributed serving system for transformer-based generative model
>
> Continuous Batching解决的是「请求调度问题」，可以和varlen flash attn相结合

* 背景：AI Chatbot中的batching
  * 计算浪费、延迟、中断
  * ![image-20251005014058271](./LLM-MLSys/image-20251005014058271.png)

* Orca
  * ![image-20251005014456699](./LLM-MLSys/image-20251005014456699.png)
  * 核心思路
    * 可以进行batching的计算同时进行
      * qkv linear
      * out linear
    * 无法batching的计算分请求进行
      * attn

#### 连续批处理的 KV 预算与抢占

每轮 decode 都要重新回答一个问题：**现在放得下的请求，再各生成一个 token，还放得下吗？** 设运行集合为 $R$，请求 $i$ 已有 KV 长度 $k_i$，KV 预算为 $K$，最大并发为 $B$。用「一条序列生成一个 token 占一个 KV 槽」作教学近似，本轮启动前须满足

$$
|R|\le B,\qquad \sum_{i\in R}(k_i+1)\le K.
$$

已结束的请求在轮末退出，下一轮可以补入新请求。这沿用了 Orca 的逐迭代调度思路。下面的 Python 示例另外选用了队尾抢占和组批超时策略，按 token 槽计费；真实分页引擎按物理块分配，还要处理共享、释放，以及恢复请求时的 KV 重算或换入。[Orca](https://www.usenix.org/conference/osdi22/presentation/yu) · [PagedAttention 的显存管理与抢占](https://arxiv.org/abs/2309.06180)

```python
from collections import deque
from dataclasses import dataclass


@dataclass
class SeqReq:
    req_id: str
    arrival_ms: int
    prompt_tokens: int
    generated: int = 0
    max_new: int = 16

    @property
    def kv_tokens(self):
        return self.prompt_tokens + self.generated


class ContinuousBatchScheduler:
    def __init__(self, max_batch, max_kv, max_wait_ms=10):
        self.max_batch = max_batch
        self.max_kv = max_kv
        self.max_wait_ms = max_wait_ms
        self.waiting = deque()  # 调用方按到达顺序加入已到达的请求
        self.running = deque()

    def step(self, now_ms):
        # 每个运行请求只为下一枚 token 多留 1 个 KV 槽，逐轮重算预算。
        needed = sum(r.kv_tokens + 1 for r in self.running)
        # 上一轮生成后 KV 已增长。若本轮预计放不下，先暂停队尾请求，再生成。
        while needed > self.max_kv:
            victim = self.running.pop()  # 最近加入运行队列的请求
            needed -= victim.kv_tokens + 1
            self.waiting.appendleft(victim)

        # 仅在空闲时等候凑批。凑满或队首等够时限，就往下检查 KV 容量。
        if not self.running and len(self.waiting) < self.max_batch:
            if not self.waiting or now_ms - self.waiting[0].arrival_ms < self.max_wait_ms:
                # 本轮跳过，等待队列留到下次 step。
                return []

        while self.waiting and len(self.running) < self.max_batch:
            request = self.waiting[0]
            cost = request.kv_tokens + 1
            if needed + cost > self.max_kv:
                break
            self.running.append(self.waiting.popleft())
            needed += cost

        scheduled = []
        # 循环开始时固定出队次数，本轮只处理当时队列里的每个请求一次。
        for _ in range(len(self.running)):
            request = self.running.popleft()
            scheduled.append(request.req_id)
            request.generated += 1
            if request.generated < request.max_new:
                # 请求已从队首取出，未完成就排到队尾，让本轮其余请求先走，下一轮再参与调度。
                self.running.append(request)
        return scheduled
```

**手算两轮。** 取并发上限 2、KV 预算 8，A 和 B 同时到达，各有 3 个 prompt token，最多各生成 2 个 token。首轮需要 $(3+1)+(3+1)=8$ 个槽，两者都运行。第二轮各自已有 4 个 token，若同时继续，需要 10 个槽。调度器把后加入的 B 放回等待队首，只给 A 分配 5 个槽。A 生成第二个 token 后退出，B 保留已生成的逻辑进度，之后单独恢复。

这段代码中的超时只作用于**空闲时等候凑批**。例如 B 在第 1 ms 被抢占，下一轮运行队列已空；若没有新请求，它要等到原始到达时间满 10 ms 才能单独启动。队首放不下时，后面的小请求也会被挡住，超时无法解决这个问题。队尾抢占实现简单，最近加入者也可能带着很长的 prompt，因此重算成本仍取决于实际 KV 长度。示例假设配置、prompt 长度及生成上限有效，且每条请求可独立完成；实践中应在入口处理单条请求超出容量的情况。

### LLM Hybrid Batching

> 用TTFT换TPOT
>
> 和chunked prefill形成配合

![image-20251005173748976](./LLM-MLSys/image-20251005173748976.png)

- Prefill and decode inputs of multiple requests are batched as a single input
- Improves throughput by reducing scheduling latencies.

**Chunked prefill 如何保护正在输出的请求？** 假设一条 32K token 的新请求与几十条正在 decode 的请求共用一张卡。若整段提示一次算完，其他请求的下一枚 token 就要等这一大步结束。若每个 prefill 块最多 512 token，32,768 token 可分 64 块；调度器每轮先给活跃 decode 留位置，再按剩余 token 预算填一块或部分块。decode 等待的是一次较短的调度步，长请求的 TTFT 则可能上升。块太小还会增加调度轮数、权重读取次数，并降低矩阵乘效率。比较时同时看长请求的 TTFT 和已有请求的 p99 token 间隔，只看平均吞吐会漏掉卡顿。[SARATHI 原论文](https://arxiv.org/abs/2308.16369)






### Prefill-Decode Disaggregating (PD分离)

> DistServe、Splitwise、TetriInfer
>
> TODO [zartbot: 再来谈谈大模型的分离式推理架构](https://mp.weixin.qq.com/s/oRQMEsAj3LoD8UbVtST3Lw)

#### Intro

* ![image-20250912201454071](./LLM-MLSys/image-20250912201454071.png)(semi-PD)
  * 小计算量的decode，占满GPU资源，导致大计算量的prefill进行wait

####  Mooncake: 以KV Cache为中心，PD分离推理架构

> TODO Mooncake：将 P / D 分离进行到底 https://zhuanlan.zhihu.com/p/1711346141
>
> TODO https://www.zhihu.com/question/649192998/answer/3546745976

##### Intro: PD分离 + KV Cache Pool

PD 分离把两个阶段放到独立资源池：prefill 节点处理整段 prompt，decode 节点承接 KV 并逐 token 生成。可以分别按矩阵算力和 KV 容量、读带宽配卡。分池减少 GPU 上的直接争用，代价是传输 KV 和下游排队。若一次需要转移 $K$ 字节 KV，有效带宽为 $b$ 字节/秒，仅传输就约需 $K/b$ 秒；异步 RDMA 可与计算重叠，重叠不了的部分仍在请求关键路径上。与同卡分块相比，分池收益取决于省下的干扰和独立扩容收益能否覆盖交接成本。两者也可组合，prefill 池内仍可分块。[Mooncake 原论文](https://arxiv.org/abs/2407.00079)

![image-20251005220419286](./LLM-MLSys/image-20251005220419286.png)

![image-20251005215005826](./LLM-MLSys/image-20251005215005826.png)

* 核心思路：
  * prefill和decode用异构集群
  * KVCache Pool，集群间构成一个大的KV Cache Pool
* 挑战：KV Cache占内存大，且需要尽快传输
  * 于是考虑用廉价CPU DRAM存储

##### KV Cache多级缓存池、Transfer Engine

![image-20251005215358591](./LLM-MLSys/image-20251005215358591.png)

* transfer engine
  * 核心是RDMA zero copy

![image-20251005220132617](./LLM-MLSys/image-20251005220132617.png)

##### 开源框架融合：vLLM(LMCache)/SGLang(deepseek-v3、NVL72超节点)/Dynamo

> vllm PR #12957

![image-20251005221150234](./LLM-MLSys/image-20251005221150234.png)

* SGLang + Mooncacke: deepseek-v3/r1吞吐5倍提升、超节点NVL72支持

![image-20251005221459614](./LLM-MLSys/image-20251005221459614.png)

![image-20251005221553375](./LLM-MLSys/image-20251005221553375.png)

* Dynamo + Mooncake

![image-20251005221701671](./LLM-MLSys/image-20251005221701671.png)

##### 和强化学习结合

* RL Infra的挑战：
  * ckpt，快速从训练节点update到推理节点
  * long cot的RL，prompt长度不均衡，长尾请求
    * 解决方案：partial rollout，截断特别长的长尾，放进下一轮
    * 核心要点：暂存kv cache，放到下一轮

![image-20251005221956055](./LLM-MLSys/image-20251005221956055.png)

#### semi-PD: 分阶段解耦计算 + 统一存储

> https://github.com/infinigence/Semi-PD

* Intro
  * 现有 LLM 服务系统分为**统一系统**（prefill 与 decode 阶段同 GPU，存在延迟干扰）和**解耦系统**（两阶段分属不同 GPU，存在存储失衡、KV 缓存传输开销、资源调整成本高、权重冗余四大问题）
  * 为此提出**semi-PD**系统，通过**分阶段解耦计算**（基于 MPS 实现 SM 级资源分配，消除两阶段延迟干扰）与**统一存储**（用统一内存管理器协调权重与 KV 缓存访问，解决存储痛点），搭配**低开销资源切换机制**和**SLO-aware 动态分区算法**，最终在 DeepSeek 系列模型上降低单请求平均端到端延迟**1.27-2.58×**，在 Llama 系列模型上满足 SLO 约束的请求量提升**1.55-1.72×**。
  * <img src="./LLM-MLSys/image-20250912202038298.png" alt="image-20250912202038298" style="zoom:50%;" />

![image-20250912201840304](./LLM-MLSys/image-20250912201840304.png)

* | 系统类型 | 代表方案                         | 核心特点                           | 关键问题                                                     |
  | -------- | -------------------------------- | ---------------------------------- | ------------------------------------------------------------ |
  | 统一系统 | vLLM、SGLang、FasterTransformer  | prefill 与 decode 同 GPU，共享资源 | 1. **延迟干扰**：优先 prefill 会恶化 TPOT，优先 decode 会恶化 TTFT； 2. 无法同时满足 TTFT 与 TPOT 的 SLO |
  | 解耦系统 | DistServe、Splitwise、TetriInfer | prefill 与 decode 分属不同 GPU     | 1. **存储失衡**：decode 需存完整 KV 缓存，prefill 仅存部分，最高浪费 89.33% GPU 内存； 2. **KV 缓存传输开销**：跨 GPU 传输耗时，低端 GPU 无 NVLink 时开销显著； 3. **资源调整成本高**：GPU 级粗粒度调整，DistServe 重载权重需分钟级； 4. **权重冗余**：两阶段各存完整权重，Llama3.1-405B 需额外翻倍 GPU |

* **计算资源控制器**：

  - 解耦计算实现：基于**NVIDIA MPS**（多进程服务），支持 SM 级资源分配，通过 (x,y) 配置 prefill/decode 的 SM 占比（如 x=60、y=40 表示 prefill 用 60% SM）；
  - 低开销资源切换：保证当配比变化时，服务不抖动
    1. **常驻进程**：持有关键weight与 KV 缓存，通过 IPC 共享内存指针，避免进程重启时的权重重载与 KV 复制；
    2. **延迟切换**：新 (x,y) 配置准备完成后再生效，隐藏 IPC 与初始化延迟；
    3. **异步切换**：仅终止完成当前迭代的 worker，确保系统始终有 worker 运行，避免空闲。
  - ![image-20250912202246690](./LLM-MLSys/image-20250912202246690.png)

* **统一内存管理器**：

  - 权重管理：利用权重 “只读” 特性，支持 prefill/decode worker 共享访问，消除权重冗余；
  - KV 缓存管理：
    1. 基于 vLLM 的**分页存储**，通过块表索引访问 KV 缓存；
    2. 用**原子操作**（包裹 query-get-update 三步）解决 prefill/decode 异步分配导致的 WAR（写后读）冲突，确保内存利用率准确。

* SLO-aware 动态调整方法

  * TTFT：结合 M/M/1 排队模型，考虑等待延迟 + 处理延迟



### Attention-FFN Disaggregation (AFD)

> kimi、火山MegaScale-Infer、阶跃，都是类似思路

#### Intro

![image-20251005222618516](./LLM-MLSys/image-20251005222618516.png)

从计算依赖看，Attention 混合多个 token 的状态，标准 dense FFN 则对各位置分别应用共享参数的变换。[梁军访谈](https://zhuanlan.zhihu.com/p/1939231664170579270)（2025-08，知乎转载）将其抽象为“上下文相关（context-aware）／上下文无关（context-free）”分离，并提出让会话侧处理与权重侧处理独立扩展的异构硬件设想。

这里的 context-free 指 **FFN 算子本身不直接跨 token 混合**，不代表输入 hidden state 不含上下文，也不代表 Attention 没有模型权重。FFN 仍处理每个请求的激活，不能把它理解为脱离输入、只存权重的设备。AFD 是层内拆分；PD 是 prefill/decode 阶段拆分，二者不是同一个轴。

受访者的产品设想是让手机、眼镜、耳机等设备的上下文／输入输出处理部分接入共享的“权重处理器”，按会话状态与模型容量分别扩展；进一步把 KV cache、权重及其计算通信组织看成 memory-centric 系统。访谈未给出可复现实现、功耗、时延或成本数据，“绕过 CUDA”“二维扩展”应作为待验证的架构与产品主张，不能写成已实现的性能结论。

#### 要点是通信优化

![image-20251005230600558](./LLM-MLSys/image-20251005230600558.png)

拆分后要逐层传输激活，收益取决于硬件利用率改善能否覆盖互联时延、带宽消耗、排队和调度开销。验证 AFD 时应固定模型、精度、输入／输出长度和 SLO，比较端到端 TTFT、TPOT／尾延迟、吞吐、能耗及单位请求成本；MoE 还需考虑路由、expert 分布和负载不均。低 batch 解码与高 batch 服务的权重访存／计算比例不同，不能仅按“Attention 访存、FFN 计算”静态分配资源。

#### Mooncake

* 和火山引擎有合作

![image-20251005222604681](./LLM-MLSys/image-20251005222604681.png)

![image-20251005230631404](./LLM-MLSys/image-20251005230631404.png)





## 推理优化&算子优化

### Intro

> https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/
>
> InfiniTensor 入门材料 https://www.bilibili.com/video/BV1zifEYMELb
>
> [InfiniTensor 章明星 - 从同构走向分离的大模型推理系统](https://www.bilibili.com/video/BV11aYfz3EPC)

### Literature Review

* Many approximate attention methods have aimed to reduce the compute and memory requirements of attention. 【FlashAttention】
  * These methods range from sparse-approximation [51, 74] to low-rank approximation [12, 50, 84],
    and their combinations [3, 9, 92].
  * 核心问题：they focus on FLOP reduction (which may not
    correlate with wall-clock speed) and tend to ignore overheads from memory access (IO).

* Eﬃcient ML Models with Structured Matrices. 【FlashAttention】
  * Matrix multiply is the core computational bottleneck of most machine learning models. To reduce the computational complexity, there have been numerous approaches to learn over a more eﬃcient set of matrices. These matrices are called structured matrices, which have subquadratic (𝑜(𝑛2) for dimension 𝑛 × 𝑛) number of parameters and runtime. Most common examples of structured matrices are sparse and low-rank matrices, along with fast transforms commonly encountered in signal processing (Fourier, Chebyshev, sine/cosine, orthogonal polynomials). There have been several more general classes of structured matrices proposed in machine learning: Toeplitz-like [78], low-displacement rank [49], quasi-separable [25]). The butterﬂy pattern we use for our block-sparse attention is motivated
    by the fact that butterﬂy matrices [15, 64] and their products have been shown to be able to express any structured matrices with almost optimal runtime and number of parameters [16, 20]. However, even though structured matrices are eﬃcient in theory, they have not seen wide adoption since it is hard to translate their eﬃciency to wall-clock speedup since dense unconstrained matrix multiply has very optimize implementation, a phenomenon known as the hardware lottery [41]. Extensions of butterﬂy matrices [17, 18] aimed to make butterﬂy matrices more hardware-friendly.
* Sparse Training【FlashAttention】
  * Our block-sparse FlashAttention can be seen as a step towards making sparse model
    training more eﬃcient. Sparse models have seen success in compressing models for inference (pruning) by sparsifying the weight matrices [23, 38, 39, 55, 76]. For model training, the lottery tickets hypothesis [28, 29, 30] suggests that there are a set of small sub-networks derived from a larger dense network that performs as well as the original dense network.
* Eﬃcient Transformer.【FlashAttention】
  * Transformer-based models have become the most widely-used architecture in
    natural language processing [22] and computer vision [24, 91]. However, one of their computational bottlenecks is that their time and memory scales quadratic in the sequence length. There are numerous approaches to overcome this bottleneck, including approximation with hashing (i.e., sparse) such as Reformer [51] and Smyrf [19] and with low-rank approximation such as Performer [12, 54]. One can even combine sparse and low-rank approximation for better accuracy (e.g., Longformer [3], BigBird [92], Scatterbrain [9], Long-short transformer [94], Combiner [73]). Other approaches include compressing along the sequence dimension to attend to multiple tokens at once [52, 57, 79, 89]. One can also attend over the states from previous sequences
    to help lengthen the context (e.g., Transformer-XL [14] and Compressive Transformer [69]). We recommend the survey [81] for more details.
    There are several lines of work on developing other modules instead of attention to model longer context. HiPPO [35] and its extensions, most notably S4 [31, 36, 37] projects the history on a polynomial basis, allowing accurate reconstruction of the history through state-space models. They combine the strengths of CNNs (eﬃcient training), RNNs (eﬃcient inference), and continuous models (robust to change in sampling rates). LambdaNetworks [2], AFT [93] and FLASH [42] are other attempts at replacing attention in the context of image classiﬁcation and language modeling.

### 算法工程co-design

* 参考「AI-Algorithm」：「KV压缩」「Q压缩」等、「MoE」

### Best Practices

#### 使用 GemLite、TorchAO 和 SGLang 加速 LLM 推理

> https://pytorch.org/blog/accelerating-llm-inference/
>
> 选型：int4 weight only quantization (both tinygemm and GemLite version), float8 dynamic quantization

* 现有的低精度推理方案在小 batch size 场景下表现良好，但存在以下问题：

  - 当 batch size 增大时，性能下降

  - 对量化类型的限制，例如，一些计算核（kernels）仅支持对称量化，这可能会影响模型在较低比特下的准确性

  - 量化、序列化和张量并行（TP）的相互影响，使得加载量化模型变得困难，并且可能需要对用户模型进行修改

* 集成：

  * GemLite ：一个基于 Triton 的计算核（kernel）库，解决了大 batch size 场景下的性能瓶颈，并支持更灵活的量化方式。
  * TorchAO ：一个原生 PyTorch 库，为量化、稀疏性和张量并行（与 DTensor 结合使用）提供了简化的用户体验。
  * SGLang ：一个快速、高效且可扩展的 LLM 和视觉语言模型（VLM）推理框架，支持广泛的模型类型。

* a summary of the results in **8xH100 machine on Llama 3.1-8B for decode**. 

  * **int4 Weight-Only Quantization**: This method significantly reduces memory footprint and **accelerates decode for memory-bound workloads**, with minimal impact on performance in compute-intensive scenarios like prefill or larger batch sizes. We present results for bf16, GemLite, and tinygemm kernels below, across various batch sizes and tensor parallel configurations
  * **float8 Dynamic Quantization**: While offering less memory savings, this method often provides higher accuracy and balanced speedups for both memory-bound and compute-bound tasks. With Hopper-grade hardware and native fp8 support, the efficient cutlass/cuBLAS kernels used by AO contribute to a significant speedup

![image-20250409022139221](./LLM-MLSys/image-20250409022139221.png)

> 更详细的实验结论：https://developers.redhat.com/articles/2024/10/17/we-ran-over-half-million-evaluations-quantized-llms#real_world_benchmark_performance

### KV Cache

> 本质和 casual mask 有密切关系，full mask下无法使用 KV cache
>
> 大模型推理性能优化之KV Cache解读 https://zhuanlan.zhihu.com/p/630832593
>
> llama3源码

#### Intro

* Intro
  * 缓存当前轮可重复利用的计算结果，下一轮计算时直接读取缓存结果
  * 每轮推理对应的 cache 数据量为 2∗b∗s∗h∗n_layers ，这里 s 值等于当前轮次值。以GPT3-175B为例，假设以 float16 来保存 KV cache，senquence长度为100，batchsize=1，则 KV cache占用显存为 2×100×12288×96×2 Byte= 472MB。
  * LLM模型预测的时候使用的是KV cache的技术，也就是缓存已经推理出的前t-1个token的KV matrix，那么在第t个token开始就无需再计算这部分KV，直接调用缓存的KV就可以。具体而言，整个MHA在casual mask下，可以表示为： $$Logit_{t_h} = \sum_{i \leq t}softmax(\frac{Q_{t_h}K^T_{i_h}}{\sqrt d})V_{i_h}$$,因此预测第t个token的时候，query的multi head（h表示）需要重新计算，以及第t个key和query的multi head（h表示）表示需要重新计算，其余的就可以直接用预测t-1个token缓存的KV进行计算。整体上会大大节省预测时间。附：但是这部分的KV需要占用GPU缓存，而大模型中缓存占用过多，会导致预测的时候Batch size过小，那么整体的预测吞吐率会降低，所以后续很多工作都在对于KV cache做优化。
  * ![image-20250630201017484](./LLM-MLSys/image-20250630201017484.png)
  

#### Prefill、Decode 与 token 维并行

![image-20251005175111505](./LLM-MLSys/image-20251005175111505.png)

Prefill 和 decode 的差别首先是“输入 token 是否已经知道”，其次才是 GEMM / GEMV 与 compute-bound / memory-bound：

| 维度 | Prefill | Decode |
| --- | --- | --- |
| 输入 | prompt 的全部 token 已知 | 下一个 token 尚未生成 |
| 单序列 query 数 | 一次处理很多行；超长 prompt 可切成 chunk | 每一步通常只有一个新 query |
| KV cache | 为 prompt 各层批量建立 KV | 读取历史 KV，并追加当前 token 的 KV |
| 主要并行性 | 同一 layer 内多 query rows 并行 | 不同请求 / batch 可并行；同一序列的生成步串行 |
| 常见瓶颈 | 大矩阵计算，通常更偏 compute-bound | 反复读取权重与长 KV，通常更偏 memory-bound |

从请求生命周期看，prefill 处理 prompt、建立各层 KV cache，并产生预测第一个输出 token 所需的 logits；从第二个输出 token 开始进入逐步 decode。若没有 prefix-cache 命中，prompt 的历史 KV 尚不存在，prefill 仍要完成整段 prompt 的 QKV 与 attention 计算，其 FLOPs 不会因为“开启 KV cache”而消失。单请求下，多 token 的线性层更接近大 GEMM；decode 每步只有一个新 token，更接近 GEMV。连续批处理可以把多个请求的 decode token 合批成小 GEMM，所以这只是理解性能差异的主导形态，不是固定 kernel 形状。

对于 prompt `我 / 喜欢 / 苹果`，causal mask 形成三条 query row：

```text
                Key
Query           我    喜欢   苹果
我              ✓      ×      ×
喜欢            ✓      ✓      ×
苹果            ✓      ✓      ✓
```

三行的可见范围不同，但 token 已全部给定。第 $l$ 层的“苹果”读取的是第 $l-1$ 层的“我 / 喜欢 / 苹果”，不等待同层“喜欢”的输出，因此三行可以在该层并行；到下一层前仍有 layer barrier：

```text
embedding:  h₁⁰   h₂⁰   h₃⁰     全部已知
               ↓     ↓     ↓
layer 1:    h₁¹   h₂¹   h₃¹     行内并行
               ↓     ↓     ↓
layer 2:    h₁²   h₂²   h₃²     行内并行
```

Chunked prefill 也不改变这个结论。已完成 chunk 的 KV 在 cache 中；当前 chunk 的所有 token 也已知，所以每层可以并行计算当前 chunk 的多条 query row，只是每行同时读取“历史 chunk KV + 当前 chunk 中不晚于自己的 KV”。完成当前 chunk 的全部 layer 后，再推进下一 chunk。

Decode 的时间轴不同：

```text
forward(x≤n) → sample xₙ₊₁ → forward(x≤n+1) → sample xₙ₊₂
```

$x_{n+1}$ 未生成时，下一次 forward 的输入不存在，因此同一序列的相邻 decode step 不能按上述 row parallelism 并行。KV cache 让历史 Key / Value 无需重算，但不会消除 token 生成依赖。

判断“token 能否并行”时，应先问它位于哪个轴：

- Transformer layers：前一层输出是后一层输入，串行。
- Prefill positions：输入已知，同一层内并行；causal mask 只是读权限。
- Decode time steps：下一 token 未知，同一序列内串行。
- 不同请求、attention heads、tensor-parallel ranks：满足通信与布局条件时可以并行。

![image-20251005214442152](./LLM-MLSys/image-20251005214442152.png)

![image-20251005012559887](./LLM-MLSys/image-20251005012559887.png)

#### Prefix Caching

> https://docs.vllm.ai/en/latest/automatic_prefix_caching/apc.html

##### Intro

![image-20251005214742619](./LLM-MLSys/image-20251005214742619.png)

![image-20251005214806732](./LLM-MLSys/image-20251005214806732.png)

##### PagedAttention 的块表与 RadixAttention 的前缀树

PagedAttention 用块表把请求的逻辑 KV 块映射到任意空闲物理块。例如逻辑块 0、1、2 可以落在物理块 7、2、9，序列续写时再申请一块即可。固定大小的块避免了为整条序列寻找连续空间产生的外部碎片，最后一块仍可能没填满。块表也允许多个序列指向同一物理块，写入共享块时可按需复制。[PagedAttention 原论文](https://arxiv.org/abs/2309.06180)

RadixAttention 解决下一层问题：新请求进来，哪些 KV 已经算过？SGLang 用压缩前缀树的边记录连续 token，节点关联其 KV 存储位置。假设两次请求都是「系统提示 → 同一工具结果」，之后才分成「写摘要」和「找矛盾」，第二次沿树匹配到分叉处即可复用公共前缀，只需 prefill 自己的后缀。运行中的请求引用相应路径；请求结束后撤销引用，节点仍可保留。显存吃紧时，从无活动引用的叶子中按最近最少使用（LRU）淘汰，保护正在使用的路径。相同机制适用于多轮对话、few-shot 模板、ReAct 工具循环和树搜索分叉。节省的是命中前缀的重复计算；首 token 延迟（TTFT）还包括排队及剩余后缀的计算，降幅取决于实际请求。[SGLang 原论文 §3，RadixAttention](https://arxiv.org/html/2312.07104v2)

![RadixAttention 前缀树：复用公共 KV，计算新后缀，从空闲叶子中回收旧 KV](./LLM-MLSys/radix-attention-prefix-reuse.png)

##### 上下文编辑与缓存观测

Prefix cache 匹配的是**模型实际收到的完整前缀**。设旧上下文为 `P · R · S`，其中 `R` 是曾参与上下文的 reasoning；删除后变成 `P · S`，即使 `S` 的文本未改，也不能沿用原来依赖 `P · R` 的缓存状态。影响可能超过被删 token 的长度；此前未变的 `P` 仍可能复用，并非整个缓存被清空。具体命中还受可用缓存边界、驻留时间和路由影响。

**推理保留与缓存命中是两个维度**：保留 reasoning 不保证缓存仍在；缓存未命中也不说明推理丢失，只要上下文仍在就可重新计算。早期 Responses API cookbook 展示了跨轮移除 reasoning 造成部分缓存失配的例子，但其模型策略不能推广为所有模型的当前行为。

观测时至少分开统计“新用户轮首请求”和“轮内工具续跑”，并标记压缩或上下文改写。总 token 命中率按输入量加权，可能被长会话或大量轮内续跑抬高，掩盖边界处的低命中：

$$
H = \frac{\sum_i C_i}{\sum_i I_i}
  = \sum_g w_g H_g,\qquad
w_g = \frac{\sum_{i\in g} I_i}{\sum_i I_i}
$$

其中 $I_i$ 为请求输入 token 数，$C_i$ 为命中的输入 token 数，$g$ 为请求分组，$H_g$ 为组内 token 命中率。它不等于逐请求命中率的简单平均。归因时还需控制请求间隔、模型与路由、prompt 变化；“新轮低、轮内高”只能提示检查边界，不能单独证明清理了 reasoning。

来源：[OpenAI Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)、[Reasoning items：Caching](https://developers.openai.com/cookbook/examples/responses_api/reasoning_items#caching)。推理保留的接口边界见 [Context Management](./AI-Agent-Engineering.md#context-management-与-token-效率)。

##### DeepInfer：Block KV 与 SWA state 分层

DeepSeek V4.1 Flash 同时存在可分页的 block KV 与固定窗口的 SWA state，DeepInfer 没把它们强行塞进同一种缓存：

| 状态 | 主要落点 | 复用方式 |
| --- | --- | --- |
| 运行中的 block KV / state | GPU HBM | 当前请求直接读取 |
| SWA KV state | 产生它的机器内存 | 跨机器命中时经 400G VLAN 拉取 |
| 分页 block KV | 独立 3FS SSD 集群 | prefix hash-chain 匹配后异步 fetch；再以 GDR 搬入 HBM |

持久化 block KV 与计算节点解耦，使任意 prefill engine 都能命中前缀，路由不必为了 cache affinity 牺牲负载均衡。官方生产系统用约 100 PiB SSD 保存缓存，峰值聚合读带宽约 10 TiB/s、写带宽约 850 GiB/s；Agent 流量 TTL 为 3 天、聊天流量为 7 天。SWA state 则只服务活跃会话，官方披露其本机内存 TTL 约 180 秒、命中率超过 98%。这说明 prefix cache 已从“单机显存优化”变成容量、网络、GC、数据生命周期和可靠性共同约束的存储系统。

SWA state 更小但依赖最近窗口。DeepInfer 每 128 token 建立一次状态边界；缺失 state 时不从头精确重算，而采用 **SWA bounded replay**：只重放最近 128 个 token，并把 attention window 截断在重放片段内。这样重算成本不再随上下文长度增长，但官方明确称得到的是近似 SWA KV；它是模型结构允许下的准确率—计算量取舍，不是通用、无损的 prefix caching。V4.1 的最大命中位置还要为 128-token 窗口和最多 6-token 的投机回退预留空间，因此长度为 $L$ 的输入最多命中到 $L-134$。

缓存路径也按可重叠程度拆开：metadata matching 必须在路由前完成，无法隐藏；3FS 到 host shared memory 的 fetch 在独立进程异步执行；host 到 HBM 的逐层 swap-in 再与 forward 重叠。来源：[DeepSeek 部署实践：KVCache Storage](https://zhuanlan.zhihu.com/p/2095560295930508953)、[DeepInfer Q&A：KV cache storage](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/doc/inference_deployment_qa.md#kv-cache-storage)。

#### Agentic State Reuse：面向 Agent 上下文编辑的状态复用

> 来源：[机器之心：单卡5090跑满血DeepSeek V4Flash，已开源，Token自由了！](https://mp.weixin.qq.com/s/Hz-mm3Izi8M2uMZHL3wx5w)、[FreeToken: Efficient Edge-Native MoE Serving with Bandwidth-Adaptive Execution（arXiv 2608.16157）](https://arxiv.org/abs/2608.16157)、[FlashML-org/FreeToken](https://github.com/FlashML-org/FreeToken)（commit `0ab982f`，Apache-2.0）。整理时间：2026-08-22。

**一句话**：传统 Prefix Cache 假设“请求前缀不变”，但 Agent 每轮都会在语义边界处编辑上下文（删 thinking、替换 tool output、截断旧 observation），前缀一改缓存就失效。Agentic State Reuse 的核心是把“缓存节点”从任意 token 位置升级为语义锚点（special-token 边界），让全注意力层的 KV 与循环/线性层的 recurrent state 一起在该锚点 checkpoint；上下文编辑后只回退到最近仍存活的锚点，增量 prefill 真正的新后缀。

**为什么需要**：

- prefill 是 Agent 每轮 TTFT 的瓶颈。消费级 GPU 的 dense BF16 吞吐只有 H100 的约 1/5、B200 的约 1/10，重复 re-prefill 数千 token 会让 GPU 忙几十秒。
- MoE 的 prefill 会摧毁稀疏性：一个长 prompt 的所有 token 路由到专家集合，几乎覆盖每层全部专家，所以每轮 prefill 都要搬接近完整专家池（如 DeepSeek-V4-Flash 部署 FP4 约 140GB 专家权重）。
- 混合注意力模型（Qwen3.6 的 gated DeltaNet、Kimi-K3 的 KDA、DeepSeek-V4-Flash 等）把前缀压成单个 evolving state，不能像 KV 一样按 token 部分复用，只能靠 checkpoint；一个 checkpoint 的内存相当于几百 token 的 KV，只能存少量，位置必须足够“抗编辑”。

**机制（FreeToken 的做法）**：

1. full-attention 的 KV 用 radix prefix tree 管理（沿用 SGLang RadixAttention 思路）。
2. 在语义锚点（thinking 段、tool call、tool output、conversation turn 等 special-token 边界）挂 recurrent-state checkpoint。这些位置正是 agent harness 编辑/截断上下文的边界：OpenClaw 只保留最新一轮 thinking、OpenCode 把旧 tool output 替换成 placeholder、SWE-agent 只留最近 n 个 observation。
3. 新请求 match prefix 后，从“最深仍存活的 snapshot 边界”恢复：KV 从锚点复用，recurrent state 从该 checkpoint 恢复，只 re-prefill 新增后缀。
4. checkpoint 池独立于 KV 池做 LRU；循环层 checkpoint 按 chunk/page 对齐挂到 radix 节点，内部节点也可持有，失效时 tombstone 保留 KV、释放 state slot。
5. 代码入口：[radix_cache.py](https://github.com/FlashML-org/FreeToken/blob/0ab982f10905fa775962a4eddcb44caa50065251/python/freetoken/kvcache/radix_cache.py)（RadixTreeNode 的 `mamba_value` snapshot slot）、[hybrid_radix_cache.py](https://github.com/FlashML-org/FreeToken/blob/0ab982f10905fa775962a4eddcb44caa50065251/python/freetoken/kvcache/hybrid_radix_cache.py)（full-attn KV + GDN linear state 双币种 radix，match 时截断到最深 live snapshot）、[linear_state_pool.py](https://github.com/FlashML-org/FreeToken/blob/0ab982f10905fa775962a4eddcb44caa50065251/python/freetoken/kvcache/linear_state_pool.py)（conv + SSM recurrent state 的 per-request slot，COW-on-restore）。

**对 Agent runtime 的启发**：

- Agent harness 的 context 编辑是 serving 可复用的语义信号，不是随意文本操作。要吃到状态复用，删除/替换/截断应落在 special-token 标记的整块边界，保留从 anchor 到编辑点的稳定前缀。
- 这正好回应 [AI-Agent-Engineering.md - Context Management](./AI-Agent-Engineering.md#context-management-与-token-效率) 里“Session Context 构造未考虑 Cache 复用”的判断：context 构造顺序、resume 逻辑、thinking 清理都会直接影响 cache 命中；Agent 与 inference 不是无状态 API 的两端。
- 可以显式化 `cache_anchor` / `semantic_block_boundary`：harness 记录哪些 block 被替换、哪个前缀稳定、允许 serving 从哪个 token 位置 checkpoint；serving 据此做 checkpoint 放置与失效传播。

**FreeToken 结果（供参考，非结论）**：RTX 5090 上 Qwen3.6-35B 77-83 tok/s、DSV4-Flash 22-25 tok/s，较最强端侧基线高 1.5-2.3x；agentic 负载下 decode 率保持在单轮值的 12% 以内，而 KTransformers 在 W2 已掉 31%。机器之心转述称多次工具调用/CoT 迭代的后续 TTFT 降 65-80%；论文报告 worst-case TTFT 低于 44s，各 baseline 至少在一个 workload 超 150s。

**边界**：论文 2026-08-17 发布、未 peer review；结果基于特定硬件/模型/harness。状态复用的收益依赖 agent harness 的编辑模式——如果每次整体重写上下文、不保留稳定前缀，锚点会全部失效。checkpoint 保存的是循环层完整状态，只能放少量，语义锚点的选择本质是容量 vs 命中率的权衡。

### 访存优化

#### FlashAttention: IO-Awareness
> https://github.com/HazyResearch/flash-attention
>
> **flashattn + flash-decoding https://zhuanlan.zhihu.com/p/685020608**
>
> FlashAttn V1/V2/V3论文精读 https://www.bilibili.com/video/BV1ExFreTEYa
>
> 动画：https://www.bilibili.com/video/BV1HJWZeSEF4
>
> 核心洞察：attention矩阵N^2太大了，无法利用192KB的SRAM缓存
>
> 直观理解：分块计算注意力，前面块的注意力是一个局部注意力，当进一步计算后面注意力时，需要对前面的局部注意力加权，和后面的注意力权重相加

##### Attn计算

* 1 SM: “1 head + no batch dimension"
  * 因此attn的head dim较小，否则无法map到一个SM完成
* tiling优化思路
  * 对contraction axis做tiling

```
for t_tile:
    load(Q[t_tile]) to shared, init O[t, d] = o
    for s_tile:
        load(K[s_tile], V[stile]) to shared;
        compute I[t, s] = Q[t_tile] @ Kᵀ[s_tile] (compute p[t, s])
        O[t, d] += p[t_tile, s_tile] @ V[s_tile]
    write O[t, d] 
```

##### FlashAttn

* Intro
  * uses tiling to reduce the number of memory reads/writes
    between GPU high bandwidth memory (HBM) and GPU on-chip SRAM
  * also extend FlashAttention to block-sparse attention
  * 15% end-to-end wall-clock speedup on BERT-large (seq. length 512) compared to the MLPerf 1.1 training speed record, 3× speedup on
    GPT-2 (seq. length 1K), and 2.4× speedup on long-range arena (seq. length 1K-4K).

![image-20250131230121452](./LLM-MLSys/image-20250131230121452.png)

![image-20250201014853281](./LLM-MLSys/image-20250201014853281.png)

* 思路

  * Our main goal is to avoid reading and writing the attention matrix to and from HBM.
    This requires
    *  (i) computing the softmax reduction without access to the whole input
    *  (ii) not storing the large intermediate attention matrix for the backward pass.

  * (i) We restructure the attention computation to split the input into blocks and make several
    passes over input blocks, thus incrementally performing the softmax reduction (also known as **tiling**).
  * (ii) We store the softmax normalization factor from the forward pass to quickly recompute attention on-chip in the backward pass, which is faster than the standard approach of reading the intermediate attention matrix from HBM.

* 结论：
  * in sub-quadratic HBM accesses
  * seq-len 512，比任何算法快
  * seq-len 1000以上，approximate算法更快
* 3.1 An Eﬃcient Attention Algorithm With Tiling and Recomputation
  * The main challenge in making attention memory-eﬃcient is **the softmax that couples the columns of K (and columns of V).**
  * online softmax
    * Reformer: The eﬃcient transformer
    * **Online normalizer calculation for softmax.**
    * Self-attention does not need 𝑂 (𝑛2) memory
  * recomputation
    * This can be seen as a form of **selective gradient checkpointing** [10, 34]. While gradient checkpointing has been suggested to reduce the maximum amount of memory required [66],

![image-20250201015720233](./LLM-MLSys/image-20250201015720233.png)

![image-20250503014225408](./LLM-MLSys/image-20250503014225408.png)

* **IO复杂度对比：**
  * ![image-20250201022049588](./LLM-MLSys/image-20250201022049588.png)
  * For typical values of 𝑑 (64-128) and 𝑀 (around 100KB), 𝑑2 is many times smaller than 𝑀,
  * $$N^2d^2M^{-1}=(Nd)*N/(M/d)$$
* ![image-20250201024230130](./LLM-MLSys/image-20250201024230130.png)

* Evaluation
  * Path-X and Path-256: 像素预测，两个黑点是否相连
    * 256*256
    * Block-sparse FlashAttention: 64k seq len
  * 性能相比其它transformer![image-20250201025905877](./LLM-MLSys/image-20250201025905877.png)

##### Online Softmax

> 《From Online Softmax to FlashAttention》、《Online normalizer calculation for softmax》

**为什么换了最大值，旧块还能用？** 对一条 query，设 $s_j=q^\top k_j/\sqrt d$。已经扫过的 key 只保留三个量：最大分数 $m$、以 $m$ 为基准的指数和 $\ell$，以及相同权重乘 value 后的向量和 $\mathbf a$。$\mathbf a$ 此时还没有除以分母。初始状态是 $(-\infty,0,\mathbf 0)$。

$$
\ell=\sum_{j\ \mathrm{seen}}e^{s_j-m},\qquad
\mathbf a=\sum_{j\ \mathrm{seen}}e^{s_j-m}\mathbf v_j.
$$

读入下一块 $J$ 后，新最大值可能抬高。因为每个旧权重都满足 $e^{s_j-m'}=e^{s_j-m}e^{m-m'}$，旧分子和旧分母可以一起乘同一个系数，再累加新块：

$$
\begin{aligned}
m'&=\max(m,\max_{j\in J}s_j), &\alpha&=e^{m-m'},\\
\ell'&=\alpha\ell+\sum_{j\in J}e^{s_j-m'},&
\mathbf a'&=\alpha\mathbf a+\sum_{j\in J}e^{s_j-m'}\mathbf v_j.
\end{aligned}
$$

**手算一次基准变化。** 第一块只有一个分数 0、value 为 2，得到 $(m,\ell,a)=(0,1,2)$。第二块分数为 $\ln 2$、value 为 8，新基准让旧贡献减半，新状态为 $(\ln 2,1.5,9)$。最后输出 $9/1.5=6$，与一次性按权重 $1:2$ 求加权平均相同。这样每块用完即可丢弃分数，只需保留累积量。FlashAttention 将同一原理用于多行 query，在片上按块计算，省去把完整分数矩阵和概率矩阵写回 HBM 的开销。[FlashAttention，Algorithm 1](https://arxiv.org/pdf/2205.14135)

下面用标准库实现单条 query 的前向计算。输入约定为维度相容的非空 K/V，且仅传入该 query 可见的位置，分数均有限。最后一块可以短于 `tile`。

```python
import math


def online_softmax_attention(q, keys, values, tile=4):
    if tile < 1 or not q or not keys or len(keys) != len(values):
        raise ValueError("expected a positive tile size, a query and matching K/V rows")
    scale = 1 / math.sqrt(len(q))
    maximum, denominator = -math.inf, 0.0
    numerator = [0.0] * len(values[0])

    for start in range(0, len(keys), tile):
        key_block = keys[start:start + tile]
        value_block = values[start:start + tile]
        scores = [sum(x * y for x, y in zip(q, key)) * scale for key in key_block]
        new_max = max(maximum, max(scores))
        rescale = math.exp(maximum - new_max)
        weights = [math.exp(score - new_max) for score in scores]
        denominator = rescale * denominator + sum(weights)
        for d, previous in enumerate(numerator):
            contribution = sum(w * v[d] for w, v in zip(weights, value_block))
            numerator[d] = rescale * previous + contribution
        maximum = new_max

    return [x / denominator for x in numerator]
```

* (Safe) Softmax

  * 问题：SRAM存不下N^2的logit，因此**need to access Q and K three times**
  * **3 read + 1 store per element**
  * ![image-20250503020010235](./LLM-MLSys/image-20250503020010235.png)

* Online Softmax
  * $$ \sum_{j} \left( \exp(l_j - m_{\text{new}}) \right) = \exp(m - m_{\text{new}}) \sum_{j} \left( \exp(l_j - m) \right) $$ 
    * can also do this for partial sum $\to$ do summing and max in one go 
  
  * **2 read + 1 store per element**
  * 理解：di'是注意力权重的累积和
  * ![image-20250201033508793](./LLM-MLSys/image-20250201033508793.png)
  
  * ![image-20250201160812250](./LLM-MLSys/image-20250201160812250.png)
  

#### FlashAttention-2: Better Parallelism and Work Partitioning

> 核心：先遍历Q再遍历KV
>
> - FAv1还是没有办法接近GEMM,仅能达到硬件FLOPS的理论上限的30%,仍有优化空间。
> - 主要原因是FA在GPU上线程块和warp之间的工作分配不佳,导致不能发挥硬件效率。
> - 通过三个做法来解决上述的问题
>   - **改写算法，减少非矩阵乘法的FLOPS**
>     - 非矩阵乘在总计算量中占比较少，但耗时很高，GPU对矩阵乘做了很多优化通常能快16X，因此减少非矩阵乘的计算量非常重要。
>   - **更好的并行性**，即使只有一个头也可以在多个线程块之间并行计算。
>     - 除了batch和head维度，序列长度也要支持并行化，这样能提高GPU占用率。
>   - 线程块内部，通过合理的编排warp来减少共享内存不必要的访问以及通信。
> - 经过上面三个改造点，性能上v2比v1提升来2倍，效率接近GEMM,达到理论FLOPS的70%
> - 使用了cutlass



![image-20250511165841859](./LLM-MLSys/image-20250511165841859.png)

* 计算重排序：将外循环改为遍历Q的块内循环遍历K,V的块，提高了数据局部性和并行性。
  * Q比KV在SRAM可以驻留更长的时间，缓存的存活时间更长，更能减少HBM的访问次数。
* 归一化操作：放在循环外， GPU 线程之间的并行性得到了极大的提升。

* 对于前向计算:
  1. 改成了先遍历Q在遍历kv，这样做则是在使其在行块实现了并行。 每个行块分配给一个GPU的thread block，从共享内存的视角看S可以被更好的复用，从并行度上将，可以利用序列维度的并行性来加速计算。
  2. 对于每个work内部的warp，尽可能的减少其对共享内存的读写可以获得可观的加速，fa1 是共享kv，但是q需要被所有warp访问和读写，主要是频繁的更新共享内存。
  3. 而 fa2，共享了q，每个warp读取自己分块内的kv，不需要更新与通信，获得了加速。
* 对于反向计算:
  1. 还是按照列块进行并行，这样并行的组块之间有最小的通信行为，否则dk和dv也要共享通信了。
  2. 尽管按列分块后，dq，dk，dv之间的相互依赖很复杂，但避免切k，也依旧可以减少warp内部的共享内存读写的开销。

#### FlashAttention-3: Asynchrony and Low-precision

**洞察**:  没有充分利用最新硬件中的新功能(tensor core 与 TMA)

1. 异步化: 利用专用warp重叠计算，matmul和softmax。
2. 低精度: 应用FP8量化，更好的利用tensor core特性。

挑战: 重写FA2来适配异构硬件，最小化FP8/4的量化误差。

**方案**: 

1. 专用warp异步化: 通过拆解生产者/消费者warp模式，移动数据来实现指令与访存的重叠
2. 隐藏softmax计算:通过优化依赖关系，将非GEMM的计算隐藏在GEMM的可异步化阶段
3. 块量化/非相干处理:  补偿FP8量化造成的精度损失。

* Triton实现：显存上实现ringbuffer

#### FlashMask: Rich Mask Extension

https://arxiv.org/pdf/2410.01359



### Decoding优化

* Speculative Decoding, Lookahead Decoding, Flash-Decoding, Flash-decoding++, Deja Vu, Atom, Continunous Batching，Prefill-Decode Disaggregating

#### Speculative Decoding

> * [GPU Mode Lecture 22: Hacker's Guide to Speculative Decoding in VLLM](https://www.youtube.com/watch?v=9wNAgpX6z_4)【1】
>   * Cade Daniel
>   * Working on LLM inference in vLLM
>   * Software Engineer at [Anyscale](https://www.anyscale.com/)
>   * Previously, model parallelism systems at AWS 
>     - https://arxiv.org/abs/2111.05972 
>   * https://x.com/cdnamz 
> * Recommended reading: Andrej Karpathy’s tweet on speculative decoding 【2】
>   - https://x.com/karpathy/status/1697318534555336961 
> * 《Accelerating LLM Inference with Staged Speculative Decoding》【3】
> * 《Speculative Decoding: Exploiting Speculative Execution for Accelerating Seq2seq Generation》【4】
>
> * 《Fast Inference from Transformers via Speculative Decoding》【5】

##### Intro

![image-20251007142108701](./LLM-MLSys/image-20251007142108701.png)

- Memory-boundedness
  - In memory-bound LLM inference, the full GPU compute capacity is underutilized
  - The unused compute can be used, if we can find a way to use it
- Not all parameters required for every token
  - Do we really need 70B parameters to answer “What is the capital of California”? Probably not…
- Idea:
  - Try to predict what large model will say
  - Get probabilities of predictions
  - Use heuristic to accept or rejection the predictions based on probabilities

* Draft model
  * use a small and cheap draft model to first **generate a candidate sequence of K tokens - a "draft"**. 
* large model
  * Then we feed all of these together through the big model in a batch. 
  * This is almost as fast as feeding in just one token, per the above. Then we go from left to right over the logits predicted by the model and sample tokens. Any sample that agrees with the draft allows us to immediately skip forward to the next token. 
  * If there is a disagreement then we throw the draft away and eat the cost of doing some throwaway work (sampling the draft and the forward passing for all the later tokens).

![image-20250531020213917](./LLM-MLSys/image-20250531020213917.png)【3】

![image-20250531015417368](./LLM-MLSys/image-20250531015417368.png)【3】

##### 结论

![image-20250531021603085](./LLM-MLSys/image-20250531021603085.png)

![image-20250531021629279](./LLM-MLSys/image-20250531021629279.png)

- γ (gamma) : 推测步数或候选Token数量 。它很可能表示小型的“草稿模型”（draft model）一次提议的候选Token的数量。
  - 更大的 γ 意味着草稿模型一次会生成更多的候选Token，供大型的“目标模型”（target model）并行验证。
- α (alpha) : 推测解码的效率或接受率相关的指标 。它可能与草稿模型提议的Token被目标模型接受的平均比例或质量有关。
  - 更高的 α 通常意味着草稿模型的提议更准确，或者推测过程更有效，导致更多的候选Token被接受。
- 推测解码的潜力 : 当 α 较高时（例如 α > 0.8），即使 γ 较大（如 γ=10），运算量的增加也相对可控（例如小于2倍），同时能获得显著的加速效果（例如5-7倍）。

![image-20250531033629475](./LLM-MLSys/image-20250531033629475.png)



##### Losslessness --> rejection sampling

> (proof of losslessness): [Accelerating Large Language Model Decoding with Speculative Sampling](https://arxiv.org/pdf/2302.01318) 

- Is the output of speculative decoding different than the target model?

  - TL;DR No if using rejection sampling, subject to hardware numerics
  - Diagram https://github.com/vllm-project/vllm/pull/2336 
  - Yes if using lossly sampling technique, e.g. Medusa’s typical acceptance (but higher acceptance rate!)

固定同一个已生成前缀，$q$ 是草稿模型实际用于提议的分布，$p$ 是目标模型应用 temperature、top-k 等采样规则后的目标分布。草稿串行猜 $\gamma$ 个 token，目标模型借助因果掩码一次并行前向，为每个草稿位置以及全接受后的下一个位置给出分布。按顺序验证，只要首次拒绝就丢弃余下草稿，因为它们依赖的前缀已经变了。[Leviathan 等，Algorithm 1](https://proceedings.mlr.press/v202/leviathan23a.html)

对提议 $x$，接受概率取下式。草稿给多了的部分按比例削掉，给少了的全部接受。因此经「直接接受」路径输出 $x$ 的概率为两者较小值：

$$
a(x)=\min\!\left(1,\frac{p(x)}{q(x)}\right),\qquad
q(x)a(x)=\min(p(x),q(x))\quad(q(x)>0).
$$

拒绝时补一个 **recovered token**。设 $[u]_+=\max(u,0)$。总拒绝概率 $r$ 恰好等于目标分布尚未得到的概率质量，因而可按缺口重新分配：

$$
r=1-\sum_y\min(p(y),q(y))=\sum_y[p(y)-q(y)]_+,\qquad
p_{\rm recover}(x)=\frac{[p(x)-q(x)]_+}{r}\quad(r>0).
$$

把两条输出路径加起来，就恢复了目标分布：

$$
P(\mathrm{output}=x)=\min(p(x),q(x))+[p(x)-q(x)]_+=p(x).
$$

例如词表只有 A、B，草稿分布为 (0.8, 0.2)，目标为 (0.5, 0.5)。草稿 A 以 5/8 的概率接受，直接贡献 0.5；草稿 B 全收，贡献 0.2。剩下 0.3 的拒绝概率全部补给 B，最终两者各占 0.5。即使草稿从不提议某个目标 token，残差分支也能补回它；若 $r=0$，所有提议都接受，无需计算残差分布。对每个已接受前缀重复此论证，整条输出序列与逐步目标采样同分布。它不要求同一随机种子逐字一致；有限精度、不同采样过滤或近似接受规则仍需单独验证。

每轮至少产出一个 token（忽略序列终止或长度上限）。草稿与目标越接近，平均接受率越高；是否加速，还要把起草、并行验证和废弃后缀的开销都算入耗时。

- **Bonus token:** All speculative tokens may be accepted. We can sample from target model distribution normally in this case

  - → we get an additional token in the happy-path!
  - ![image-20250601011458695](./LLM-MLSys/image-20250601011458695.png)

##### top1 vs top-k “tree attention”

> - https://sites.google.com/view/medusa-llm 
> - https://arxiv.org/pdf/2305.09781 
> - https://www.together.ai/blog/sequoia 

- Top-1: proposal method suggests 1 token per sequence per slot
- Top-k: proposal method suggests k tokens per sequence per slot
- Currently only top-1 proposal and scoring is supported
  - Top-k is a future work
  - Most aggressive speedups require top-k attention masking
  - FlashInfer going to support masking
  - https://github.com/vllm-project/vllm/issues/3960 

##### 工程实现

![image-20250531034753144](./LLM-MLSys/image-20250531034753144.png)

* How to evaluate speedup?

  - Simplified version:

    - Inter-token latency = step time / number of tokens per step in expectation
    - Example without speculative decoding: 30ms / 1 → 1 token per 30ms
    - Example with speculative decoding: 40ms / 2.5 → 1 token per 16ms

    - Key factors
      - How long does it take to propose?
      - How accurate are the proposals?
      - How long does it take to verify / other spec framework overheads?

  - In practice:
    - https://github.com/vllm-project/vllm/blob/main/vllm/v1/spec_decode/metrics.py
      - Acceptance rate – “How aligned is the proposal method with the target model?”
      - System efficiency – “How efficient is the deployment compared to 100% acceptance rate?”

##### Lookahead scheduling

- Problem: Scoring speculative tokens generates KV. How can we save accepted KV to skip regeneration and reduce FLOPs requirements?
- Recommended reading: [What is lookahead scheduling in vLLM?](https://docs.google.com/document/d/1Z9TvqzzBPnh5WHcRwjvK2UEeFeq5zMZb5mFE8jR0HCs/edit#heading=h.1fjfb0donq5a)
- TL;DR:
  - vLLM’s scheduler allocates additional space for KV
  - The SpecDecodeWorker uses the space to store KV of speculative tokens
  - Accepted token KV is stored correctly

##### Dynamic speculative decoding

- Problem: As batch size increases, spare FLOPs is reduced. How can we ensure spec decode performs no worse than no spec decode?
- Recommended reading: https://github.com/vllm-project/vllm/issues/4565 
  - Work by Lily Liu and Cody Yu
- TL;DR
  - Based on the batch size, adjust which sequences have speculations (or disable spec dec altogether)
  - Future work: per-sequence speculation length

![image-20250601012653322](./LLM-MLSys/image-20250601012653322.png)

DeepInfer 的 **DSpark** 把“per-sequence speculation length”推进到了生产实现。draft model 每次先生成 5 个 token，Confidence Head 预测不同请求、不同位置的接受概率；调度器再结合硬件吞吐曲线，只验证边际收益最高的前缀，而不是固定验证 5 个。生产工作点约为每个 rank 60 条并发序列时，平均验证长度从 5.00 降到 3.58，平均接受长度从 3.30 小幅降到 3.21，估算吞吐提高 5.4%；48–72 并发时提高 3.6%–6.7%，16 并发时反而下降 1.5%。因此动态验证是随 batch 和硬件曲线变化的调度问题，不是固定会加速的算法开关。

异步调度又带来一步反馈延迟：CPU 规划 `schedule(N+1)` 时还拿不到第 $N$ 步的置信度，只先确定总验证预算；各请求的实际长度随后由 GPU kernel 重新计算。来源：[DeepInfer 部署 Q&A：Speculative decoding](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/doc/inference_deployment_qa.md#speculative-decoding)。

##### Batch expansion

- Problem: How to support scoring when **PagedAttention only supports 1 query token per sequence**?
- Recommended reading: [Optimizing attention for spec decode can reduce latency / increase throughput](https://docs.google.com/document/d/1T-JaS2T1NRfdP51qzqpyakoCXxSXTtORppiwaj5asxA/edit#heading=h.kk7dq05lc6q8)
- TL;DR
  - We create “virtual sequences” in SpecDecodeWorker each with 1 query token
  - This expands the batch (and duplicates KV loads in the attention layers)
  - We can remove this with an attention kernel which supports PagedAttention + multiple query tokens per sequence
  - Contact https://github.com/LiuXiaoxuanPKU for more information

##### Future Contribution Ideas

- More engineering
  - Retrieval-acceleration https://arxiv.org/html/2401.14021v1 
  - Chunked prefill + spec decode
  - Prefix caching + spec decode
  - Guided decoding + spec decode
  - Inferentia / TPU / CPU support
- More modeling
  - Meta-model for speculation length
  - Meta-model for speculation type
- Large / mixed engineering+modeling
  - Multi-LoRA draft model (specialize to domains)
  - Online learning draft model https://arxiv.org/abs/2310.07177 
  - Batched parallel decoding https://github.com/vllm-project/vllm/issues/4303 

#### 树状投机

##### Sequoia: 基础树状

![image-20251007142328516](./LLM-MLSys/image-20251007142328516.png)

##### EAGLE: 高速树状投机，用于DeepSeek MTP

![image-20251007142456171](./LLM-MLSys/image-20251007142456171.png)

##### FR-Spec: 优化EAGLE的起草模型的词表效率

![image-20251007142712622](./LLM-MLSys/image-20251007142712622.png)

![image-20251007142812542](./LLM-MLSys/image-20251007142812542.png)

![image-20251007142837046](./LLM-MLSys/image-20251007142837046.png)

### MoE 推理 —— Expert Parallelism

#### Intro

![image-20251003005914473](./LLM-MLSys/image-20251003005914473.png)

![image-20251003010149803](./LLM-MLSys/image-20251003010149803.png)

* Arctic、DeepSeek-V3

![image-20251003010751098](./LLM-MLSys/image-20251003010751098.png)



#### Seed Paper

https://arxiv.org/abs/2504.02263

#### DeepSeek解法



## 推理框架

> 范式：预训练Embedding+轻量化线上模型

### Intro

* MLLM推理
  * SGLang
  * LMDeploy
  * vLLM
* ![utilize-gpu](./LLM-MLSys/utilize-gpu.png)
* 模型加速：TensorRT、DL complier
  * Layer & Tensor Fusion: 横向/纵向的融合，减少copy显存; layer merge
  * Weights & Activation Precision Calibration
    * Symmetric quantization: 超参threshold，超过会截断，提高转换精度
    * 用KL-divergence来衡量threshold

  * Kernel Auto-Tuning: 找当前硬件下最优的卷积算法、kernels、tensor layouts
  * Dynamic Tensor Memory: 给层加引用计数 

#### vLLM v.s. Sarathi v.s. Sarathi + POD

![image-20251005182019260](./LLM-MLSys/image-20251005182019260.png)

#### Triton v.s. In-house inference server

![image-20251021140125431](./LLM-MLSys/image-20251021140125431.png)

### DeepInfer：生产推理系统不只是模型执行引擎

> 来源：[DeepSeek V4.1 Flash 大规模推理部署实践（中文原文）](https://zhuanlan.zhihu.com/p/2095560295930508953)、[DeepInfer 官方仓库](https://github.com/deepseek-ai/DeepInfer/tree/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9)、[持续更新的部署 Q&A](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/doc/inference_deployment_qa.md)。整理时间：2026-10-21。

DeepInfer 是 DeepSeek V4.1 Flash 生产服务使用的推理框架。官方披露单集群每天处理 **155 万亿 token**，折合约 **17.9 亿 token/s 的集群总吞吐**；按谷价计算，每 GPU-hour 收入为 **38 美元**。这组数字说明它已经运行在商业规模，但不能直接当作框架 benchmark：官方没有同时给出 GPU 数量、输入/输出 token 口径、请求长度和并发分布、SLO、峰谷利用率及成本，收入也不等于利润或硬件成本，因此无法反推 tokens/s/GPU，也不能直接与 vLLM、SGLang 的离线结果比较。

**先区分生产系统与开源范围。** 仓库开源的是离线推理核心，包括优化 kernel、模型与采样 runtime、EP/EPLB、DSpark、SWA bounded replay、异步调度、batch-invariant inference 和 structured output。一个完整在线服务还需要 KV cache 系统、Vision Encoder / Prefill / Decode 分离、跨 DP 副本负载均衡；这些组件与 DeepSeek 内部基础设施耦合，Q&A 公开了设计，但代码并未完整开源。因而“DeepInfer 开源”不等于截图中的生产集群已经可以原样复现。

![DeepInfer 的 VE/P/D 分离与 KV cache 存储架构](./LLM-MLSys/deepinfer-v4.1-inference-architecture.png)

*图：DeepSeek 官方架构。黑线是请求流，蓝线是 KV cache 流；API 在 Entrypoint 进入独立的 Vision Encoder、Prefill、Decode 服务，并由各自的 load balancer 调度，block KV cache 落到外部 3FS。*

生产架构围绕不同阶段的瓶颈分别选并行和调度策略：

- **Prefill** 使用 EP2–8 / DP2–8，在 HBM 容得下的前提下尽量采用较小 EP，以保留单机部署和计算效率。请求先按上下文长度分成 `<16K / 16–64K / 64–256K / ≥256K` 四档，再根据历史 compute quota 动态分配 engine；单卡 chunk 大小由拟合的二次成本模型在时间预算内求解。
- **Decode** 使用 EP64–128 / DP64–128 的 Wide-EP。它用更多 GPU 分摊 MoE 专家权重的读取，并依赖冗余热专家与 EPLB 避免 straggler；Decode Load Balancer 同时平衡请求数和 KV 总长度。官方称生产调度约达到理想均衡离线 benchmark 的 80%。
- **VE/P/D 分离**让 Vision Encoder、Prefill、Decode 分别扩缩容，也把 TTFT 与 TBT 的资源控制拆开。DeepSeek 当前不用 TP/CP；推荐的最小高效单元约为 64 张 prefill GPU 加 64 张 decode GPU。这里的选择依赖 V4.1 Flash 的 MoE、节点规模和互连，不能推广为所有模型的固定配置。

![DeepInfer Wide-EP 的 decode 吞吐与单用户速度](./LLM-MLSys/deepinfer-wide-ep-decode-pareto.png)

*图：官方离线数据。EP64DP64 相比 EP8DP8 把吞吐—交互速度 Pareto 前沿向外推，但总卡数和专家副本数也不同；它说明 Wide-EP 在这一部署上有效，不是等资源的框架横评。*

它提供了一个更完整的推理优化视角：kernel 只决定局部执行效率，生产吞吐还取决于[阶段分离](#prefill-decode-disaggregating-pd分离)、[KV-cache 的跨请求复用](#deepinferblock-kv-与-swa-state-分层)、MoE 热点专家再平衡、请求路由、异步 CPU/GPU 流水线以及 API 编解码。DeepSeek 另外开源 `deepseek-recipe`，把 Chat Completions、Responses、Messages 三类协议统一为 token 序列，并用 special-token 分段并行编码和流式状态机减少长输入与工具参数的 CPU 开销。



### Triton Inference Server

> https://developer.nvidia.com/blog/power-your-ai-inference-with-new-nvidia-triton-and-nvidia-tensorrt-features/#multi-gpu_multi-node_inference
>
> b站质量比较高的入门教学视频 https://www.bilibili.com/video/BV1KS4y1v7zd
>
> https://docs.nvidia.com/deeplearning/triton-inference-server/release-notes/overview.html#overview

#### Intro

* 本图：推理服务的要素齐全

![image-20251021011746074](./LLM-MLSys/image-20251021011746074.png)



![image-20251021013003706](./LLM-MLSys/image-20251021013003706.png)



##### 推理框架的设计

![image-20251021013611335](./LLM-MLSys/image-20251021013611335.png)

* 模型分为三类
  * 独立的
  * ensembled with a model pipeline
  * stateful model，比如LLM
    * oldest是一种允许打sequence batch的策略，只要保证顺序即可
  * ![image-20251021014149599](./LLM-MLSys/image-20251021014149599.png)

#### 应用

![image-20251021140306069](./LLM-MLSys/image-20251021140306069.png)

#### scheduling、batching、streaming

* 默认是default scheduler

* dynamic_batching


```
dynamic_batching {
	preferred_batch_size:[4,8],
	max_queue_delay_microseconds: 100,
}
```

* streaming

![image-20251021014859343](./LLM-MLSys/image-20251021014859343.png)

##### 优化细节

* Client/server在本地：
  * Reduces HTTP/gRPC overhead: Inputs/outputs needed to be passed to/from Triton are stored in system/CUDA shared memory. 

#### multi model serving、instance-group

* [instance-group](https://docs.nvidia.com/deeplearning/triton-inference-server/archives/triton_inference_server_1140/user-guide/docs/model_configuration.html#section-instance-groups)
  * ![image-20250917200712691](./LLM-MLSys/image-20250917200712691.png)
  * ![image-20251024004214705](./LLM-MLSys/image-20251024004214705.png)
  
* 使用 multi streams 实现
  * ![image-20250917201955610](./LLM-MLSys/image-20250917201955610.png)

#### Stateful model

![image-20251022004941200](./LLM-MLSys/image-20251022004941200.png)

#### Model Pipelines

##### Ensemble model

https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/ensemble_models.html

![image-20251021014957347](./LLM-MLSys/image-20251021014957347.png)

##### BLS(Business Logic Scripting)

https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/bls.html



#### Step-by-step

##### Prepare the Model Repository

![image-20251021151841663](./LLM-MLSys/image-20251021151841663.png)

![image-20251021163316269](./LLM-MLSys/image-20251021163316269.png)

##### Configure the Served Model

![image-20251021180832920](./LLM-MLSys/image-20251021180832920.png)

![image-20251021181028150](./LLM-MLSys/image-20251021181028150.png)

* version policy

![image-20251021181939060](./LLM-MLSys/image-20251021181939060.png)

* instance groups

![image-20251021182528915](./LLM-MLSys/image-20251021182528915.png)

* Scheduling

###### warmup

![image-20251022005418293](./LLM-MLSys/image-20251022005418293.png)

###### TensorRT优化

![image-20251022005113058](./LLM-MLSys/image-20251022005113058.png)

##### 

##### Launch Triton Server

![image-20251022015043843](./LLM-MLSys/image-20251022015043843.png)

![image-20251024004412153](./LLM-MLSys/image-20251024004412153.png)





##### Configure an Ensemble Model

* [AI 推理入门必看 | Triton Inference Server 编程实战入门教程四](https://www.bilibili.com/video/BV1tt4y1h75i)

##### Send Requests to Triton Server

* 三种：http、grpc、capi





#### 更多能力

##### Metrics

![image-20251021140234653](./LLM-MLSys/image-20251021140234653.png)

##### Model Analyzer

> https://www.bilibili.com/video/BV1R3411g7VR?spm_id_from=333.788.videopod.sections&vd_source=65f5ae8ea74e17ab3f49a362930881e1

* Performance&memory analysis 

##### PyTriton

https://github.com/triton-inference-server/pytriton

##### Triton Management Service

NVIDIA Triton Management Service provides model orchestration functionality for efficient multimodel inference. This functionality, which runs as a production service, loads models on demand and unloads models when not in use. 

It efficiently allocates GPU resources by placing as many models as possible on a single GPU server and helps to optimally group models from different frameworks for efficient memory use. It now supports autoscaling of NVIDIA Triton instances based on high utilization from inference and encrypted (AES-256) communication with applications. [Apply for early access to NVIDIA Triton Management Service.](https://developer.nvidia.com/tms-early-access)

### TensorRT

> https://developer.nvidia.com/blog/power-your-ai-inference-with-new-nvidia-triton-and-nvidia-tensorrt-features

#### Intro

* Model Parser 解析TensorFlow/Caffe模型
  * [ONNX Parser](https://github.com/onnx)
* TensorRT Network Definition API
  * 自定义算子需要自己写
* TF-TRT (TensorFlow integration with TensorRT) parses the frozen TF graph or saved model, and **converts each supported subgraph to a TRT optimized node** (TRTEngineOp), allowing TF to execute the remaining graph.

#### 优化原理

> https://zhuanlan.zhihu.com/p/667727749

* Hardware Aware Optimazation
  * 不同硬件，模拟kernel最优解`trtexec --timingCacheFile=`
  * Type of hardware（DLA/Hardware capability...）
  * Memory footprint（Share, Cache, Global...）
  * Input and output shape
  * Weight shapes
  * Weight sparsity
  * Level of quantization （so, reconsider memory)
* 强制选择kernel：`AlgorithmSelector`

#### Torch-TensorRT

https://github.com/pytorch/TensorRT/releases/tag/v2.8.0

> https://docs.pytorch.org/TensorRT/
>
> https://docs.pytorch.org/TensorRT/dynamo/dynamo_export.html
>
> https://docs.pytorch.org/TensorRT/fx/getting_started_with_fx_path.html

#### 更多能力

* Multi-GPU multi-node inference



### Nvidia Dynamo

> https://github.com/ai-dynamo

* Core Framework
* **[LLM Optimized Components](https://github.com/ai-dynamo/dynamo/tree/main/lib/llm)**
  - Disaggregated Serving Engine: Decoupling of prefill and decode to optimize for throughput at latency SLOs
  - Intelligent Routing System: Prefix-based and load-aware request distribution
  - KV Cache Management: Distributed KV Cache management
* NIXL
  * *NVIDIA Inference Xfer Library* (*NIXL*) is targeted for accelerating point to point communications in AI inference frameworks such as NVIDIA Dynamo.



### Faster Transformer

![faster transformer](./LLM-MLSys/faster-transformer.png)

* 设计思路

  * decoder和decoding两层抽象，适用于不同灵活性的场景

* 模型结构

  * GPT-2 model
    * Only one attention block
    * No beam search
    * Support sequence length <= 4096
  * Faster Transformer的实现：
    * encoder参考BERT
    * decoder和decoding参考OpenNMT-tf (Attention is all you need)、GPT-2

* encoder和decoder的讨论

  * encoder一次输入的词多、运行次数少、对GPU更友好
  * decoder和上述相反，但依据Amdahl's Law，在encoder和decoder共用的场景，decoder是瓶颈

* 优化的讨论

  * encoder：瓶颈是kernel launch bound，kernels are too small
    * Fused Encoder: Fuse the kernels except GEMMs (General Matrix Multiplication)  as much as possible，GEMM用tensorcore优化。更进一步可以利用cutlass工具fuse multi-head attention
  * decoder：更多small kernels
    * **Fuse multi-head attention：原因是decoder的batch size是1，不必要对GEMM优化**
  * decoding : 
    * fuse the softmax and top k operations by [online-softmax](https://github.com/NVIDIA/online-softmax)
    * use [CUB](https://nvidia.github.io/cccl/cub/) to accelerate the reduce operations
    * [beam search](https://towardsdatascience.com/an-intuitive-explanation-of-beam-search-9b1d744e7a0f) 之前要 FP16 转 FP32
      * Beam width
    * [effective_transformer by ByteDance](https://github.com/bytedance/effective_transformer): 记录每个sentence的padding前缀和，矩阵计算前移除无用的padding，做attention时再映射回来，本质上是追求tensor的紧致组织。
  * INT8 optimization：QAT + **without quantizing residuals** => 精度损失少

  ![INT8](./LLM-MLSys/INT8-optimization.png)



### SGLang

* Intro
  * known for its almost [zero-overhead batch scheduler](https://lmsys.org/blog/2024-12-04-sglang-v0-4/) and fast [constrained decoding](https://lmsys.org/blog/2024-02-05-compressed-fsm/)

#### 性能优化

* [SGLang 性能优化知识点2025-9月月报](https://mp.weixin.qq.com/s/6AVsx9FavxCjVmnmzVyoLw)
  * 许多细节性能优化，适合走读源码

#### CPU 争用与隔离：语音 serving 的 host-bound 工程（SGLang Omni 案例）

> 来源：Guitar Cat + LLM @GenAI_is_real，X Article《重新审视 CPU 资源作为语音模型 Serving 过程的一等公民》[x.com/i/article/2090129119996698624](https://x.com/i/article/2090129119996698624)，2026-08-20（SGLang Omni 项目组）。关联 Issue #907 / #921 / #1296 / #1308，PR #1183 / #1260 / #1321 / #1343 / #1388 / #1405 / #1415 / #1417 / #1423 / #1463。整理时间 2026-08-25。

* 背景判断：长期优化 long context（对着 GPU Runtime 疯狂优化）的惯性会让人忽视 CPU；语音模型（ASR/TTS）是短请求、高并发、host-bound 场景——单步 kernel 只有微秒级，大量时间花在 stage 间调度与请求构建上。
* 识别 host-bound：H100 profiling 中 GPU 94.3% 时间空转（相邻 kernel 间隔约是 kernel 本身时长的 17 倍）；把 host CPU 砍到约 1/4 吞吐掉约七成，而 SM clock 降到 0.455 倍只掉一成。

**CI 性能工程：calibration + 门禁（通用纪律）**

* 性能「只进不退」：每个性能提升的 commit 立刻做 calibration——5 次重复取最低值作为新 CI threshold，从而能抓住后续任意回退；
* 用 CI 抓 CPU 问题的案例：PR 1183 更新 SGL 后 PR 1260 calibration 把 Fun-ASR 门禁 115.3 → 128.2 req/s；随后 CI 大面积不达标，同一 commit 跨轮吞吐差近 4 倍（正常 128–139，最低 36）——根因是主机 CPU 负载波动（calibration 恰好落在每小时 0–7 job 的空闲窗口，之后 13–27 job/小时）。

**flashinfer JIT 编译的 CPU 大坑（CI 可复现性）**

* kernel 走 JIT：缓存命中毫秒级加载，不命中现场编译几十分钟；一次整机重编译能把 ASR 从 122 qps 打到 41；
* 缓存不命中三原因：镜像没预热 cutlass MOE 家族 kernel；镜像 Python 3.12 vs CI venv Python 3.11 版本不一致导致预热产物全部失效；现场编译产物写在容器内、销毁即丢；
* 修复：镜像预热全部产物（含 cutlass MOE）+ CI 对齐 Python 3.12 复用镜像内 Torch / FlashInfer → fused_moe 首次调用从 481s 编译变 1.4s 加载。

**CPU 资源的三维模型与争用机制**

* 三维：核数 / 每秒 CPU 时间（cgroup quota）/ 频率。实验：核数 32 → 2 吞吐几乎不动；quota 限 25% 吞吐只剩 16%；GPU 频率减半只掉 20%；
* 服务器几百线程加起来只占约一个核且多串行 → 加核不线性；出路是「多进程/多副本真用上多核」（同卡 DP+MPS、多进程 router）或「保护每秒 CPU 时间」（绑核 + allocator）；
* 争用的本质是「每毫秒推进的活变少」而非「排队」：共享核区实验 PSI<0.01（几乎没在等核），但每请求 CPU 毫秒数 51–52 → 72–83（约 1.5 倍），吞吐 82 → 48–58——SMT sibling 抢占 + 全核频率被压低；
* 结论：扩容解决不了争用，需要 cpuset 把整个物理核（连同两个 SMT sibling）划给服务独占——cgroup quota 只限总量，挡不住两个进程挤在同一物理核。

**从手动绑核到 CPU allocator**

* 手动管理不可行三原因：taskset 只能约束本进程（同机其他进程照样进核区）；超线程 sibling 拓扑（一对 sibling 分给两个进程就制造争用）；serving 拓扑灵活（DP+MPS、进程级 replica 需按 stage / 副本细粒度分核）；
* 实验：只约束本进程收益仅 10–15%；对同机负载一并约束吞吐 2.5 倍——收益来自「把同机负载关进有界核集合」，必须有一份覆盖全机的 plan；
* CPU allocator（PR 1463）：拓扑感知、从 sysfs 做物理核 + 超线程配对、覆盖整棵进程树；与人工 CORE_BLOCKS 对比 0.92–1.02x（wash）——买的是自动、正确、覆盖全树的放置方案 + 争用可见接口，不是额外吞吐；
* host 开销剖析：Fun-ASR 每请求约 45ms host orchestration（pre-LM encoder 45% / scheduler loop 28% / 请求构建 17% / router 9%，fbank 音频预处理仅 3.2ms），Qwen3-ASR 约 35ms；饱和时约 4.2 核 → 声明 5 个独占物理核；
* 争用环境验证（1×H200，A-B-A-B）：重负载时 allocator 开/关吞吐比 3.54×，开启后 ≈ 空载 98%。

**生产环境：收益几乎归零的教训（最重要的 insight）**

* 生产形态（同卡 DP + MPS、无外部负载）18 个配对点 +0.43%，无稳定正向趋势；
* 原因：生产独占机器、CPU 不稀缺（每模型 host 处理只用 2–5 核、DP/MPS 并行也只 20–30 核 vs 服务器上百核）；隔离收益来自「挡外部争用」，不是「内部 stage 怎么分核」；static allocator 难成生产方案（可用核充足时 OS 调度够用，划分不当反而降性能、corner case 多）；
* 通用结论：优化价值取决于环境，不能把单一场景（高争用 CI）的收益推广到所有场景；做优化要因地制宜，找任务与环境的根本性限制因素（对照：对着 GPU 疯狂优化是 long context 场景的惯性）。

**结论三件事**

1. 多进程充分利用多核：单条 host 链吃不满一个核，DP + MPS、进程级 replica 才能真正用上多核；
2. 优化每个环节充分利用单核：encoder service、stage 间调度、请求构建、kernel launch（CUDA Graph 已压掉 kernel launch 大头，下一步是调度与请求构建）；
3. 部署时避免外部争用：从容器部署与任务管理角度估算 CPU 负载，避免任务互相争用——真正打垮服务的是同机外部任务，而非框架内细粒度管控。



### vLLM

#### Intro

* core principles
  * Ease-of-use
  * Great performance
    * 演进路线是优先优化throughput，后优化latency
  * Hardware agnosticity

* 优化特性
  * PagedAttention/tensor parallelism
  * Optimized multi-LoRA
  * Chunked prefill
  * 长上下文稀疏注意力：[DSA indexer 的 prefill query-row TP 分片](#vllm-54951跨-tp-rank-分片-prefill-query-rows)
  * Automatic prefix caching
    * block level实现
  * Guided decoding
    * 限制token类型，比如json语法
  * Quantization (fp8 WIP, and others)
  * Pipeline-parallelism (WIP)
  * Prefill disaggregation (WIP)

* Hardware agnosticity
  * NVIDIA, AMD, Inferentia, TPU (WIP), CPU 



### ollama

* 更适合本地实验
* [ollama deepseek-r1](https://ollama.com/library/deepseek-r1:8b)
* open-webui 版本：dyrnq/open-webui:latest

### NVIDIA ASR & TTS SOLUTIONS

#### ASR WFST decoding

* ASR Pipeline

  * 多级的转换：speech -> phoneme -> character -> word -> sentence
    * 即使是深度学习兴起，工业界少有用e2e
    * 多级带来海量choices，需要构建一个decoder解决识别任务(a search problem)

  * ASR system overview

![ASR-system](./LLM-MLSys/ASR-system.png)

> *Q: How do we combine HMM, Lexicon & LM together?*
>
> *A: WFST (Weighted Finite State Transducer)*

* WFST是一种图的表示方式，能通用地表示上述三种模型，然后这三张图可以合并。

  * 模型级联 :

    - HMM (声学模型) 的输出是音素phoneme。
    - 词典将音素序列映射到词语。
    - 语言模型评估词语序列的合理性。在 WFST 框架下，这些模型的输出和输入可以自然地连接起来。

  * WFST Decoding: 
    * 图的最短路径问题 : 在组合后的 HCLG 图中，从起点到终点的路径代表了一个可能的识别结果，路径上的权重累积代表了这个结果的可能性。解码的目标就是在这个图中找到权重最小（或概率最大）的路径。
    * 令牌传递 (Token Passing) : 这是一种动态规划算法，用于在 WFST 图中进行搜索。解码器逐帧处理音频，将“令牌 (token)” 在图中的状态间传递和扩展，每个令牌记录了到达当前状态的路径和累积得分。

#### Kaldi CUDA decoding pipeline

> - Blogs: https://developer.nvidia.com/blog/gpu-accelerated-speech-to-text-with-kaldi-a-tutorial-on-getting-started/
> - Kaldi integration with Triton: https://github.com/NVIDIA/DeepLearningExamples/tree/master/Kaldi/SpeechRecognition
> - Kaldi GPU decoder
>   - NGC: nvcr.io/nvidia/kaldi:20.08-py3
>   - Kaldi github: github.com/kaldi-asr/src/cudadecoder

* WFST Decoding逻辑判断和对象copy较多，之前很长时间CPU实现
* GPU DECODE CHALLENGES
  * Dynamic workload
    * Amount of parallelism varies greatly throughout decode process
    * Can have few or many candidates moving from frame to frame
  * Limited parallelism
    * Even with many candidates, the amount of parallelism is still far smaller to saturate a GPU
  * Complex data structure
    * Need a GPU-friendly data layout to obtain high performance on GPU
* CUDA DECODER
  * Operate FST on GPU
    * CudaFst takes ~1/3 of its original size
  * Accelerate decoding by parallelization
    * Batch processing: batch不同语句的chunks，支持context switch
    * Token Passing in parallel
  * Process in streaming manner
* ASR GPU PIPELINE: e2e acceleration, feature extraction + Acoustic Model + Language Model
  * 结合Triton Inference Server


![asr-pipeline](./LLM-MLSys/asr-pipeline.png)

#### Text To Speech(TTS) Synthesis

* Modern TTS Solution

  * Synthesizer: TACOTRON 2模型，合成发音特征

  * Vocoder：声码器 WAVENET、WAVEGLOW
    * 思路：利用可逆网络生成声音, affine coupling layer很关键

![waveglow](./LLM-MLSys/waveglow.png)



* BERT
  * 挑战 (在 TTS 或相关声学/韵律建模中) :
    - 多音字消歧 (Polyphone disambiguation) : 确定多音字在特定上下文中的正确发音。
    - 韵律结构预测 (Prosodic structure prediction) : 预测语音的停顿、重音、语调等韵律特征，使合成语音更自然。

* BERT Optimization: 
  * 对self-attention layer做kernel fusion
  * Amp

## 模型训练

> 并行训练参考 MLSys.md

### 大规模集群

训练可靠性也有完整性前提：相同项目代码和正常硬件，不保证各 rank 加载相同依赖、采用相容的采样 / 更新规则或参与相同通信序列。内部可写依赖被改变后，异常可能呈现为 loss spike、偶发超时和节点退出。机制与证据边界见[训练完整性：内部篡改与随机故障伪装](./Security-Privacy-Cryptography.md#训练完整性内部篡改与随机故障伪装)。

- [Meta LIama 3](https://engineering.fb.com/2024/03/12/data-center-engineering/building-metas-genai-infrastructure/)，16k GPU 并行训练，背靠（独立的）两个规模达24K 的 H100 集群，分别基于 RoCE 和 IB 构建单链路带宽400Gbps的节点互联。
- [Google Gemini 1.5](https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)，基于数十个 4k TPUv4 Pod 并行训练，Pod 内部 3D-Torus ICI 互联，单链路带宽 800Gbps。
  - TPU有SuperPod大规模ICI的优势
- [字节 MegaScale](https://arxiv.org/abs/2402.15627)，12k GPU 并行训练。

### 多模态训练

#### VeOmni

> https://mp.weixin.qq.com/s/A1CdiEiSaGrh_aH_ggBINg
>
> **arXiv：**https://arxiv.org/pdf/2508.02317
>
> **GitHub：**https://github.com/ByteDance-Seed/VeOmni

* 以模型为中心的分布式训练
  * VeOmni 将模型定义与底层分布式训练代码解耦，使 FSDP、SP、EP 等分布式策略，可灵活组合应用于不同的模型组件（如编码器、MoE 层），无需修改模型代码。
  * 同时，VeOmni 提供轻量接口，支持新模态无缝集成，解决了现有框架因模型与并行逻辑耦合而导致的扩展性差、工程成本高等问题。
  * ![image-20250820184311361](./LLM-MLSys/image-20250820184311361.png)



### Ckpt

#### Intro

* safetensors
  * config.json
  * model.safetensors
  * tokenizer.model

![image-20251004232301701](./LLM-MLSys/image-20251004232301701.png)

![image-20251004232511080](./LLM-MLSys/image-20251004232511080.png)

* 细节：
  * 存储时是W，计算时W^T

#### ByteCheckpoint

* 字节Ckpt https://mp.weixin.qq.com/s/4pIAZqH01Ib_OGGGD9OWQg
  * ByteCheckpoint ，一个 PyTorch 原生，兼容多个训练框架，支持 Checkpoint 的高效读写和自动重新切分的大模型 Checkpointing 系统。

#### [阿里大模型创作平台 MuseAI 极速模型切换](https://mp.weixin.qq.com/s?__biz=Mzg4NTczNzg2OA==&mid=2247507136&idx=1&sn=4a3f589481aa8b9808e4e37cd13684d9&scene=21&poc_token=HHa65GijwfEt24fRL4yDooJWlGzE7F3NfBC3qFKb)

* 本文主要分析了平台由于频繁切换 Diffusion Pipeline 引起的用户体验与资源浪费问题，并从网络传输、内存管理、Host-to-Device、模型量化等方面着手优化。





## 通信优化 -> MLSys+RecSys.md

## 软硬协同

### 通用编程模型与专用加速的边界

> 来源：[梁军访谈](https://zhuanlan.zhihu.com/p/1939231664170579270)第一、三部分（2025-08，知乎转载）；作为产业经验与设计判断，不作为独立性能测试。

* **先稳定编程契约，再加入专用加速**：明确并行模型、指令语义、内存／互联与工具链的协作边界，再针对算子增加硬件能力。若先交付特化硬件，后来才发现通用性不足，架构返工会连带消耗已投入的软件资产。受访者以早期单核方案向并行模型演进、推理／训练软件版本合并说明这种代价。
* **开源 ISA 不等于成熟 AI 平台**：选择 RISC-V／RVV 提供指令集基础，并不直接提供高效 AI 计算核、扩展指令、互联、编译器、算子库或运行时；SIMT、向量路线都要处理通用性与专用加速的取舍。访谈对 PTX 演进的肯定是参考其维护编程通用性的思路，而不是证明另一 ISA 已兼容 CUDA。
* **性价比包含迁移与支持成本**：急于上线的客户更看重生态和交付确定性；负载与需求稳定后才更容易接受为降本迁移。报价、峰值算力之外，还要核算客户改造、精度回归、部署运维及厂商持续适配支持的成本。通用软件投入应服务可重复交付，避免被单一客户的局部最优长期锁住。
* **原生异构是产品假设，须用系统指标验证**：按 [AFD](#attention-ffn-disaggregation-afd) 分离状态与权重相关负载，可能打开不同的设备组合；接口迁移、通信和软件生态成本仍然存在，不因硬件形态改变就自动消失。

### [Trends in Deep Learning Hardware: Bill Dally (NVIDIA)](https://www.youtube.com/watch?v=kLiwvnr4L80)

### DeepSeek-V3 的硬件畅想

* the **SMs** primarily perform the following tasks for **all-to-all communication:** （ 20/132 SMs for H800）
  • Forwarding data between the IB (InfiniBand) and NVLink domain while aggregating IB
  traffic destined for multiple GPUs within the same node from a single GPU.
  • Transporting data between RDMA buffers (registered GPU memory regions) and in-
  put/output buffers.
  • Executing reduce operations for all-to-all combine.
  • Managing fine-grained memory layout during chunked data transferring to multiple
  experts across the IB and NVLink domain.
  * 期望用类似 NVIDIA SHARP Graham et al. (2016). 来做
  * aim for this hardware to unify the IB (scale-out) and NVLink
    (scale-up) networks from the perspective of the computation units
* ScaleUP和ScaleOut语义的融合是一个非常重要的工作, 准确的来说在ScaleOut使用RDMA就是一个错误, 并且想简单的在ScaleUP使用RDMA也是一个错误.
  * [《HotChip2024后记: 谈谈加速器互联及ScaleUP为什么不能用RDMA》](https://mp.weixin.qq.com/s?__biz=MzUxNzQ5MTExNw==&mid=2247492300&idx=1&sn=8a239883c831233e7e06659ec3425ea2&scene=21#wechat_redirect)

### Fire-Flyer AI-HPC: **A Cost-Effective** Software-Hardware Co-Design for Deep Learning

> https://blog.csdn.net/m0_59163425/article/details/143349082

* 使用了Pcle接口的A100芯片（便宜版本，而非更昂贵的NVIDIA DGX），比原来AI训练的专用芯片直接少了一半的成本。在10,000 GPU集群上，实现了DGX-A100 80%的性能，同时降低50%成本和40%能耗，证明了该设计的成本效益。
* 核心技术包括：
  * 自研**HFReduce 通信库**提升 AllReduce 效率，通过 CPU 异步处理减少 PCIe 带宽占用；
  * 优化**HaiScale 框架**支持数据、流水线、张量并行等多种并行策略；
  * 设计**两层 Fat-Tree 网络**整合计算与存储流量，通过 3FS 分布式文件系统实现 8TB/s 读取吞吐量；HAI 平台提供任务调度与故障恢复，保障大规模集群稳定性。
* HF Reduce
  * **异步梯度聚合**：通过 CPU 预处理梯度（D2H 传输 + 节点内 Reduce），再经 IB 网络跨节点 AllReduce，较 NCCL 提升 2-3 倍带宽利用率（图 7a）。
  * **NVLink 增强**：集成 NVLink 桥接后，跨区通信带宽突破 10GB/s（图 7b），支持张量并行高效计算。
  * ![image-20250502121007854](./LLM-MLSys/image-20250502121007854.png)
* **HaiScale 训练框架**：
  - 多并行策略
    - 数据并行（DDP）：异步 AllReduce 重叠计算通信，VGG16 训练时间较 PyTorch DDP 减半（图 8a）。
    - 流水线并行（PP）：通过节点内 GPU 分属不同 DP 组，减少网络拥塞，LLaMA-13B 训练并行效率达 91%（图 9a）。
  - **FSDP 优化**：内存管理更高效，GPT2-Medium 训练并行 scalability 达 95%（图 8b）。
* **3FS 分布式文件系统**：
  - **硬件配置**：180 节点 ×16 NVMe SSD，提供**8TB/s 读取吞吐量**与 20PiB 存储容量。
  - 技术亮点
    - 链式复制（CRAQ）保证数据一致性，请求 - 发送控制机制避免网络拥塞。
    - 集成 3FS-KV 支持键值存储，降低 LLM 服务成本一个数量级。
* **HAI 平台**：
  - **时间共享调度**：按节点粒度分配资源，利用率达 99%，支持任务断点续传。
  - **故障恢复**：Checkpoint Manager 每 5 分钟异步保存，仅丢失最新 5 分钟数据；Validator 工具周检硬件状态，提前识别 GPU Xid 错误（表 VI）。

### 协同优化

协同设计还需要共同定义问题：技术关系见[系统、算法、数据的共同演进](#系统算法数据的共同演进)，组织接口见[工单交付与研究协作](./非技术知识.md#研究协作工单交付与共同定义问题)。

#### 跨层诊断：重新检查共同假设与故障边界

> 来源：[《置身 AI 内》§1–2、§5](https://mp.weixin.qq.com/s/2WsGoQ9inC7Z7htCaSWGlw)。以下保留文章的诊断思路，并区分作者技术判断与已核对的官方资料；未复现训练或网络性能。

**局部修复之外，还需要有人检查共同假设。**记录异常、模型与数据版本、实际配置和复现条件，比较算法、执行、数据组织与通信的候选解释；小实验的结果再决定是改变底层实现、修改算法假设，还是扩大资源。归属部门不能提前决定解法。

还应检查“实际执行环境没有被改变”这一前提：项目 commit、库版本号、文件时间戳和一条全局 loss 都不足以证明完整性。对 rank 间差异或不可复现故障，保留实际依赖 digest、采样 / 更新配置、通信参与序列和退出原因；先核验不变量，再区分算法问题、基础设施故障与人为篡改，不能仅凭异常归因。具体案例与原理见[训练完整性](./Security-Privacy-Cryptography.md#训练完整性内部篡改与随机故障伪装)。

| 原文案例 | 可保留的诊断问题 | 核验边界 |
| --- | --- | --- |
| RL 训推不一致 | 即使权重相同，精度、kernel、batch 与执行路径也可能不同；异步采样还涉及旧策略。吞吐优化、数值对齐、重要性采样和路由回放各自解决什么误差？是否需要重新检查更新假设？ | 作者以《Score Centering Stabilizes Off-policy Reinforcement Learning》提出质疑；本次未读取该论文、复现方法或核对其公式，不据公众号推出 off-policy 已普遍解决失配，也不认定现有校正均可删除。 |
| RDMA 的历史约束 | 当前流量、规模与硬件改变后，旧的可靠传输和拥塞控制前提是否仍适用？跨 NIC、交换机与通信库增加补丁时，是否需要共同重审？ | RoCE 演化接近 iWARP 是作者判断，未核对具体实现、协议版本与性能；不能按类比认定两者只有 IP 协议号不同。 |
| 分布式 shuffle | 每个任务扫描全量数据时，扩容未必消除读取放大；改变分片、多轮 shuffle 与后续读取顺序是否更有效？ | [Anthropic 一手工程说明](https://www.anthropic.com/research/engineering-challenges-interpretability)支持这条实际改造轨迹；没有独立复现。 |

**“一卡一专家”不是独有的故障风险，也不是不常见或必然错误的部署方式。**[Megatron Core MoE 文档](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/features/moe.html)给出 Mixtral 8 专家、EP=8、TP=1 的配置例子。在无专家张量切分的简单均匀布局里，每个参与 rank 的专家数为专家总数除以 EP 大小；一 rank 多专家或一个专家再做张量切分，都是按容量、计算与通信条件取舍。

一张卡放多个专家不会产生容错副本；失去任一必要分片仍可能打断同步工作。固定专家数时，一卡一专家可能扩大 EP 参与范围，但实际故障域取决于通信组、训练框架与恢复策略，不能只看专家放置。[PyTorch Elastic 的故障语义](https://docs.pytorch.org/docs/main/elastic/run.html)说明，worker 失败可导致整个作业 worker group 停止并重启，影响范围可能超过一个 EP 组。DP 副本也不等于自动热备，恢复仍涉及状态、checkpoint 与进程组重建。

因此原文那句话适合提示同步依赖，不适合拿来区分“一卡一专家”和“一卡多专家”的容错优劣。布局评价要共同看显存、专家负载、token dispatch／combine、网络拓扑、故障损失与恢复时间；能力来自端到端训练，而不是某一层报表合格。

#### 阿里千问、腾讯 AI 的研发组织整合

> 来源：[晚点AI](https://mp.weixin.qq.com/s/gyEbK_UaUO3AeQvuhhRZ6g)
> 整理时间：2026-02-16

Google 卷土重来的一个关键——Co-design(协同设计)：从底层到上层（芯片、软件库、Infra、云平台、模型、应用）一路协同优化。

- 阿里："通云哥"战略组合（通义-阿里云-平头哥），千问团队从 25 年下半年开始招募自己的 Infra 人才
- 腾讯：AI 大模型新负责人姚顺雨提到 Co-design，已把 AI Infra 部门划到其管辖范围

#### DeepSeek 开源周
25 年年初的 DeepSeek 开源周（2 月 24 日-28 日），每一天放出一个 Infra 领域的开源成果，周六发布收官博客《DeepSeek-V3/R1 推理系统总结》。

#### 注意力机制改进：稀疏与线性
25 年做了 3 期和注意力机制改进相关的节目，涵盖稀疏注意力和线性注意力两个主流方向。

### 其它

MTP ~ [**Zen5的2-Ahead Branch Predictor**](https://chipsandcheese.com/p/zen-5s-2-ahead-branch-predictor-unit-how-30-year-old-idea-allows-for-new-tricks)

## Agent 系统优化

> https://zhuanlan.zhihu.com/p/1931375587781501201

- **算法层面优化方法：**
  - 文章提出 Local Attention 方法，即通过 LightTransfer、LoLCATs 等方法，将 Transformer 的全局注意力替换为局部或低秩机制，大幅降低复杂度至近线性，且性能损失极小；
  - 文章利用 Layer Collapse、SlimGPT 等结构化剪枝技术，删减冗余层、注意力头或通道，在无需大规模重训练的情况下压缩模型参数，并保持几乎相同的效果。
- **架构层面优化方法：**
  - 缩短输出长度（Output Length Reduction）
  - 语义缓存（Semantic Caching）
  - 量化（Quantization）
  - 预填充与解码分离（Prefill-Decode Separation）
  - 投机解码（Speculative Decoding）

![image-20251105175253591](./LLM-MLSys/image-20251105175253591.png)

**Workflow 级优化**：AFlow（ICLR 2025）将 workflow 优化重构为搜索问题，用 MCTS 自动搜索最优 workflow；AgentFlow（ICLR 2026）提出 Flow-GRPO，在系统回路中训练 planner，将最终 outcome reward 广播到每步决策。详见 [AI-Applied-Algorithms.md - Agent + Workflow](./AI-Applied-Algorithms.md)



## Vision Model 推理

* Swin：microsoft/swinv2-large-patch4-window12-192-22k
  * pytorch基础使用
  * 1*V100
    * Batch_size=4, qps=32： 显存瓶颈 24G/32G，150W/300W
    * Batch_size=8, qps=20： 显存瓶颈 26G/32G，115W/300W
    * Batch_size=2, qps=27： 显存瓶颈 30G/32G，W/300W
  * 注：qps已经考虑了batch_size

* Dinov2
  * Batch_size=4, qps=50: 显存 14G，120W



## 分布式 Agent

* [蚂蚁 Ray](https://mp.weixin.qq.com/s/TFxzMJyQVoffV4SpiTh9AQ?open_in_browser=true)

  * 解决的问题：agent的负载、形式多样，从POC到上线的gap
  * Ray-Agent （ragent）
    * 主要考虑点如下：①该框架需提供 Agent 的 API；②利用 Ray 实现从本地代码到支持异构资源的分布式代码的扩展；③在多 Agent 场景中，每个 Agent 都是一个分布式进程，我们需要一个框架来协调这些进程，即所谓的 environment；④要兼容不同的库，如 MetaGPT 和 AutoGen；⑤希望利用 Ray 的沙箱（sandbox）、批处理能力和跨源调度功能。

  * ![image-20250228002001015](./LLM-MLSys/image-20250228002001015.png)

  * ![image-20250228002616025](./LLM-MLSys/image-20250228002616025.png)

  * ![image-20250228003128059](./LLM-MLSys/image-20250228003128059.png)
  * ![image-20250228003143293](./LLM-MLSys/image-20250228003143293.png)

  * ![image-20250228005839274](./LLM-MLSys/image-20250228005839274.png)

  * ![image-20250228010735262](./LLM-MLSys/image-20250228010735262.png)
  * 未来期望：
    * Agent Mesh/Agent Protocol
    * 离在线一体架构：可以用 Ray Data pipeline 完成离线工作

## LLMOps

[Observability in LLMOps pipeline - Different Levels of Scale](https://www.newsletter.swirlai.com/p/observability-in-llmops-pipeline)
