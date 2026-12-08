## Algorithms-Potpourri

* [格林公式在面积并问题中的应用](https://trinkle23897.github.io/posts/calc-circle-area-union) --- by n+e

* [Three Optimization Tips for C](https://www.slideshare.net/andreialexandrescu1/three-optimization-tips-for-c-15708507)

  * You can't improve what you can't measure

  * Reduce strength

  * Minimize array writes


```c++
uint32_t digits10(uint64_t v) {
  if (v < P01) return 1;
  if (v < P02) return 2;
  if (v < P03) return 3;
  if (v < P12) {
    if (v < P08) {
      if (v < P06) {
        if (v < P04) return 4;
        return 5 + (v < P05);
      }
      return 7 + (v >= P07);
    }
    if (v < P10) {
      return 9 + (v >= P09);
    }
    return 11 + (v >= P11);
  }
  return 12 + digits10(v/P12);
}

unsigned u64ToAsciiTable(uint64_t value, char* dst) {
  static const char digits[201] =
    "0001020304050607080910111213141516171819"
    "2021222324252627282930313233343536373839"
    "4041424344454647484950515253545556575859"
    "6061626364656667686970717273747576777879"
    "8081828384858687888990919293949596979899"
  uint32_t const length = digits10(value);
  uint32_t next = length - 1;
  while (value >= 100) {
    auto const i = (value % 100) * 2;
    value /= 100;
    dst[next] = digits[i + 1];
    dst[next - 1] = digits[i];
    next -= 2;
  }
  if (value < 10) {
    dst[next] = '0' + uint32_t(value);
  } else {
    auto i = uint32_t(value) * 2;
    dst[next] = digits[i + 1];
    dst[next - 1] = digits[i];
  }
  return length;
}
```

### 计算复杂性：P 与 NP

P 与 NP 问的是：**凡是拿到候选答案后容易验证的问题，是否也都容易找到答案？** 它讨论输入规模增长时的计算量，不是计算机够不够快。截至 2026-11-21，问题仍未解决。[Clay Mathematics Institute：P vs NP](https://www.claymath.org/millennium/p-vs-np/)

#### 从“检查清单”到“找出清单”

给一组正整数和目标值 T，问是否能选出若干个数，使总和恰好等于 T。这是**子集和问题**：

- 拿到候选清单，加一遍就能检查。例如从 3、8、14、21 中选出 3、8、14，总和为 25。
- 从头找清单，朴素方法要尝试各种组合；n 个数共有 2 的 n 次方个子集。但“枚举很慢”不证明不存在更聪明的算法。

严格地说，P、NP 都是**判定问题**的集合，输出为“是 / 否”，例如“是否存在这样的清单”，而不是直接输出清单。

| 类别 | 含义 | 易混点 |
| --- | --- | --- |
| P | 存在确定性算法，在输入长度的多项式时间内判定答案 | P 的 P 是 Polynomial（多项式） |
| NP | 对“是”的实例，存在长度为输入规模多项式的证书，可在多项式时间内核验 | NP 是 Nondeterministic Polynomial time，不是“非多项式”或“所有难题” |
| NP 完全 | 属于 NP，且所有 NP 问题都能在多项式时间内归约到它 | 只要其中一个有多项式时间算法，就能证明 P＝NP；SAT、子集和是典型例子 |

能快速求解，自然可以快速核验，所以已知：

$$
P\subseteq NP
$$

未知的是这个包含关系是否严格。NP 只要求“是”的实例有短证书；没有找到解，不等于已经快速证明无解。[Stephen Cook：官方问题说明，定义与 NP 完全性](https://www.claymath.org/wp-content/uploads/2022/02/MPPc.pdf#page=84)

#### “快”是增长速度，不是秒数

设 n 是**输入编码的总长度**，包括数字占多少位。多项式时间允许平方、立方以及任意固定次数的增长；指数增长则可能在规模稍大时迅速失控。

但多项式也可能是：

$$
T(n)=n^{1000}
$$

它在理论上属于多项式时间，现实中仍可能无法使用；巨大常数也一样。因此证明 P＝NP，不保证立刻得到实用算法。反过来，P≠NP 也只意味着 NP 中存在最坏情况下无法用多项式时间解决的问题，不意味着所有实例都难，更不等于已经证明必须花指数时间。[Scott Aaronson：P ?= NP，§1.2.1–1.2.2、§5.1](https://www.scottaaronson.com/papers/pnp-kindle.pdf)

子集和的动态规划常写成 O(nT)，这里 n 表示数的个数。它对目标值 T 的**数值**是多项式，却未必对 T 的**位数**是多项式，所以属于伪多项式算法，不能据此证明 P＝NP。

#### 如果 P＝NP，究竟改变什么

所有 NP 判定问题都会有多项式时间算法，相应的短证书也能在多项式时间内找出。例如对 SAT（布尔可满足性），逐个尝试把变量固定为真或假，每次询问剩下的公式是否仍有解，就能重建一份满足赋值。许多具有合适编码和界限的排程、路线与离散优化问题会因此获得理论上的高效算法；若算法足够实用，影响会非常大。[Cook：判定到搜索的归约，印刷页 93](https://www.claymath.org/wp-content/uploads/2022/02/MPPc.pdf#page=90)

这仍不等于所有计算都变简单。某些任务要统计解的数量、生成巨大输出、维持高精度或模拟长时间演化；不能不加论证，就把它们都归入 NP 的“找一个短证书”问题。量子计算还有自身的复杂性问题，P 与 NP 的定义以经典计算为背景。[Aaronson：§2.2.1、§2.2.6、§5.5](https://www.scottaaronson.com/papers/pnp-kindle.pdf)

#### 为什么不能由此推出“我们几乎必在模拟中”

待核验的说法把两步连在了一起：

> “若 P = NP，海量组合优化与状态搜索的算力开销骤降”，高级文明便能以“极低的硬件代价”运行大量祖先模拟；当“虚拟宇宙”的数量远多于“物理母宇宙”，我们身处虚拟世界的几率就“趋近于100%”。

这段延伸没有提供出处，不能视为博斯特罗姆的原话或既有数学结论。它至少漏了三层前提：

1. **理论可解不等于硬件代价极低。** 多项式次数、常数、内存、精度、输出量、持续运行时间和能耗都还在。P≠NP 也没有直接证明量子多体演化、真实蛋白质折叠和社会预测必然都需要天文算力；它们涉及不同的问题定义与精度要求。
2. **模拟可行不等于大量模拟真的存在。** 还需假设文明能发展到相应阶段、模拟能产生意识，而且文明有意愿和资源运行足够多的模拟。博斯特罗姆的论证本身也不要求逐粒子精确模拟整个宇宙；他在 FAQ §6 明确讨论按观察需求保留细节的简化模拟。
3. **计数对象应是可比较的观察者或观察经历，而非宇宙个数。** 只有在选定参照类、接受相应典型性假设，并且模拟观察者占绝大多数时，数量优势才支持高概率判断；这不是 P＝NP 单独给出的结论。

博斯特罗姆的原始论证是三种可能**至少一种成立**：人类几乎不能进入后人类阶段；进入该阶段的文明几乎不运行大量祖先模拟；或者我们几乎肯定身处模拟。他并未据此断言第三种已经成立，也不愿给出貌似精确的概率。[作者 FAQ：§1–2、§6](https://simulation-argument.com/faq/)

更稳妥的表述是：**如果 P＝NP 且有实用算法，某些搜索与优化任务可能大幅提速；这或许降低某些模拟的部分成本，但既不能证明高保真意识模拟廉价可行，也不能确定我们身处模拟的概率。**

### 数据

在GPU里针对单精度和双精度就需要各自独立的计算单元, 一般在GPU里支持单精度运算的单精度ALU(算术逻辑单元)称之为FP32 core, 而把用作双精度运算的双精度ALU称之为DP unit或者FP64 core. 

- FP64: 用8个字节来表达一个数字, 1位符号, 11位指数, 52位小数，**有效位数为16位**. 常用于科学计算, 例如: 计算化学, 分子建模, 流体动力学
- FP32: 用4个字节来表达一个数字, 1位符号, 8位指数, 23位小数，**有效位数为7位**. 常用于多媒体和图形处理计算、深度学习、人工智能等领域
- FP16: 用2个字节来表达一个数字, 1位符号, 5位指数, 10位小数，**有效位数为3位**. 常用于精度更低的机器学习等



### 数据结构

#### Hash Table

* Open Hashing (Closed Addressing) v.s. Close Hashing (Open Addressing)
  * https://programming.guide/hash-tables-open-vs-closed-addressing.html
  * Open Hashing 的缺点：
    * 读放大
    * load key 有额外一次 memory read
    * rehash 时整个结构要重建
* [Hopscotch hashing](https://en.wikipedia.org/wiki/Hopscotch_hashing)
* Cuckoo Hashing: https://web.stanford.edu/class/archive/cs/cs166/cs166.1146/lectures/13/Small13.pdf
* GeoHash
* Key的均衡性
  * [MurmurHash](https://github.com/aappleby/smhasher/blob/master/src/MurmurHash3.cpp)
* HashTable实现中可用的设计：
  * per dim合并
    * 记录available indices提升分配速度
  
  * map只存indices，提升rehash速度
  

##### Hash Collision

https://preshing.com/20110504/hash-collision-probabilities/

* 存在冲突的概率：$$\frac{k^2}{2N}$$

![image-20251028140434370](./Algorithms-Potpourri/image-20251028140434370.png)

* 冲突次数的期望：近似为 $$\frac{k^2}{N}$$
  * 冲突率：近似为 $$\frac{k}{N}$$
  * 证明：1）利用二项分布；2）假设每个位置最多冲突一次




#### LRU cache

* [linked-list based LRU cache](https://krishankantsinghal.medium.com/my-first-blog-on-medium-583159139237)
  * hashmap的value存双向链表节点的指针
* array-list based LRU cache
  * hashmap的value存array-list的index
    * Array-list的value存pre-index + post-index + entry
  * e.g. Persia
* Python 3 工程实现（哨兵双向链表 LRU、惰性删除堆与 `bisect` 版本化快照查表）见 [python.md - 算法与有状态编码原语](./python.md#算法与有状态编码原语python-3)

#### Radix Tree

[radix tree (Linux 内核实现)](https://lwn.net/Articles/175432/)：压缩前缀树，维护 kv 查找

前缀树的结构：

* 一棵子树的所有子节点都有相同前缀的 key 值

* 只有叶子节点有对应的 value 值

* key的最大长度固定

当 key 有以下特性的时候压缩前缀树比 hashmap 更具优势：

* 当存储的 key 值本身就有很好的 hash 特性，但是又非常稀疏时。比如说网段，地址空间，可以不用设计复杂 hash 函数。每次插入查找没有hash 计算的开销。
* 大量的 key 有着相同的前缀时，相比于 hashmap 每个节点都要存储完整的 key 值，更具有空间复杂度优势。

应用：[Trie](https://en.wikipedia.org/wiki/Trie)

#### Pairing Heap

https://en.wikipedia.org/wiki/Pairing_heap

实现简单、均摊复杂度优越，用于实现优先队列

定义：一个配对堆要么是一个空堆，要么由一个根元素与一个可能为空的配对堆子树列表所组成。所有子树的根元素都大于该堆的根元素。

```python
type PairingTree[Elem] = Heap(elem: Elem, subheaps: List[PairingTree[Elem]])
type PairingHeap[Elem] = Empty | PairingTree[Elem]
```

操作：

* 合并：一个空堆与另一个堆合并将会返回另一个堆；否则将会返回一个新堆，其将两个堆的根元素中较小的元素当作新堆的根元素，并将较大的元素所在的堆合并到新堆的子堆中。

```C++
function merge(heap1, heap2: PairingHeap[Elem]) -> PairingHeap[Elem]
  if heap1 is Empty
    return heap2
  elsif heap2 is Empty
    return heap1
  elsif heap1.elem < heap2.elem
    return Heap(heap1.elem, heap2 :: heap1.subheaps)
  else
    return Heap(heap2.elem, heap1 :: heap2.subheaps)
```

* 插入：将一个仅有该元素的新堆与需要被插入的堆合并。

```c++
function insert(elem: Elem, heap: PairingHeap[Elem]) -> PairingHeap[Elem]
  return merge(Heap(elem, []), heap)
```

* 删除最小：根元素即为最小元素。删除根元素，然后合并子树，合并方法为从左到右两两合并，然后再从左向右顺序合并。

```c++
function delete-min(heap: PairingHeap[Elem]) -> PairingHeap[Elem]
  if heap is Empty
    error
  else
    merge-pairs(heap.subheaps)
    return elem: Elem
function merge-pairs(list: List[PairingTree[Elem]]) -> PairingHeap[Elem]
  if length(list) == 0
    return Empty
  elsif length(list) == 1
    return list[0]
  else
    return merge(merge(list[0], list[1]), merge-pairs(list[2..]))
```

#### BloomFilter

https://en.wikipedia.org/wiki/Bloom_filter

- **核心语义**：只回答「一定不在集合里（0 假阴性）」或「可能在集合里（可控假阳性）」。用长度为 $m$ 的位数组和 $k$ 个独立哈希函数表示 $n$ 个元素时，最优哈希个数 $k \approx \frac{m}{n}\ln 2$；每个元素约 **10 bits** 即可把假阳性率压到 **~1%**。
- **不支持直接删除**：多键共用同一 bit，清零会误伤其他键；需删除时换 **Counting Bloom Filter** 或 **Cuckoo Filter**。缓存穿透与 LSM-Tree 跳盘应用见 [缓存故障与 Bloom Filter](./Distributed-Systems.md#四种缓存故障怎样区分) 与 [LSM-Tree Bloom Filter](./Database.md#文件多了以后怎样少读怎样合并)。

#### HyperLogLog（HLL）：用 12 KB 估算亿级去重基数

HyperLogLog 解决的是**极低内存下估算海量数据流中「不同元素个数（Distinct Count / UV）」**的问题。例如 Redis 的 HLL 仅占 **12 KB** 固定内存，就能以 **0.81%** 标准相对误差估算百亿级去重基数，且支持多机/多时间窗口零重算合并。

##### 1. 第一性直觉：从「抛硬币猜次数」到「天然去重」

假设不停抛一枚均匀硬币，记录每一轮中**首个正面（`1`）出现的位置 $\rho$**（即连续前导反面 `0` 的个数 $+1$）：
- 出现 `1...`（0 个前导 0，即 $\rho = 1$）：概率 $1/2$，抛 1–2 次就常见；
- 出现 `0001...`（3 个前导 0，即 $\rho = 4$）：概率 $1/16$，大约抛十几次才会撞见一次；
- 出现 `000...0001...`（20 个前导 0，即 $\rho = 21$）：概率 $2^{-21} \approx 1 / 200\text{ 万}$。若观测到一次 $\rho = 21$，哪怕没记录总次数，也能推断大概率至少抛了**百万次量级**（约 $2^{M}$ 量级）。

**如何自动实现「去重」？靠确定性哈希函数。** 对每个输入元素计算均匀 64-bit 哈希 `h = hash(x)`，把这 64 位二进制当成一轮抛硬币结果。因为哈希是确定性的，**同一个老用户重复访问 1 亿次，算出的 64-bit 串完全相同**，不会增加新的随机试验、也不会改变最大 $\rho$；只有**从未出现过的新元素**，才相当于新抛了一轮独立硬币。

##### 2. 降方差两步法：分桶（$m$ 组独立实验）+ 调和平均

只用 1 个寄存器记录全局最大 $\rho$ 有两大硬伤：一是**单次撞大运方差极大**（只来 2 个元素但第 2 个刚好凑出 10 个前导 0，估计值直接飙到 $2^{10}=1024$）；二是结果只能是 2 的整数次幂，颗粒度太粗。HLL 用两招根治：

1. **切分哈希做 $m = 2^p$ 组并行分桶（Stochastic Averaging）**：
   以 Redis 默认参数 $p = 14$（总 64-bit 哈希）为例：
   - **前 14 bit**：作为桶号 $j \in [0, 16383]$，把全部不同元素均匀分流到 $m = 2^{14} = 16{,}384$ 个寄存器桶（若总基数为 $N$，每桶大约分到 $N/m$ 个不同元素）；
   - **剩余 50 bit**：数首个 `1` 的位置 $\rho \in [1, 51]$，更新该桶寄存器 $M[j] = \max(M[j],\, \rho)$。
   - **12 KB 怎么算出来的？** 剩余 50 bit 中 $\rho \le 51 < 64 = 2^6$，因此**每个桶只需 6 bit**；总内存 $= 16{,}384 \times 6\text{ bit} = 12{,}288\text{ Bytes} = \mathbf{12\text{ KB}}$。

2. **用调和平均（Harmonic Mean）压死单个极值桶**：
   每个桶 $j$ 给出的单桶基数粗估为 $X_j = 2^{M_j}$。若 4 个桶（每桶真实进了 ~4 个元素，总 $N=16$）里有 3 个桶正常 $M=2$（$X=4$），1 个桶撞大运 $M=10$（$X=1024$）：
   - **算术平均**求单桶均值：$(4+4+4+1024)/4 = 259 \implies$ 乘 4 桶估成 **1036**（被 1 个极值毁掉）；
   - **调和平均**（倒数的平均再取倒数）求单桶均值：
     $$\bar{X}_{\text{harm}} = \frac{m}{\sum_{j=1}^{m} 2^{-M_j}} = \frac{4}{\frac{1}{4}+\frac{1}{4}+\frac{1}{4}+\frac{1}{1024}} \approx \mathbf{5.33}$$
     因为极值 $1024$ 的倒数 $\approx 0.001$ 几乎不抬高分母，再乘桶数 $m=4$ 估出 **21.3**，极端噪声被彻底压平。

##### 3. 核心公式中 $m^2$ 与 $\alpha_m$ 的来源

单桶调和平均为 $\frac{m}{\sum_{j=1}^m 2^{-M_j}}$，一共 $m$ 个桶，乘以 $m$ 即得到总基数粗估 $\frac{m^2}{\sum_{j=1}^m 2^{-M_j}}$（**这就是 $m^2$ 的来历**）。由于调和平均存在固定的渐近乘性偏高（约 $1/0.7213$ 倍），乘上理论无偏修正系数 $\alpha_m$（当 $m \ge 128$ 时 $\alpha_m = \frac{0.7213}{1 + 1.079/m} \approx 0.7213$）即得 HLL 核心公式：

$$\hat{E} = \alpha_m \cdot m^2 \cdot \left(\sum_{j=1}^{m} 2^{-M_j}\right)^{-1},\qquad \sigma \approx \frac{1.04}{\sqrt{m}}$$

*(命名由来：前代 **LogLog** 用几何平均，标准相对误差 $\approx 1.30/\sqrt{m}$；改用调和平均压到 $1.04/\sqrt{m}$ 后命名为 **HyperLogLog**。代入 $m=16{,}384$ 得 $\sigma \approx 1.04 / 128 \approx \mathbf{0.81\%}$。)*

##### 4. 小基数修正、分布式合并与使用边界

- **小基数修正（Linear Counting）**：当真实元素很少（如 $N = 50$，而 $m = 16{,}384$）时，绝大多数桶为空（$M_j=0 \implies 2^0=1$），原式会严重高估为 $\approx 0.7213\,m \approx 11{,}818$。因此当 $\hat{E} \le 2.5m$ 且存在空桶数 $V > 0$ 时，自动切换为「球落空箱子」模型：
  $$\hat{E}_{\text{small}} = m \ln\!\left(\frac{m}{V}\right)$$
  （$N=50$ 时 $V \approx 16{,}334$，算出 $16384\ln(16384/16334) \approx 50.08$，几乎无误差；大基数逼近 32-bit 哈希上限时同理有哈希碰撞修正，使用 64-bit 哈希如 HLL++ 则在 $10^{12}$ 级以下基本无需大基数修正。）
- **分布式 / 跨时间窗口无损合并**：两个同参数 HLL（如两台机器日志、或周一到周日 7 天的 UV）合并时，只需逐桶取最大值：
  $$M_{A \cup B}[j] = \max\bigl(M_A[j],\, M_B[j]\bigr)$$
  因为并集落入桶 $j$ 的最大首个 `1` 位置严格等于两边最大值的较大者——**天然跨分片去重、误差不叠加、满足交换律与结合律**。
- **三个不能用 HLL 的边界**：① 不能判断“某元素是否存在”（用 [BloomFilter](#bloomfilter)）；② 不支持删除单个元素（只保留了 `max`）；③ 不适合直接算**小交集基数**（套容斥 $|A\cap B| = |A|+|B|-|A\cup B|$ 时，并集上的 0.8% 误差足以淹没很小的交集）。

#### Space-Saving 与 Misra–Gries：固定槽位的确定性重象追踪

在单遍流式处理中寻找高频重象（Heavy Hitters / Top-K），相比依赖随机哈希的 Count-Min Sketch，**Misra–Gries** 和 **Space-Saving** 属于**确定性计数器家族（Counter-based）**：直接保存候选 Key 本身（无需额外维护外部堆），并给出严格的数学误差上下界。

##### 1. Space-Saving 核心规则与不变量证明

维护最多 $m$ 个槽位，每个槽位存三元组 `(key, count, err)`：
1. **命中**：新来 `x` 已在表中 → `x.count += 1`（`err` 不变）。
2. **未满**：`x` 不在表中且当前槽位数 $< m$ → 直接插入 `(x, count=1, err=0)`。
3. **表满替换（最核心设计）**：`x` 不在表中且表满 → 找出当前 `count` 最小的槽位 `min_key`（计数为 `min_count`），将其替换为：
   $$\text{key} \leftarrow x,\qquad \text{count} \leftarrow \text{min\_count} + 1,\qquad \text{err} \leftarrow \text{min\_count}$$

**为什么新键不设成 `count = 1`，而要继承 `min_count + 1` 并记 `err = min_count`？**
- 若设成 `1`，新来的突发重象立刻就是全表最小，下一条噪声一来就把它踢出门外（冷启动饿死），且丢失了它此前可能出现过的次数；
- 继承 `min_count + 1` 的含义是做**最坏情况上界假设**：`x` 刚才不在表里，它历史上偷跑的次数**至多**为 `min_count`（记作最大可能高估量 `err = min_count`），加上刚到的这次，总频次上界就是 `min_count + 1`。

由此对表内每一个元素恒成立两条铁律：
1. **精确区间不变量**：
   $$\underbrace{\text{count} - \text{err}}_{\text{在表内亲眼见到的实打实下界}} \;\le\; \text{true\_count}(x) \;\le\; \underbrace{\text{count}}_{\text{永不低估的上界}}$$
2. **全表总和守恒与重象必留定理**：每来 1 个元素，全表所有 $m$ 个槽位的 `count` 总和恰好 $+1$，故 $\sum_{i=1}^m \text{count}_i = N$，因此最小槽位必满足 $\text{min\_count} \le \lfloor N / m \rfloor$。任何表内元素的误差均有硬上界 $\text{err} \le \lfloor N / m \rfloor$；且**任何真实频次 $> N/m$ 的重象 100% 必留在表中**（因为它在表内时 $\text{count} \ge \text{true\_count} > N/m \ge \text{min\_count}$，绝不可能成为最小值被踢掉）。
3. **Guaranteed Top-K 判定**：若排序后第 $K$ 名的下界 $\text{count}_K - \text{err}_K$ 严格大于第 $K+1$ 名的上界 $\text{count}_{K+1}$，则前 $K$ 名成员在数学上已 100% 锁定无误。

##### 2. 三槽位（$m=3$）手推算例

输入流（$N = 8$）：`A, B, C, A, D, A, E, D`（真实频次：`A:3, D:2, B:1, C:1, E:1`）：

| 步数 | 输入 | 动作 | 3 个槽位 `(key: count, err)` | 区间核验 `[count-err, count]` |
| --- | --- | --- | --- | --- |
| 1–3 | `A, B, C` | 未满直接插入 | `(A:1, 0), (B:1, 0), (C:1, 0)` | 全精确 |
| 4 | `A` | 命中 `A.count += 1` | `(A:2, 0), (B:1, 0), (C:1, 0)` | 全精确 |
| 5 | `D` | 表满踢最小 `C(1)` → `D(2, err=1)` | `(A:2, 0), (D:2, 1), (B:1, 0)` | `D`: `[1, 2]`（真 1）✓ |
| 6 | `A` | 命中 `A.count += 1` | `(A:3, 0), (D:2, 1), (B:1, 0)` | `A`: `[3, 3]`（真 3）✓ |
| 7 | `E` | 表满踢最小 `B(1)` → `E(2, err=1)` | `(A:3, 0), (D:2, 1), (E:2, 1)` | `E`: `[1, 2]`（真 1）✓ |
| 8 | `D` | 命中 `D.count += 1`（`err` 不变） | `(A:3, 0), (D:3, 1), (E:2, 1)` | `D`: `[2, 3]`（真 2）✓ |

可见头部热词 `A` 从头到尾 `err = 0`（精确无损），所有替换噪声全被尾部最小槽位吸收。

##### 3. $O(1)$ 实现（Stream-Summary）、算法对比与分布式合并

- **Stream-Summary 实现（同构于 LFU Cache 的 $O(1)$ 结构）**：不用 $O(\log m)$ 二叉堆，而是维护一条**按 `count` 升序排列的频次桶双向链表**（每个桶挂当前计数相同的所有元素）+ 一张 `key -> node` 哈希表。命中 `count += 1` 时把节点从 `Bucket(c)` 摘下移入紧邻后继 `Bucket(c+1)`；表满踢最小时直接从链表**头桶**摘一个节点改名并移入 `Bucket(min_c + 1)`——**查询、更新、替换全部严格 $O(1)$**。
- **为什么在 Zipf 重尾分布下精度显著优于 Misra–Gries 与 CMS？**
  - **对比 Misra–Gries**：MG 表满时对**全表所有槽位同时 `-1`**（只低估不高于真值，$f(x) - N/k \le \hat{f}(x) \le f(x)$），每次噪声都会伤及头部热词的计数；Space-Saving **只牺牲尾部最小槽位**，头部热词计数几乎零失真。
  - **对比 Count-Min Sketch（CMS）**：CMS 把全流海量一次性长尾全哈希折叠进固定数组，头部热词必须替同桶碰撞的成千上万长尾噪声买单；Space-Saving 在 Zipf 分布下头部槽位稳稳锁死热词，仅尾部少数槽位高频轮换吞掉长尾，实测精度远高于同内存 CMS。
- **分布式合并（Mergeable）**：两个 Space-Saving 摘要 $S_1, S_2$ 合并时，交集键的 `count` 与 `err` 分别相加；仅出现在一侧（如 $S_1$）的键加上另一侧的最小误差上界（`count += min_2, err += min_2`），最后按 `count` 保留前 $m$ 个槽位即可继续保持区间不变量。

### 数据处理

#### TopK

* std是对topK的近似

```python
 def get_topk_amax(tensor, percentile):
      tensor = tf.abs(tensor)
      tensor = tf.reshape(tensor, [-1])
      tensor_size = tf.cast(tf.size(tensor), tf.float32)
      k = tf.math.maximum(1, tf.cast(tf.math.ceil(tensor_size * (1-percentile)), tf.int32))
      topk, _ = tf.math.top_k(tensor, k=k)
      target_amax = topk[-1]
      return target_amax

  def get_std_amax(tensor, std_scale):
      return tf.abs(tf.reduce_mean(tensor)) + std_scale * tf.math.reduce_std(tensor)      

  def get_max_amax(tensor):
      return tf.reduce_max(tf.abs(tensor))
```

#### 内存受限下的海量日志流统计：外存精确分治 vs 单遍概率草图

典型约束：单机 **4GB RAM** 处理 **1TB 日志流**（约 100 亿条记录）。直接建全局 HashMap 会因唯一 Key 膨胀与对象头开销（1 亿唯一 Key 即可吃掉 10–30GB）瞬间 OOM。架构设计必须先算清 **内存预算、磁盘 I/O 带宽账与误差容忍度**，再在「两遍外存精确分治」与「单遍有界误差草图」之间做取舍。

> **第一性本质**：无论是哈希分桶还是外部归并排序，核心都是在受限内存里**通过外存重排制造数据局部性（Locality）**，让分散在 1TB 各处的相同 Key 聚拢碰头后在局部窗口内一次结算，同时用写缓冲合并刷盘与大块顺序读保证磁盘 I/O 局部性。哈希分桶靠的是**空间聚拢**（同 Key 进同一文件），外部归并排序靠的是**顺序聚拢**（同 Key 在有序流中紧邻）。

##### 1. 精确方案：哈希分桶分治（Hash Aggregate） vs 外部归并排序（Sort Aggregate）

**方案 A：两遍哈希分桶 + 局部预聚合 + 小顶堆（精确 Top-K 频次首选）**

![4GB RAM 处理 1TB 日志的两遍哈希分桶并行分流与串行计数图](./Algorithms-Potpourri/hash-partition-two-pass.svg)

关键心智模型：**Pass 1 是「同时开着 2048 个小水龙头往磁盘分流」，Pass 2 是「严格串行，内存里每次只活 1 个桶」**——两个阶段对 4GB 内存的切分方式完全不同：

1. **内存与 FD 预算**：4GB RAM 须预留 ~1GB 给 OS Page Cache 与运行时，可用工作内存约 2.5–3GB。按目标每桶原始体量 256–512MB 切分 $M = 2048$（或 $1024$）个分区文件；注意提前调高文件描述符上限 `ulimit -n`（$> M + 256$），并为每桶分配固定写缓冲（如 512KB，2048 桶合计 1GB）凑满再顺序刷盘，避免每条日志都触发随机小 I/O。
2. **Pass 1（流式分片 + Map-side 局部预聚合）**：流式读取 1TB 日志，对每条记录用 `bucket = hash1(key) % M` 决定去向——**核心不变量：相同 Key 必然落入同一桶**。
   - **区分两种热点倾斜（Skew）**：
     - **单 Key 超级热点**（例如单个爬虫 IP 重复占了 200GB）：**换哈希盐二次切分完全无效**（同一个 Key 怎么哈希都在同一桶）！正确解法是在内存攒一批（如 1GB）做 **Local Combiner 预聚合**，写盘时落紧凑的 `(key, partial_count)` 对，直接把 200GB 重复写入压成几 KB；而且 Pass 2 读桶也是流式累加 `dict[key] += partial_count`，决定内存是否溢出的不是**桶文件大小**，而是**桶内唯一 Key 数（Cardinality）**。
     - **哈希碰撞/桶内唯一 Key 过多**（某桶唯一 Key 数仍撑爆 2.5GB 内存）：对该溢出桶换**新哈希盐（`hash(salt2, key) % M2`）**递归再切即可。
3. **Pass 2（严格串行逐桶精确计数 + 容量 $K$ 最小堆）**：因为相同 Key 已全部聚在同一分区、各桶之间零交集，所以 `for i in 0..M-1` 严格串行——每次只流式读入 **1 个分区文件**建 `dict[key] -> total_count`（独享 ~1.5–2.5GB），遍历更新全局容量为 $K$ 的**小顶堆（`heapq`）**（仅当 `count > heap[0][0]` 时 `heapreplace`，时间 $O(U \log K)$），算完立刻 `del dict` 释放内存给下一桶复用。
   - **堆空间 $O(K)$ 在 4GB RAM 下何时够用、超大 $K$ 如何兜底？**
     - 单条 `(count, key)` 在 C++/Rust 约占 60–80B、Python 约 150–200B：$K \le 10^4$ 仅占几十 KB–2MB；$K = 10^6$ 仅占 70–180MB，在 4GB 下依然轻松够用；
     - 若极端场景要求 $K = 5\times 10^7 \sim 10^8$（堆自己需要 3–20GB 必 OOM），则**取消内存全局 $O(K)$ 堆**：Pass 2 逐桶精确聚合后直接在桶内按 `count` **降序排序落盘**（`sorted_freq_i`），Pass 3 对这 $M$ 个按频次降序的文件做 **$M$ 路外部归并**（归并大顶堆容量只需 $M = 2048$，仅几百 KB！），流式吐出前 $K$ 条写盘，内存与 $K$ 彻底解耦。
4. **I/O 成本账与断点续跑**：总计约 **3TB 顺序 I/O**（读原始 1TB + 写中间分区 $\le 1\text{TB}$ + 再读分区 $\le 1\text{TB}$；开启 Local Combiner 后后两项在 Zipf 分布下大幅缩小），在 2–3 GB/s NVMe 上约 15–20 分钟，普通 SATA/云盘（300 MB/s）约 2–3 小时。Pass 1 按偏移量分段原子重命名（`.tmp → .part`）、Pass 2 每完结一桶写局部 Top-K checkpoint，崩溃时无需重扫 1TB。

**方案 B：外部归并排序（External Merge Sort / Sort Aggregate）**

- **为什么要先按 Key 排序？** 一旦所有记录按 Key 字典序排好队，全 1TB 里相同的 Key 必然紧紧相邻；扫过有序流时**完全不需要任何 HashMap**，仅靠两个标量变量 `cur_key, cur_sum`（$O(1)$ 内存）即可精确汇总完每个 Key 的总频次。
- **两阶段流程（以 3 个有序 Run 为例）**：
  - **Pass 1（分块排序写 Run）**：每次读入 2GB 进内存按 Key 字典序排序并顺手合并块内重复键，写成 1 个有序 Run 文件（每次只顺序写 1 个文件，1TB 约产 500 个 Run），如：
    - `run_0`: `("apple", 3) → ("cat", 2) → ("dog", 5)`
    - `run_1`: `("apple", 4) → ("banana", 9) → ("dog", 1)`
    - `run_2`: `("banana", 2) → ("cat", 6)`
  - **Pass 2（500 路归并 + $O(1)$ 流式累加）**：同时打开 500 个 Run（每路配 ~3MB 顺序读缓冲共 1.5GB），用容量 500 的**归并小顶堆 / 败者树（Loser Tree，每次补入只沿父链向上比一次，比普通二叉堆省约一半比较次数）**按 Key 字典序持续弹出全局最小键：先弹出 `("apple", 3)` 与 `("apple", 4)` 累加到 `cur_sum = 7`；一弹到 `("banana", 2)` 发现 Key 切换，说明后续绝不可能再出现 `"apple"`，立刻将 `("apple", 7)` 送入全局 Top-K 小顶堆并重置 `cur_key = "banana"`。

**方案 A（Hash Aggregate）vs 方案 B（Sort Aggregate）核心区别**（这也是 PostgreSQL / Spark / Flink 同时实现两种算子且 Hash 溢出自动回退 Sort 的根本原因）：

| 对比维度 | 方案 A：哈希分桶（Hash Aggregate） | 方案 B：外部归并排序（Sort Aggregate） |
| --- | --- | --- |
| **让同 Key 碰头的方式** | **空间聚拢**：`hash(key) % M` 扔进同一分区文件 | **顺序聚拢**：按 Key 字典序排队，同 Key 必然相邻 |
| **Pass 1 写盘形态** | 同时打开 $M=2048$ 个写缓冲（需调高 `ulimit -n`） | 每次只顺序写 **1 个** Run 文件（磁盘最友好） |
| **Pass 2 内存核心结构** | 逐桶串行建**单桶完整 HashMap（1.5–2.5GB）** | **零 HashMap！** 仅 500 路读缓冲 + 败者树 + 2 个累加变量 |
| **抗倾斜与 OOM 确定性** | 怕单桶唯一 Key 过多溢出（需二次换盐递归切） | **100% 天然免疫一切倾斜与碰撞，内存上界完全确定** |
| **CPU 计算开销** | **更低**：仅哈希 $O(N)$，无排序 | **较高**：块内排序 $O(n\log n)$ + 归并比较 $O(N\log M)$ |
| **额外能力** | 仅适合无序聚合 / Top-K | 顺手产出**全局有序流**，直接支撑精确分位数 / `ORDER BY` / Sort-Merge Join |

##### 2. 在线单遍近似方案（KB–MB 级固定内存、单遍扫描、支持无限流与分布式可合并）

当业务允许可控误差（或面对无界实时日志流无法回扫两遍）时，按统计目标选用三类经典草图/重象算法：

1. **基数估计（去重计数 / UV）：HyperLogLog（HLL）**
   - 用前 $p$ 位分 $m = 2^p$ 个桶、每桶 6 bit 记剩余位最大首个 `1` 位置 $M_j$，对 $2^{M_j}$ 取调和平均压制极值噪声；取 $p=14 \implies m=16{,}384$ 桶仅占 **12 KB**（Redis 默认），标准相对误差 **0.81%**，多机合并逐桶取 $\max(M_A[j], M_B[j])$。完整抛硬币直觉、$m^2/\alpha_m$ 推导、4 桶调和平均算例与 Linear Counting 小基数修正见专题 [HyperLogLog（HLL）](#hyperlogloghll用-12-kb-估算亿级去重基数)。

2. **点频次估算与重象：Count-Min Sketch（CMS）+ 小顶堆**
   - **原理**：维护一个 $d$ 行 × $w$ 列的二维计数矩阵 $C$ 与 $d$ 个两两独立哈希函数 $h_1 \dots h_d$。更新时对每行 $C[i][h_i(x)] \mathrel{+}= 1$；查询时取各行**最小值** $\hat{f}(x) = \min_{i=1..d} C[i][h_i(x)]$。
   - **单边误差上界（只高估、绝不低估）**：哈希碰撞只会让桶值偏大，因此恒有 $f(x) \le \hat{f}(x)$。令宽度 $w = \lceil e / \varepsilon \rceil$、行数 $d = \lceil \ln(1/\delta) \rceil$，则对任意元素以至少 $1-\delta$ 概率满足：
     $$f(x) \le \hat{f}(x) \le f(x) + \varepsilon N$$
     例如 $\varepsilon = 10^{-3},\ \delta = 10^{-2} \implies w = 2719,\ d = 5$，总内存仅 `5 × 2719 × 4B ≈ 54 KB`！
   - **为何必须配小顶堆**：CMS **不存储 Key 本身**，不能直接枚举“谁最热”；算 Top-K 时需边更新 CMS、边用容量 $K$ 的小顶堆（或哈希+堆）维护当前估测频次最高的 $K$ 个 Key。进阶可用 **Conservative Update**（更新时只对当前最小值对应的行 `+1`）大幅压低高估噪声；分布式合并只需同维度矩阵逐元素相加。
   - **短板**：若分布非常均匀（非 Zipf 重尾），每个真实频次都很小，$\varepsilon N$ 的绝对误差可能淹没真实 Top-K；此时须调大 $w$ 或退回外存精确分治。

3. **确定性重象追踪：Misra–Gries 与 Space-Saving**
   - **Misra–Gries**（Boyer–Moore 多数投票的 $k$ 路推广）维护 $k-1$ 个槽位，表满时全表同时 `-1` 并删归零项，**只低估、绝不高估**（$f(x) - N/k \le \hat{f}(x) \le f(x)$），占比 $> 1/k$ 的重象必留表内。
   - **Space-Saving** 维护 $m$ 个槽位，表满只替换最小槽位为 `(x, min_count + 1, err = min_count)`，天然给出精确区间 `count - err <= true_count <= count`，配合 Stream-Summary（同构于 $O(1)$ LFU 频次桶链表）实现严格 $O(1)$ 更新，Zipf 分布下精度远超 CMS 与 Misra–Gries。完整证明、3 槽位手推表与分布式合并见专题 [Space-Saving 与 Misra–Gries](#space-saving-与-misragries固定槽位的确定性重象追踪)。

##### 3. 工程选型全景对照

| 任务与方案 | 扫描遍数与 I/O | 内存占用 | 误差方向与保证 | 抗倾斜与分布式可合并性 | 典型适用场景 |
| --- | --- | --- | --- | --- | --- |
| **哈希分桶 + Combiner + 小顶堆** | 2 遍（~3TB 顺序 I/O） | 2–3 GB（按桶复用） | **100% 精确** | Combiner 扛单 Key 热点，换盐扛多 Key 碰撞 | 计费、审计、离线报表、均匀分布精确 Top-K |
| **外部归并排序（K-Way Merge）** | 2 遍（~3TB + 排序 CPU） | 2–3 GB | **100% 精确** | 天然免疫哈希倾斜，支持全局有序输出 | 精确分位数、去重排序、Join |
| **HyperLogLog（HLL）** | **1 遍（1TB 顺序读）** | **~12 KB** | 相对标准误 ~0.81% | 天然可合并（逐桶 `max`） | UV 去重计数、SQL `APPROX_COUNT_DISTINCT` |
| **Count-Min Sketch + 小顶堆** | **1 遍** | **几十 KB–数 MB** | **只高估**，$+\varepsilon N$（概率 $1-\delta$） | 天然可合并（矩阵相加）；怕均匀无重尾分布 | 实时监控热 Key 探测、DDoS/频次点查 |
| **Misra–Gries / Space-Saving** | **1 遍** | **$O(k)$ / $O(m)$ 槽位** | MG 只低估 $-N/k$；SS 给精确上下界 | 支持归并（带误差上界合并）；Zipf 分布极准 | 单遍流式 Heavy Hitters / 在线 Top-K |





### 图算法

* Dijkstras's 算法：图的最短路径
  * 分层cluster的思想，超越dijkstras https://www.quantamagazine.org/new-method-is-the-fastest-way-to-find-the-best-routes-20250806/

* 社区发现 Louvain算法 https://zhuanlan.zhihu.com/p/558706129
