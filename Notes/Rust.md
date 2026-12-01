# Rust

## 阅读地图

1. “代码组织”区分 workspace、package、crate 与 module，解释 `crate::`、`mod`、`use` 和可见性边界。
2. “类型系统、结构体与反序列化”建立 `struct`、enum、字符串、派生宏、Serde wire 状态与 JSON Schema 构造的基础。
3. “表达式、模式匹配与闭包”解决 `Result`、`match`、`=>`、`self` 和 `|x|` 等常见语法。
4. “源码阅读方法与综合例题”练习先读签名，再追踪值的状态与控制流。
5. “所有权、借用与生命周期”解释 `&self`、`'a`、clone、`Arc`、`Mutex`、`Send` 和 `Sync`。
6. “异步 Rust”解释 `.await?`、Future 状态机、`BoxFuture`、Tokio、task-local 和 fire-and-forget。
7. “错误处理、Option 与重试”集中整理 `Result::map`、`?`、fallback、`Option::take/filter/transpose/flatten` 和 typed retry。
8. “Trait、多态与领域类型”说明 enum、newtype、`From`、泛型、`dyn Trait`、boxed Future、supertrait 组合角色和 trait 转发实现。
9. “Runtime 工程模式与验证”把语言机制放回 SQLx / SQLite、保存点与 Undo Log、shallow/deep merge、Actor、event replay、双写与测试。

## 代码组织：crate、package 与 module

来源：[Rust Book：Packages and Crates](https://doc.rust-lang.org/book/ch07-01-packages-and-crates.html)、[模块速查](https://doc.rust-lang.org/book/ch07-02-defining-modules-to-control-scope-and-privacy.html#modules-cheat-sheet)、[Cargo Targets](https://doc.rust-lang.org/cargo/reference/cargo-targets.html)、[Workspaces](https://doc.rust-lang.org/cargo/reference/workspaces.html)。

**crate 是 Rust 的编译单元，由一个 crate root 源文件及其模块树组成；一个 crate 可以跨多个 `.rs` 文件。**日常说“用了某个 crate”通常指使用某个库，但 crate 也可以编译为可执行程序。

| 层次 | 管什么 | 识别方式 |
| --- | --- | --- |
| workspace | 一起管理一组 package，共享 `Cargo.lock` 与默认构建目录 | 根 `Cargo.toml` 的 `[workspace]`；可以不含 `[package]` |
| package | Cargo 的构建、版本与发布组织单位，包含一个或多个 crate | `Cargo.toml` 中的 `[package]`、依赖和 targets |
| crate | 编译与跨 crate API 边界 | library crate 提供可复用功能；binary crate 生成可执行程序，通常以 `main` 为入口 |
| module | crate 内部的命名空间与可见性组织 | `mod` 声明，可内联或分文件；不独立成为 crate |

一个 package 至少包含一个库或可执行 crate，**最多一个 library target，可以有多个 binary targets**。默认布局如下；路径也可由 `[lib]`、`[[bin]]` 配置：

```text
demo-app/                ← 一个 package，下面有两个 crate
├── Cargo.toml
└── src/
    ├── lib.rs           ← library crate root，默认库名 demo_app
    ├── math.rs          ← lib.rs 声明的模块，属于这个库 crate
    └── main.rs          ← binary crate root，默认可执行文件名 demo-app
```

最小调用关系（以下分属三个文件）：

```rust
// src/lib.rs
pub mod math;

// src/math.rs
pub fn add(a: i32, b: i32) -> i32 { a + b }

// src/main.rs
use demo_app::math::add;
fn main() { println!("{}", add(1, 2)); }
```

- **`crate::` 指当前 crate 的根**：库内可写 `crate::math::add`；在这里的 `main.rs` 中，`crate::` 指 binary 的根，访问库须用 `demo_app::math::add`。同属一个 package 不等于同一个 crate；库名默认把 package 名中的 `-` 换成 `_`。
- `mod math;` 声明模块并让编译器寻找其代码；`use` 只是把已有路径引入当前作用域，不负责下载依赖。第三方依赖先写入 `[dependencies]` 或用 `cargo add` 添加，再通过库名引用。
- `pub` 允许外部访问，但路径上的可见性也要满足，或通过 `pub use` 重导出；[`pub(crate)`](https://doc.rust-lang.org/reference/visibility-and-privacy.html#vis.scoped)只对当前 crate 开放，因此库里的 `pub(crate)` 项也不能由同 package 的 binary 访问。
- `cargo new demo-app --lib` 创建带库的 package；新增 `src/main.rs` 即可同时提供 CLI。`src/bin/tool.rs` 可再定义一个 binary，用 `cargo run --bin tool` 选择；`cargo check --workspace` 检查工作区成员。

## 类型系统、结构体与反序列化

### 派生与宏

#### `derive` 属性

```rust
use serde::Deserialize;

#[derive(Deserialize)]
struct TaskConfig {
    initial_items: Vec<String>,
    positive_actions: Vec<String>,
    neg_num: usize,
    start_num: usize,
    max_item_num: usize,
    seed: u64,
}
```

`#[derive(Deserialize)]` 是 Rust 的派生宏属性。它让编译器为 `TaskConfig` 自动生成 `Deserialize` trait 的实现，从而可以把 JSON、YAML、TOML 等外部配置反序列化成 Rust 结构体。

这通常需要引入 `serde`：

```rust
use serde::Deserialize;
```

以及在 `Cargo.toml` 中启用 derive：

```toml
[dependencies]
serde = { version = "1", features = ["derive"] }
```

#### 名称后的 `!`：调用宏

> 来源：[Rust Book：Macros](https://doc.rust-lang.org/book/ch19-06-macros.html)、[Rust Reference：Macro invocation](https://doc.rust-lang.org/reference/macros.html)。

在名称后出现 `!`，表示调用 **macro（宏）**。宏在编译期接收 Rust token，并展开成新的 Rust 代码。

| 写法 | 含义 |
|---|---|
| `foo()` | 调用函数 |
| `foo!()` / `foo![]` / `foo!{}` | 调用宏 |
| `!condition` | 对值执行逻辑或位取反 |

常见例子：

```rust
println!("id={id}");              // 格式化并打印
let xs = vec![1, 2, 3];           // 生成 Vec 构造代码
let (a, b) = tokio::join!(fa, fb); // 生成并发 poll 多个 Future 的代码
```

函数接收预先定义好的参数类型和数量；宏可以接收可变数量、不同类型甚至更接近语法片段的输入，再生成对应代码。因此 `println!` 能处理不同格式参数，`join!` 能组合数量与类型不同的 Future。

Rust 还有不带调用 `!` 的 derive / attribute 宏：

```rust
#[derive(Deserialize)] // derive macro
#[tokio::main]         // attribute macro
```

一句话：**`!` 出现在名称后表示宏调用；它不表示异步、并发或“强制执行”。**

### `struct` 结构体

`struct` 用来定义一组具名字段：

```rust
struct TaskConfig {
    field_name: FieldType,
}
```

字段写法是：

```rust
字段名: 类型,
```

Rust 里字段末尾通常保留逗号，即使是最后一个字段也可以保留。这样后续新增字段时 diff 更干净。

### Rust 类型很多，但没有 `class`

> 参考：[Rust Book：Data Types](https://doc.rust-lang.org/book/ch03-02-data-types.html)、[Method Syntax](https://doc.rust-lang.org/book/ch05-03-method-syntax.html)、[Traits](https://doc.rust-lang.org/book/ch10-02-traits.html)。

Rust 是静态强类型语言：每个值和表达式都有确定类型。只是局部变量经常由编译器推断，所以类型没有总被写出来：

```rust
let count = 3;          // 编译器根据上下文推断整数类型
let count: u32 = 3;     // 显式标注
```

Rust 没有 `class` 关键字，也没有传统的类继承。其他语言集中在 class 中的职责，被拆给不同机制：

| 需求 | Rust 机制 |
| --- | --- |
| 保存一组字段 | `struct` |
| 表达“若干形态之一” | `enum` |
| 给类型定义方法 | `impl Type` |
| 定义共享行为接口 | `trait` |
| 为类型实现接口 | `impl Trait for Type` |
| 编译期多态 | 泛型 `T: Trait` |
| 运行时多态 | `dyn Trait` |
| 复用状态与实现 | 组合：一个 `struct` 持有另一个类型 |

例如，数据与行为是分开声明的：

```rust
struct Counter {
    value: u32,
}

impl Counter {
    fn new() -> Self {
        Self { value: 0 }
    }

    fn increment(&mut self) {
        self.value += 1;
    }

    fn value(&self) -> u32 {
        self.value
    }
}
```

- `struct Counter` 定义数据形状；
- `impl Counter` 给已有类型添加关联函数和方法，不会创建新类型；
- `Counter::new()` 是普通关联函数，只是构造函数的命名惯例；
- `&self` 只读借用当前值，`&mut self` 可修改，`self` 则取得所有权；
- `Self` 在这个 `impl` 中就是 `Counter`。

共享行为由 `trait` 表达：

```rust
trait Readable {
    fn read(&self) -> u32;
}

impl Readable for Counter {
    fn read(&self) -> u32 {
        self.value
    }
}

fn print_static<T: Readable>(item: &T) { // 编译期确定具体类型
    println!("{}", item.read());
}

fn print_dynamic(item: &dyn Readable) {  // 运行时通过 vtable 分派
    println!("{}", item.read());
}
```

Rust 不用父类继承状态和实现。需要代码复用时优先组合字段、提取普通函数或提供 trait 默认方法；需要一组封闭分支时用 `enum`；只有确实需要运行时替换实现时才使用 `dyn Trait`。

还要注意：Rust 的“值”不会因为是 `struct` 就自动变成堆对象或拥有引用身份。值默认可以直接位于栈、容器或另一个结构体中；需要堆分配和共享所有权时再显式使用 `Box<T>`、`Rc<T>` 或 `Arc<T>`。这也是 Rust 看起来不像传统 OOP 的重要原因：**类型描述数据与能力，所有权描述值放在哪里、由谁负责。**

### 常见字段类型

`Vec<String>` 表示动态数组，元素类型是 `String`：

```rust
initial_items: Vec<String>,
```

可以理解成：

```text
initial_items 是一个字符串列表
```

`usize` 是平台相关的无符号整数，常用于长度、下标、数量：

```rust
neg_num: usize,
start_num: usize,
max_item_num: usize,
```

`u64` 是固定 64 位无符号整数，常用于需要跨平台稳定宽度的数值，例如随机种子、ID、计数器：

```rust
seed: u64,
```

### 从 JSON 反序列化

如果外部配置长这样：

```json
{
  "initial_items": ["a", "b"],
  "positive_actions": ["click"],
  "neg_num": 10,
  "start_num": 0,
  "max_item_num": 100,
  "seed": 42
}
```

可以用 `serde_json` 读成结构体：

```rust
use serde::Deserialize;

#[derive(Deserialize)]
struct TaskConfig {
    initial_items: Vec<String>,
    positive_actions: Vec<String>,
    neg_num: usize,
    start_num: usize,
    max_item_num: usize,
    seed: u64,
}

fn main() -> Result<(), serde_json::Error> {
    let raw = r#"
    {
      "initial_items": ["a", "b"],
      "positive_actions": ["click"],
      "neg_num": 10,
      "start_num": 0,
      "max_item_num": 100,
      "seed": 42
    }
    "#;

    let config: TaskConfig = serde_json::from_str(raw)?;
    println!("{}", config.seed);
    Ok(())
}
```

这里的关键点：

- JSON key 默认要和 Rust 字段名一致。
- JSON array 可以映射到 `Vec<T>`。
- JSON number 可以映射到 `usize`、`u64` 等整数类型，但必须在目标类型范围内。
- `?` 会把错误向上传递，所以 `main` 返回 `Result`。

#### Serde 三态字段：缺失、合法与显式非法

> 参考：[Serde field attributes](https://serde.rs/field-attrs.html)、[`DeserializeOwned`](https://docs.rs/serde/latest/serde/de/trait.DeserializeOwned.html)、[`serde_json::from_value`](https://docs.rs/serde_json/latest/serde_json/fn.from_value.html)。

外部协议中的一个已知字段，可能需要区分三种状态：

```text
字段缺失               -> 沿用默认行为
字段存在且值合法       -> 使用该值
字段存在但为 null/错类型/未知枚举 -> 明确拒绝
```

直接使用 `Option<T>` 不够：字段缺失和显式 `null` 通常都会得到 `None`；非法枚举又会让整个 JSON decode 直接返回 `serde_json::Error`。如果系统需要在 adapter 层把“wire 无法解码”和“某个已知字段非法”归成不同错误，可以定义 presence-aware wrapper：

```rust
use serde::de::DeserializeOwned;
use serde::{Deserialize, Deserializer};
use serde_json::Value;

#[derive(Debug, Clone, PartialEq, Default)]
enum FieldState<T> {
    #[default]
    Absent,
    Valid(T),
    Invalid(Value),
}

impl<'de, T> Deserialize<'de> for FieldState<T>
where
    T: DeserializeOwned,
{
    fn deserialize<D>(deserializer: D) -> Result<Self, D::Error>
    where
        D: Deserializer<'de>,
    {
        let raw = Value::deserialize(deserializer)?;
        Ok(match serde_json::from_value(raw.clone()) {
            Ok(value) => Self::Valid(value),
            Err(_) => Self::Invalid(raw),
        })
    }
}
```

在宿主结构体中还要加 `#[serde(default)]`：字段缺失时 Serde 不会调用上面的 `deserialize`，而是调用 `FieldState::default()` 得到 `Absent`；字段显式出现时才进入自定义反序列化，`null` 对普通 enum 会成为 `Invalid(Value::Null)`。

```rust
#[derive(Debug, Clone, Copy, PartialEq, Eq, Deserialize)]
#[serde(rename_all = "snake_case")]
enum QualityMode {
    LowLatency,
    HighQuality,
}

#[derive(Deserialize)]
struct RemoteConfig {
    #[serde(default)]
    quality: FieldState<QualityMode>,
}
```

`#[serde(rename_all = "snake_case")]` 让 Rust 的 `LowLatency` 对应 JSON 字符串 `"low_latency"`。未知的对象字段默认会被忽略，便于协议前向扩展；若整个对象必须严格拒绝未知字段，再在结构体上使用 `#[serde(deny_unknown_fields)]`。

这里使用 `DeserializeOwned`，因为 `serde_json::from_value` 会消费一棵拥有数据的 `Value`，返回值不能继续借用这棵临时 JSON 树。它大致等价于 `for<'de> Deserialize<'de>`：无论输入生命周期是什么，`T` 都能独立拥有解码结果。若确实要零拷贝借用原始文本，应从 `&str` 反序列化并显式设计生命周期，而不是先转成 `Value`。

轻量枚举通常实现 `Copy`，校验函数就能从 `&FieldState<T>` 中直接复制出值：

```rust
impl<T: Copy> FieldState<T> {
    fn validated(&self) -> Result<Option<T>, ConfigError> {
        match self {
            Self::Absent => Ok(None),
            Self::Valid(value) => Ok(Some(*value)),
            Self::Invalid(_) => Err(ConfigError::InvalidField),
        }
    }
}
```

`T: Copy` 是这段 `*value` 合法的原因。若 `T` 是 `String` 等非 `Copy` 类型，可以改为返回 `Option<&T>`、消费 `self`，或在确实需要独立副本时使用 `Clone`。`Invalid(Value)` 只应在 adapter 内短暂保留用于分类；不要把可能含敏感值的 raw JSON 原样写进日志或继续传入领域层。

#### `#[serde(flatten)]`：把附加参数摊到请求顶层

当请求结构体只有少数固定字段，但需要透传服务商自定义参数时，可以用一个 `Option<Value>` 保存“方言参数”，再用 `#[serde(flatten)]` 把它们展开到 JSON 顶层：

```rust
#[derive(Serialize)]
struct CompletionRequest {
    model: String,
    messages: Vec<Message>,
    // ... 固定字段
    #[serde(flatten)]
    additional_params: Option<Value>,
}
```

`additional_params = Some(json!({"reasoning_effort": "max", "service_tier": "fast"}))` 序列化后得到：

```json
{
  "model": "ep-001",
  "messages": [],
  "reasoning_effort": "max",
  "service_tier": "fast"
}
```

而不是包一层 `additional_params` 对象。它和“先手动把每个 key 插进顶层 map”等价，但把“哪些是固定字段、哪些是透传字段”写进类型里。

注意点：

- flatten 是浅展开：`{"thinking": {"type": "enabled"}}` 仍保留 `thinking` 为嵌套对象，不会递归摊平。
- 如果透传字段和结构体显式字段同名（比如 `model`），语义容易变得微妙，序列化可能产生重复 key；通常约定透传字段只承载结构体没有显式声明的服务商方言。
- 解析侧同样可以用 flatten 收集未声明字段；若协议要求严格，再结合 `#[serde(deny_unknown_fields)]` 决定是否拒绝。

### 用 Rust 构造 JSON Schema：数据结构与参数契约

> 来源：Codex `/goal` 文章固定 commit `04483f4` 的 [`spec.rs`](https://github.com/openai/codex/blob/04483f4ce5694d471e471583d4ca286908d7c8b7/codex-rs/ext/goal/src/spec.rs#L61-L93)、[`JsonSchema` 定义与 `string_enum`](https://github.com/openai/codex/blob/04483f4ce5694d471e471583d4ca286908d7c8b7/codex-rs/tools/src/json_schema.rs#L40-L168)。

下面这段 Rust 构造的是“允许哪些 JSON 参数”的描述数据。它不执行 goal 状态迁移；真正的迁移在工具 handler 中发生。

```rust
JsonSchema::string_enum(
    vec![json!("complete"), json!("blocked")],
    Some(
        "Required. Set to `complete` only when the objective is achieved and no required work remains. Set to `blocked` only after the same blocking condition has recurred for at least three consecutive goal turns and the agent is at an impasse. After a previously blocked goal is resumed, the resumed run starts a fresh blocked audit."
            .to_string(),
    ),
)
```

| 代码 | 实际含义 |
| --- | --- |
| `JsonSchema::string_enum(...)` | 调用 `JsonSchema` 的关联函数；没有 `self` 参数，也没有宏调用的 `!`，返回一个普通 Rust 结构体 |
| `json!("complete")` | `serde_json` 宏，产生 `serde_json::Value` 的字符串值；不是把字符串作为 Rust 代码执行 |
| `vec![...]` | 标准宏，构造 `Vec<JsonValue>`；这里的 JSON Schema `enum` 表示允许值列表，不是在声明 Rust `enum` 类型 |
| `Some(text.to_string())` | 把 `&str` 转为拥有型 `String`，放进 `Option<String>`；`Some` 表示提供 description，`None` 表示不提供 |
| `BTreeMap::from([("status".to_string(), schema)])` | 把属性名映射到属性 schema；BTreeMap 按键排序，便于稳定输出，它本身不做参数校验 |
| `Some(vec!["status".to_string()])` | 传入对象 schema 的 `required` 列表，要求调用参数包含 `status` |
| `Some(false.into())` | 将 `false` 转成 `additional_properties` 所需类型，再放进 Option；序列化为 `"additionalProperties": false` |

`string_enum` 的实现只是填充 `schema_type`、`description`、`enum_values`，再用 `..Default::default()` 填其余字段。`#[derive(Serialize)]` 配合 `#[serde(rename = "type")]`、`#[serde(rename = "enum")]` 将字段名转换成 JSON Schema 关键字；`skip_serializing_if = "Option::is_none"` 让缺省字段不出现在 JSON 中。

把它放到 `status` 属性后，对象 schema 相当于下面这样（description 为节选）：

```json
{
  "type": "object",
  "properties": {
    "status": {
      "type": "string",
      "enum": ["complete", "blocked"],
      "description": "Set to complete only when achieved; blocked only after three consecutive goal turns."
    }
  },
  "required": ["status"],
  "additionalProperties": false
}
```

三个层次要分开：Rust 类型保证 schema 构造代码符合类型要求；JSON Schema 描述工具参数的形状和允许值；description 用自然语言提醒模型何时调用。`string_enum` 接收通用 `Vec<JsonValue>`，甚至不会在这个构造函数里逐项证明所有值都是字符串；更不会证明“任务完成”或“同一阻塞已持续三轮”。**构造了一份契约，不等于已经执行了契约校验。**

该版本工具声明 `strict: false`，handler 仍需通过 Serde 解析并显式限制状态。完整的 schema / handler / 模型自审分工见 [Goal-mode audit](./AI-Applied-Algorithms.md#goal-mode-audit把继续变成目标审计)。

### 什么时候用 `String` / `&str`

结构体字段里常用 `String`，因为它拥有字符串数据，适合从外部配置中反序列化出来后长期保存：

```rust
name: String
```

`&str` 是字符串切片，通常用于临时借用已有字符串：

```rust
fn print_name(name: &str) {
    println!("{name}");
}
```

配置结构体里直接用 `&str` 会涉及生命周期标注，初学阶段优先用 `String` 更稳。

### 本节速记

这段结构体体现了几个 Rust 基础点：

- `#[derive(...)]`：自动生成 trait 实现。
- `Deserialize`：把外部数据转成 Rust 类型。
- `struct`：定义具名字段集合。
- `Vec<String>`：字符串列表。
- `usize`：长度、数量、下标类整数。
- `u64`：固定 64 位无符号整数，适合随机种子等需要稳定宽度的值。

## 表达式、模式匹配与闭包

### `Result` 快速入门：`Ok` / `Err`

`Result<T, E>` 是 Rust 标准库里的 enum，概念上是：

```rust
enum Result<T, E> {
    Ok(T),
    Err(E),
}
```

- `Ok(value)`：成功，并携带一个 `T` 类型的值；
- `Err(error)`：失败，并携带一个 `E` 类型的错误。

例如：

```rust
fn load_count() -> Result<u32, LoadError> {
    Ok(3)
}
```

这里：

```text
T = u32
E = LoadError
Ok(3) = 成功返回整数 3
```

`Ok` 不是布尔值，也不是普通函数。它是 `Result` 的 enum variant constructor，可以粗略读成 `Result::Ok(value)`。

成功值还可以用 [`Result::map`](#resultmap校验成功后再构造)转换，错误则原样传递。

### `match` 与 `=>`

`match` 根据一个值匹配不同 pattern：

```rust
let label = match count {
    0 => "empty",
    1 => "one",
    _ => "many",
};
```

每一行叫一个 match arm：

```text
pattern => expression,
```

可以朗读为：

```text
如果 count 匹配 0，就得到 "empty"
如果 count 匹配 1，就得到 "one"
其他情况，就得到 "many"
```

`_` 是通配 pattern。`=>` 表示“这个 pattern 对应执行/返回右边的表达式”，不是大于等于。

`match` 本身是 expression，可以产生值；各分支必须返回兼容的类型。上面三个分支都返回 `&str`，因此整个 match 也得到 `&str`。

#### `=> { ... }`：match arm 里先执行语句，再产生值

`=>` 右边不只能写单行表达式，也可以写一个 block。block 前面的语句会先执行，例如修改可变绑定、调用方法；不带分号的最后一个表达式才是这个 arm 的值。如果最后一行带了分号，整个 block 的值会变成 `()`：

```rust
let result = match maybe_list {
    Some(mut list) => {
        list.push(1);
        Some(list) // 这一行才是本 arm 的结果
    }
    None => None,
};
```

所以 `Some(Value::Object(base))` 看起来像“又输出了一次”，实际上它只是 block 的最后表达式；前面的 `base.extend(high)` 已经原地修改了 `base`，它的返回值是 `()`，不需要也不能再“作为结果返回”。

### enum variant：一个类型的几种形态

```rust
enum DocumentMode {
    Plain,
    Template {
        body: String,
        file_id: String,
    },
    Summary {
        body: String,
    },
}
```

这个 enum 有三种 variant：

| variant | 形态 |
|---|---|
| `DocumentMode::Plain` | unit-like，不携带字段 |
| `DocumentMode::Template { ... }` | struct-like，携带两个具名字段 |
| `DocumentMode::Summary { ... }` | struct-like，携带一个具名字段 |

`::` 表示从类型或 module 中访问关联项：

```rust
DocumentMode::Plain
Result::Ok(value)
```

### `self` 与 `Self`

在 `impl DocumentMode` 中：

- `Self` 是类型名 `DocumentMode` 的简写；
- `self` 是当前这个具体值。

```rust
impl DocumentMode {
    fn consume(self) -> Self {
        self
    }
}
```

参数写成 `self` 表示方法取得当前值的所有权。调用以后，原变量通常不能继续使用。若只想读取而不取得所有权，通常写 `&self`。

### 综合阅读：`Ok(match ...)`

下面是一个完整的脱敏例子：

```rust
impl DocumentMode {
    fn render(
        self,
        renderer: &Renderer,
    ) -> Result<Self, RenderError> {
        Ok(match self {
            Self::Plain => Self::Plain,

            Self::Template {
                body,
                file_id,
            } => Self::Template {
                body: renderer.render(body)?,
                file_id,
            },

            Self::Summary {
                body,
            } => Self::Summary {
                body: renderer.render(body)?,
            },
        })
    }
}
```

可以按从外到内的顺序读：

```text
Ok(
  match self {
    pattern => new_value,
    ...
  }
)
```

| 代码 | 读法 |
|---|---|
| `self` | 方法取得当前 `DocumentMode` 的所有权 |
| `renderer: &Renderer` | 只借用 `renderer` |
| `-> Result<Self, RenderError>` | 成功返回新 `DocumentMode`，失败返回错误 |
| `match self` | 根据当前 enum variant 选择分支 |
| `Self::Plain => Self::Plain` | 匹配 `Plain`，并生成一个 `Plain` |
| `Self::Template { body, file_id }` | `=>` 左边是 pattern：拆出两个字段 |
| `Self::Template { body: ..., file_id }` | `=>` 右边是 expression：构造新 variant；`file_id` 是 `file_id: file_id` 的简写 |
| `renderer.render(body)?` | `Ok(text)` 时取出 `text`；`Err(error)` 时从当前函数提前返回 |
| `Ok(match ...)` | `match` 先生成 `Self`，`Ok` 再把它包装成 `Result` |
| 最后的 `Ok(...)` 无分号 | 它就是函数返回值；加分号会丢弃该值，使 block 得到 `()` |

同一种 `{ field }` 写法在 `=>` 两边的角色不同：

```text
pattern { field } => expression { field }
       拆值                  造值
```

整体白话：

> 取得一个 `DocumentMode`，按 variant 拆开；转换需要处理的字段，重建同一种 variant，最后用 `Ok` 表示成功返回。

### 相似符号速查

| 符号 | 含义 | 示例 |
|---|---|---|
| `=` | 绑定或赋值 | `let x = 1` |
| `==` | 判断相等 | `x == 1` |
| `>=` | 大于等于 | `x >= 1` |
| `->` | 函数返回类型 | `fn f() -> u32` |
| `=>` | match pattern 对应的分支 | `Some(x) => x` |
| `::` | 访问类型/module 的关联项 | `Result::Ok` |
| `&` | 借用 | `value: &Value` |
| `?` | 成功取值，失败提前返回 | `load()?` |
| `,` | 分隔参数、字段、match arm | `field,` |
| `;` | 结束 statement，并通常丢弃 expression 值 | `do_work();` |

最后只记住这一句：

> `Ok(match self { pattern => value, ... })`：把当前 enum 拆成不同 variant，每个分支生成一个新值，再把新值作为成功结果返回。

### `|x| expression`：闭包是可以当参数传递的匿名函数

Rust 用一对竖线声明 closure（闭包）的参数：

```rust
|budget| budget.consume()
```

可以先把它读成一个没有名字的函数：

```rust
fn consume_budget(budget: &Budget) -> bool {
    budget.consume()
}
```

因此：

```rust
REQUEST_BUDGET.try_with(|budget| budget.consume())
```

等价思路是“把 `consume_budget` 这个动作交给 `try_with`”。`try_with` 找到当前 task-local 中的值后，以引用形式把它传给闭包的 `budget` 参数；闭包调用 `.consume()`，其返回值再成为 `try_with` 的成功结果。`budget` 的类型通常可由 `try_with` 推断，所以不用显式写出。

闭包的基本形状是：

```rust
|参数1, 参数2| 单个表达式

|参数| {
    多条语句;
    最后的返回表达式
}
```

例如：

```rust
let add = |a: i32, b: i32| a + b;
assert_eq!(add(2, 3), 5);
```

闭包与普通函数的主要差别是：闭包可以捕获定义位置周围的变量。

```rust
let minimum = 10;
let kept: Vec<_> = values
    .into_iter()
    .filter(|value| *value >= minimum)
    .collect();
```

这里 `value` 是调用 `filter` 时传入的参数，`minimum` 则来自闭包外部。编译器会根据捕获方式让闭包实现 `Fn`、`FnMut` 或 `FnOnce`；初读源码时可先看三件事：竖线里有哪些参数、函数由谁调用、闭包是否读取或移动了外部变量。

#### 用闭包注入最小依赖

模块只需要读取一份配置时，可以接收读取操作，避免持有包含任务调度、写入等能力的完整上下文句柄（示例命名已脱敏）：

```rust
struct Formatter<F>
where
    F: Fn() -> Option<FormatSettings> + Send + Sync,
{
    read_settings: F,
}

// 组装层负责将自己的上下文适配成读取操作。
let formatter = Formatter {
    read_settings: move || context.current_format_settings(),
};
```

* **收窄依赖面**：模块知道“如何取得配置”，无需知道上下文的结构及其他方法；运行时实现变化由组装层吸收。
* **测试更轻**：可传入 `|| None` 或 `|| Some(sample_settings())`，无需构造完整运行环境。
* **按需读取**：闭包在调用时执行，可获取当时的配置；若捕获的是预先生成的快照，则仍返回旧快照，时效性取决于适配实现。

`Fn()` 表示可通过共享引用调用的无参操作，不保证纯函数或无副作用；`Send + Sync` 约束闭包及捕获环境的跨线程使用，不保证读取结果不变，也不自动约束返回值为 `Send`。示例使用泛型静态分派，无需额外装箱。

设计重点是模块只依赖必要操作。单一操作适合闭包；多个相关操作或需要明确领域合同，可定义小 trait。闭包仍使用 `Fn` trait，且捕获的完整上下文仍可能被保活；这种收窄属于模块接口约束，不是运行时安全隔离。

## 源码阅读方法与综合例题

来源：脱敏整理自多段异步 Rust 服务代码，包括冷恢复故障与作业完成处理函数。原项目名、服务名、存储名、会话标识、内部路径、业务类型和接口均已删除或改为通用名称。本节只保留可复用的 Rust 知识。

公开参考：

- [Rust Book：`Result` 与 `?`](https://doc.rust-lang.org/stable/book/ch09-02-recoverable-errors-with-result.html)
- [Rust Book：Enum、`Option` 与模式匹配](https://doc.rust-lang.org/book/ch06-00-enums.html)
- [Rust Book：`if let` 与 `let ... else`](https://doc.rust-lang.org/book/ch06-03-if-let.html)
- [Rust Reference：identifier patterns 与 `@` 绑定](https://doc.rust-lang.org/reference/patterns.html#identifier-patterns)
- [Rust 标准库：`Option`](https://doc.rust-lang.org/std/option/enum.Option.html)
- [Rust Book：所有权](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html)
- [Rust Book：共享状态并发](https://doc.rust-lang.org/book/ch16-03-shared-state.html)
- [Rust 标准库：`Arc`](https://doc.rust-lang.org/std/sync/struct.Arc.html)
- [Rust Reference：Trait objects](https://doc.rust-lang.org/reference/types/trait-object.html)
- [Rust Reference：`let` statements](https://doc.rust-lang.org/reference/statements.html#let-statements)
- [Tokio：共享状态](https://tokio.rs/tokio/tutorial/shared-state)
- [Tokio：异步运行原理](https://tokio.rs/tokio/tutorial/async)

下面先用一个贯穿全文的问题模型说明：类型安全是可靠性的基础，但不是业务正确性的充分条件。

### 技术成功不等于业务成功

先把真实系统脱敏成一个通用调用链：

```text
逻辑会话
-> SessionRegistry
-> RuntimeActor
-> EventStore
-> PrimaryArchive
-> FastCache fallback
-> Vec<Message>
-> ModelProvider
```

冷恢复时，新的 `RuntimeActor` 需要从 `EventStore` 重建消息历史。故障发生在：

```text
PrimaryArchive 返回空列表
-> FastCache 也返回空列表
-> EventStore 返回 Ok(Vec::new())
-> runtime 将空历史标记为恢复成功
-> ModelProvider 在缺失历史的情况下继续执行
```

对全新会话来说，空历史是合法状态；对已经运行过的会话来说，空历史可能表示数据丢失。`Vec::is_empty()` 无法区分这两种业务语义。

这一案例贯穿本节：

> Rust 能保证程序正确处理**已经进入类型系统**的状态，却不会自动知道某个技术成功值在业务上是否异常。

系统设计中的 event、projection 与 replay 见 [Event Sourcing：用事件日志重建系统状态](./Software-Engineering.md#event-sourcing用事件日志重建系统状态)。

### 阅读 Rust 源码：先看函数签名

初学 Rust 时，很容易逐行陷入语法。更高效的读法是先拆函数签名：

```rust
pub async fn list_messages(
    &self,
) -> Result<Vec<Message>, StoreError>
```

这行已经给出五类信息：

| 语法 | 含义 | 阅读时追问 |
|---|---|---|
| `pub` | 其他模块可以调用 | 这是内部 helper 还是模块契约？ |
| `async fn` | 调用后产生 `Future` | 哪些地方会 `.await`？ |
| `&self` | 借用当前对象 | 函数是否会取得所有权或修改状态？ |
| `Vec<Message>` | 成功值是消息列表 | 空列表是否合法？ |
| `StoreError` | 已建模的失败类型 | 哪些业务失败没有进入这个错误类型？ |

源码阅读顺序可以固定为：

1. 参数由谁拥有：`T`、`&T`、`&mut T` 还是 `Arc<T>`。
2. 返回什么状态：普通值、`Option<T>`、`Result<T, E>` 还是业务 `enum`。
3. 哪些操作会 `.await`。
4. 锁在什么范围内被持有。
5. 哪些值发生了 move、borrow 或 clone。
6. trait 把实现边界隔离在哪里。

### 综合例题：读懂一段 async Rust 函数

下面的代码脱敏改写自一段异步服务代码。所有业务名称、类型名、字段名和接口名均已替换，只保留通用语法结构：

```rust
pub async fn process_job_completion(
    &self,
    state: &(dyn StateSession + '_),
    history: &(dyn HistoryProvider + '_),
    audit: &(dyn AuditWriter + '_),
    notifier: &(dyn NotificationSink + '_),
    request: JobCompleted,
) -> Result<bool, ProcessError> {
    if !self.feature.is_enabled() {
        return Ok(false);
    }

    let event_id = request.event_id.clone();
    let upper_bound = request.upper_bound;
    let snapshot = state.snapshot();

    let Some(mut started) = state.begin_check(request) else {
        return Ok(false);
    };

    if let Err(error) = audit
        .append(AuditEntry::check_started(
            started.request.job_id.clone(),
            event_id,
            upper_bound,
        ))
        .await
    {
        state.restore(snapshot);
        return Err(error);
    }

    notifier.publish(started.notification.clone()).await?;

    let query = HistoryQuery {
        job_id: started.request.job_id.clone(),
        upper_bound,
    };

    match history.load(query).await {
        Ok(events) => {
            started.request.events = events;
            Ok(true)
        }
        Err(error) => {
            state.restore(snapshot);
            Err(error)
        }
    }
}
```

先把控制流压缩成白话：

```text
公开的异步方法
-> 功能未启用：正常跳过
-> 保存稍后仍要使用的字段与状态快照
-> 无法开始检查：正常跳过
-> 写审计记录失败：恢复快照并返回错误
-> 发布通知失败：由 ? 直接返回错误
-> 加载历史
   -> 成功：更新请求并返回 true
   -> 失败：恢复快照并返回错误
```

**函数签名**

| 语法 | 含义 |
|---|---|
| `pub` | 这个方法对其可见性范围外开放；具体能开放多远还受所在 module 影响 |
| `async fn` | 调用得到 Future；执行者需要 `.await` 或 poll 它 |
| `&self` | 暂时借用当前对象，不取得对象所有权 |
| `request: JobCompleted` | request 按值传入，函数取得它的所有权 |
| `-> Result<bool, ProcessError>` | 成功返回 bool，失败返回已建模错误 |

`Result<bool, E>` 中的两层语义不要混在一起：

- `Ok(true)`：调用成功，并且完成了目标动作；
- `Ok(false)`：调用成功，但功能关闭或当前不需要处理；
- `Err(error)`：调用失败。

语法上没有问题，但当 `true/false` 的含义继续增加时，业务接口更适合改成 `enum ProcessOutcome { Completed, Disabled, Skipped }`。

**`&(dyn Trait + '_)`：借用一个运行时选择的实现**

以这个参数为例：

```rust
history: &(dyn HistoryProvider + '_)
```

可以从里向外读：

1. `HistoryProvider` 是描述行为的 trait；
2. `dyn HistoryProvider` 是 trait object，具体实现到运行时才确定；
3. `&...` 表示这里只借用该实现，不取得所有权；
4. `'_` 让编译器推断 trait object 的 lifetime bound。

trait object 不知道具体类型的编译期大小，因此通常放在 `&dyn Trait`、`Box<dyn Trait>` 或 `Arc<dyn Trait>` 后面。调用时通过 vtable 动态分派。

`&(dyn Trait + '_)` 中的括号主要用于把 `dyn Trait + lifetime` 组合成一个整体；常见代码也会写成更简洁的 `&dyn Trait`，由编译器应用 lifetime elision。

这里传入的是 `&dyn Trait`，并不自动意味着底层状态绝对不可变。若 trait 方法接收 `&self`，实现仍可能通过 `Mutex`、`RwLock` 或原子类型进行 interior mutability；是否允许修改要继续看 trait 方法签名与实现。

**所有权：为什么有的字段 `.clone()`，有的直接赋值**

```rust
let event_id = request.event_id.clone();
let upper_bound = request.upper_bound;
let Some(mut started) = state.begin_check(request) else {
    return Ok(false);
};
```

`begin_check(request)` 按值接收 request，因此 request 在这里被 **move**，后面不能再访问 `request.event_id`。

- `event_id` 可能是 `String` 等非 `Copy` 类型，因此先 `.clone()` 保存一份独立值；
- `upper_bound` 可能是整数等 `Copy` 类型，赋值时自动复制，原值仍可用；
- clone 的成本由具体类型决定：复制 `String` 通常要复制堆数据，复制 `Arc<T>` 通常只增加引用计数。

看到 clone 时，应先问：**后面的哪次 move 迫使这里提前保留数据？**

**`let Some(mut started) = ... else`：匹配成功后继续 happy path**

```rust
let Some(mut started) = state.begin_check(request) else {
    return Ok(false);
};
```

右侧返回 `Option<T>`：

- 是 `Some(value)`：把内部 value 绑定为 `started`；
- 是 `None`：执行 `else` 并提前返回。

`mut started` 表示这个局部变量绑定的值之后可以修改，例如：

```rust
started.request.events = events;
```

`let ... else` 的 `else` 分支必须 **diverge**，即不能回到下一行继续执行。常见写法是 `return`、`break`、`continue` 或 `panic!`。匹配成功后，`started` 在外层作用域继续可用，这正适合保持主流程左对齐。

**`if let Err(error) = ...`：只关心一个 variant**

```rust
if let Err(error) = audit.append(entry).await {
    state.restore(snapshot);
    return Err(error);
}
```

它近似等价于：

```rust
match audit.append(entry).await {
    Ok(_) => {}
    Err(error) => {
        state.restore(snapshot);
        return Err(error);
    }
}
```

`if let` 适合只处理一个 pattern、忽略其余情况；`match` 则默认要求穷举所有分支。这里不能直接写 `.await?`，因为错误返回前还要先执行 `restore`。

示例假设 `append` 的错误类型已经是 `ProcessError`。若它返回其他错误类型，则需要显式转换，例如 `return Err(error.into());`。

**`.await` 与 `.await?`**

```rust
audit.append(entry).await
notifier.publish(notification).await?
```

- `.await`：等待 Future 产出结果；它不是创建线程；
- `.await?`：先 await，再对得到的 `Result` 使用 `?`；
- `?` 遇到 `Ok(value)` 就取出 value，遇到 `Err(error)` 就从当前函数提前返回；
- 若内层错误类型和 `ProcessError` 不同，通常还需要实现相应的 `From` 转换。

需要清理、补偿、记录日志时，不能机械地用 `?`，应像 audit 分支一样显式处理错误。

**`Type::name` 与方法链**

```rust
AuditEntry::check_started(...)
audit.append(...).await
```

- `::` 从类型或 module 路径查找关联项；`check_started` 可能是 associated function，也可能构造某个 enum variant；
- `.` 在一个值上读取字段或调用方法；
- 多行方法链仍是一个表达式，`.await` 作用于 `append(...)` 返回的整个 Future。

**结构体字面量与字段简写**

```rust
let query = HistoryQuery {
    job_id: started.request.job_id.clone(),
    upper_bound,
};
```

`job_id: expression` 是普通字段初始化。`upper_bound,` 是 field init shorthand，等价于：

```rust
upper_bound: upper_bound,
```

字段名与当前变量名相同时可以简写。末尾逗号合法，而且能让增删字段时的 diff 更干净。

**`match`、block 返回值与分号**

```rust
match history.load(query).await {
    Ok(events) => {
        started.request.events = events;
        Ok(true)
    }
    Err(error) => {
        state.restore(snapshot);
        Err(error)
    }
}
```

`match` 是 expression。这里它位于函数末尾，因此整个 match 的值就是函数返回值。

- `Ok(true)`、`Err(error)` 后没有分号：它们是各自 block 的返回值；
- 加上分号会丢弃表达式值，使 block 变成 `()`；
- 两个 match arm 必须得到兼容类型，这里都是 `Result<bool, ProcessError>`；
- `return Err(error);` 则是不等函数走到末尾，立即返回。

**容易混淆的两个 `!`**

```rust
if !enabled { /* ... */ }  // 一元逻辑非：true 变 false
println!("done");          // 名称后的 !：调用宏
```

截图中的 `!self.feature.is_enabled()` 是布尔取反，不是宏。判断方法是：`!` 在表达式前通常表示逻辑非；`name!(...)` 才是宏调用。

读类似函数时，可以按这条顺序：

```text
签名与返回类型
-> 哪些参数是借用，哪个值会被 move
-> Option / Result 的提前退出
-> 每个 await 暂停点
-> clone 的必要性与成本
-> 失败时是否需要 restore / cleanup
-> 最后一个无分号表达式返回什么
```

## 所有权、借用与生命周期

### `struct`：组合状态，不自动提供业务语义

```rust
use std::sync::Arc;
use tokio::sync::Mutex;

struct SessionRegistry {
    state: Mutex<RegistryState>,
    event_store: Arc<dyn EventStore + Send + Sync>,
}
```

`struct` 是一组具名字段：

- `state` 是进程内 registry 状态；
- `event_store` 是可替换的历史存储实现；
- `Mutex` 负责互斥访问；
- `Arc` 负责共享所有权；
- `dyn EventStore` 负责运行时多态。

这些类型分别解决不同问题。把它们叠在一起，也不意味着系统自动获得持久化、故障恢复或跨服务一致性。

### 方法接收者与借用

方法通过接收者显式声明取得所有权、只读借用还是独占可变借用：

| 写法 | 含义 |
|---|---|
| `self` | 取得对象所有权，调用后原变量通常不能再用 |
| `&self` | 只读借用，不取得所有权 |
| `&mut self` | 独占可变借用，借用期间不能再有其他借用 |

例如：

```rust
pub async fn list_messages(&self) -> Result<Vec<Message>, StoreError>
```

`&self` 表示调用者仍然拥有 store；这个方法只是暂时借用它。

### 生命周期：`'a`、elision 与 `'static`

`'a` 叫 lifetime parameter（生命周期参数）。它以单引号开头，名字可以任取，例如 `'a`、`'input`；它不是运行时的秒数，也不会延长任何值的寿命，只供 borrow checker 在编译期检查引用是否可能悬空。

```rust
fn first_word<'a>(text: &'a str) -> &'a str {
    text.split_whitespace().next().unwrap_or("")
}
```

逐段读：

- `<'a>`：声明一个生命周期参数；
- `text: &'a str`：输入引用在 `'a` 期间有效；
- `-> &'a str`：返回引用来自这份输入，不能比输入活得更久。

它表达的是关系，不是具体时长。调用时，编译器会根据真实借用范围求出满足条件的 `'a`：

```rust
let result;
{
    let text = String::from("hello world");
    result = first_word(&text);
    println!("{result}"); // 合法：text 仍然存在
}
// println!("{result}"); // 非法：result 指向的 text 已被释放
```

多个引用共享同一个 `'a` 时，返回值最多活到这些借用共同有效的范围结束：

```rust
fn choose<'a>(left: &'a str, right: &'a str, use_left: bool) -> &'a str {
    if use_left { left } else { right }
}
```

结构体若保存引用，也必须标出它不能比底层数据活得更久：

```rust
struct TextView<'a> {
    text: &'a str,
}
```

很多简单签名可由 lifetime elision 自动推断，所以不必总写 `'a`：

```rust
fn identity(text: &str) -> &str {
    text
} // 输入和输出的生命周期关系可由规则推断
```

在 boxed Future 中：

```rust
type DynFuture<'a, T> =
    Pin<Box<dyn Future<Output = T> + Send + 'a>>;
```

`+ 'a` 表示 Future 内部可以保存生命周期为 `'a` 的借用，但这个 Future 本身不能活得比这些借用更久。`'static` 则表示不依赖会提前失效的借用；它不等于对象永远不释放。`async move` 若移动进去的是一个引用，移动的仍只是引用，不能绕开原引用的 lifetime。

一句话：**类型参数 `T` 关联“值是什么类型”，生命周期参数 `'a` 关联“这些引用必须共同有效多久”。**

#### 生命周期失效：编译错误、panic、UB 与 core dump

> 参考：[Rust Error E0597](https://doc.rust-lang.org/error_codes/E0597.html)、[Rust Reference：Undefined Behavior](https://doc.rust-lang.org/stable/reference/behavior-considered-undefined.html)、[Rustonomicon：Safe / Unsafe](https://doc.rust-lang.org/stable/nomicon/safe-unsafe-meaning.html)、[Rust Reference：Panic](https://doc.rust-lang.org/stable/reference/panic.html)、[Miri](https://github.com/rust-lang/miri)。

生命周期标注只参与编译期检查，编译后通常被擦除；运行时没有一个计时器等到 `'a` 结束再抛异常。对普通安全引用，borrow checker 会阻止引用活得比被引用值更久：

```rust
let reference;
{
    let value = String::from("temporary");
    reference = &value;
}
println!("{reference}"); // E0597: value does not live long enough
```

这段代码不会生成可执行文件，因此不会运行到“悬空引用”或 core dump。Rust 的 non-lexical lifetimes 会参考引用的最后一次实际使用，而不只是机械地看到花括号；无法证明安全时，编译器宁可拒绝。

需要区分四种结果：

| 情形 | 何时发现 | 结果 |
| --- | --- | --- |
| Safe Rust 中引用可能悬空 | 编译期 | borrow-check error，拒绝编译 |
| `RefCell` 等动态借用规则冲突 | 运行时 | 定义良好的 panic，不是内存 UB |
| `unsafe`、raw pointer 或 FFI 破坏有效性 | 编译器通常无法完整判断 | Undefined Behavior |
| UB 恰好触发非法内存访问 | OS 运行时 | 可能 `SIGSEGV` / core dump，但不保证 |

`unsafe` 不会关闭整个 borrow checker；它只允许解引用 raw pointer、调用 unsafe function 等额外操作，并把安全契约交给程序员。raw pointer 没有普通引用那样的生命周期追踪，因此可以人为制造 use-after-free：

```rust
let owner = Box::new(42_u32);
let raw = Box::into_raw(owner);

unsafe { drop(Box::from_raw(raw)); }
let value = unsafe { *raw }; // UB：读取已经释放的 allocation
```

UB 不是一种固定异常。编译器可以假定 UB 永远不会发生，因此真实结果可能是“暂时看起来正常”、错误数据、静默内存破坏、错误优化、panic、进程 abort、`SIGSEGV` 或 core dump。core dump 还取决于操作系统信号与 core-dump 配置，不能把它当成 Rust 对 UB 的保证。

panic 与 UB 也不是一回事：越界访问安全 slice、`unwrap(None)` 等会触发有定义的 panic。多数支持的 target 默认使用 unwind，沿栈调用 `Drop`；项目也可以配置 `panic = "abort"` 直接终止进程。二者都比 UB 有明确得多的语义。

安全边界可以压成：

```text
Safe Rust + sound dependency
  -> 悬空引用在编译期被阻止

unsafe / raw pointer / FFI
  -> 编译器允许操作
  -> 程序员必须证明 allocation、alignment、aliasing、初始化和 lifetime 都合法
```

审计含 unsafe 的代码时，可用 `cargo +nightly miri test` 在被执行到的路径上检测 use-after-free、越界、未初始化值、无效 alignment、部分 aliasing 违规和 data race。Miri 与 sanitizer 都是动态检测工具，只覆盖实际执行路径，不能形式化证明整个程序没有 UB；FFI 边界仍要单独审查双方的 ownership、ABI、释放责任与 unwind 约定。

### `.clone()` 可能很便宜，也可能很贵

下面两种 clone 的成本完全不同：

```rust
let shared_store = Arc::clone(&self.event_store);
let messages = state.projection.messages.clone();
```

- `Arc::clone` 只增加引用计数，多个 `Arc` 仍指向同一份底层对象。
- `Vec<Message>::clone` 通常会复制整个列表及其元素，成本与消息数量有关。

看到 `.clone()` 时，不要统一理解成“复制数据”。先看被 clone 的具体类型。

#### 为什么从锁里 clone 快照

```rust
pub async fn list_messages(&self) -> Result<Vec<Message>, StoreError> {
    self.ensure_consistent().await?;

    let messages = {
        let state = self.state.lock().await;
        state.projection.messages.clone()
    };

    Ok(messages)
}
```

这个 block 的价值是缩短锁的生命周期：

1. 获取锁；
2. clone 出不可变快照；
3. 离开 block，`MutexGuard` 被 drop，锁自动释放；
4. 后续逻辑使用快照，不再占用共享状态。

不要为了省一次 clone，把锁一直带到模型请求、网络 I/O 或其他 `.await` 之后。那会扩大临界区，降低并发能力，甚至造成死锁。

#### `iter().copied()`：用 Copy 语义复用同一份数据

需要把同一份数据重复传给多个加载路径时，不必 clone 整个 Vec，可以对 `&Vec<T>` 迭代并逐个复制出元素（示例命名已脱敏）：

```rust
let envs: Vec<(&str, &str)> = load_env_pairs();

for (k, v) in envs.iter().copied() {
    // k: &str, v: &str
}

// 同一份 envs 可以再次使用
for (k, v) in envs.iter().copied() {
    // 不 clone Vec，只是每次迭代复制元素里的指针
}
```

* `envs.iter()` 产生 `&(&str, &str)`；`.copied()` 把它变回 `(&str, &str)`；
* `.copied()` 等价于 `.map(|x| *x)`，要求元素类型实现 `Copy`；`&str` 是 Copy（本质是指针），`String` 不是；
* “全 Copy 元组”（如 `(&str, &str)`）整体也是 Copy，因此可以直接复制出值；
* 分工要分清：`envs.iter()` 只是借用，不消费 Vec，同一个 `envs` 本来就可以 `.iter()` 任意多次——“能否重复使用”由借用保证；`.copied()` 解决的是元素类型：调用方要 `(&str, &str)` 按值时，`.iter()` 给的是 `&(&str, &str)`，类型不匹配；
* 真正会破坏“两次使用”的是 `envs.into_iter()`（move 走 Vec）；需要“先用、后还留一份”时才考虑 clone 或借用来迭代；
* 收益：借用迭代 + `.copied()` 配合，同一个 `envs` 可以重复用于两次配置加载，不需要 clone 整个 Vec，也没有新的堆分配；
* 对比：需要元素的所有权副本时用 `.cloned()`（要求 `Clone`，包含 Copy 类型）；元素是 `&str` 这类 Copy 类型时优先 `.copied()`，语义更明确。

### `Arc<T>`：共享所有权，不是共享可变性或持久化

`Arc` 是 Atomically Reference Counted，提供线程安全的引用计数。

```rust
let store_a = Arc::new(store);
let store_b = Arc::clone(&store_a);
```

`store_a` 和 `store_b` 共同拥有同一对象。最后一个强引用被 drop 时销毁底层值 `T`。如果仍有 `Weak`，引用计数所在的分配还会保留，直到弱引用也释放。 [Rust Arc 文档](https://doc.rust-lang.org/std/sync/struct.Arc.html)

需要区分三个概念：

| 能力 | `Arc` 是否提供 |
|---|---|
| 多个任务共同拥有对象 | 是 |
| 自动允许修改内部数据 | 否 |
| 进程重启后恢复对象 | 否 |

共享可变状态通常需要 `Arc<Mutex<T>>`、`Arc<RwLock<T>>`，或者把状态交给专门的 Actor，通过 channel 发送命令。

`Arc<T>` 只有在 `T` 满足相应约束时才是 `Send` / `Sync`。它不会把一个本来不支持跨线程使用的类型“包装成线程安全”。

#### Arc 最后一次 drop 怎样取得销毁顺序

**强计数归零选出析构者。归零分支的 `Acquire` 把其他持有者放弃引用前对 `T` 的访问排在析构之前。** 已有强引用时，`Arc::clone` 用 `fetch_add(1, Relaxed)` 原子地增加强计数。放弃强引用时，`drop` 用 `fetch_sub(1, Release)` 读旧计数、写入减一后的值并返回旧值。这是一次原子读改写（read-modify-write，RMW），读取部分为 `Relaxed`，写入部分用 `Release` 发布该持有者之前对 `T` 的访问。返回旧值 `1` 的线程把计数减到 `0`，负责析构 `T`。 [Rust 1.97.1，Arc::clone](https://github.com/rust-lang/rust/blob/8bab26f4f68e0e26f0bb7960be334d5b520ea452/library/alloc/src/sync.rs#L2391-L2422) · [Arc::drop](https://github.com/rust-lang/rust/blob/8bab26f4f68e0e26f0bb7960be334d5b520ea452/library/alloc/src/sync.rs#L2824-L2877) · [Rust Ordering::Release](https://doc.rust-lang.org/std/sync/atomic/enum.Ordering.html#variant.Release)

| 放弃强引用的线程 | 读到的旧计数（`Relaxed`） | 写入的新计数（`Release`） | 后续 |
| --- | --- | --- | --- |
| A | `3` | `2` | 返回 |
| B | `2` | `1` | 返回 |
| C | `1` | `0` | 获取前面的发布，再析构 `T` |

在同一计数器的修改顺序中，A 的 `Release` 写入 `2`，B 紧接着用 RMW 写入 `1`。**B 写的 `1` 既是 B 自己的 `Release` 写入，也属于 A 开始的 release sequence。** 这条序列由起头的 `Release` 和同一原子上紧随其后的连续 RMW 组成。 [Release sequence 的定义](https://eel.is/c++draft/intro.races#5)

C 的 `fetch_sub` 以 `Relaxed` 读到 B 写的 `1`。随后的 `fence(Acquire)` 利用这次读取，分别与 A、B 的 `Release` 建立同步。对前两位持有者各自而言，先后关系是 **访问 `T` → `Release` 递减 → C 的 `Acquire` 栅栏 → C 析构 `T`**。 [Rust fence](https://doc.rust-lang.org/std/sync/atomic/fn.fence.html) · [原子操作与 Acquire fence 的同步规则](https://eel.is/c++draft/atomics.fences#4)

例如，A 持锁修改 `Arc<Mutex<Vec<_>>>` 里的 `Vec`，解锁后放弃引用。C 最后以独占方式清理 `Vec` 时，引用计数的同步把 A 的修改排在清理之前。每个离开的持有者都做 `Release`，只有执行析构的路径做 `Acquire`。

归零分支的 `acquire!` 宏在普通构建中展开为 `fence(Acquire)`。开启 ThreadSanitizer 后，宏改为对强计数做 `load(Acquire)`，让检测器识别同步并避免误报。在上面的例子里，这次读取看到 C 刚写下的 `0`。C 的递减也是连续的 RMW，因此这个 `0` 仍属于 A 和 B 各自的 release sequence。 [Rust 1.97.1，acquire!](https://github.com/rust-lang/rust/blob/8bab26f4f68e0e26f0bb7960be334d5b520ea452/library/alloc/src/sync.rs#L53-L80)

这个同步保护值的生命周期。多个线程同时更改 `T` 时，仍由 `Mutex`、`RwLock`、原子操作或消息传递维护共享状态的不变量。发布和获取的基本模型见[原子内存序](./C++.md#原子内存序各自保证什么)。

#### `Arc<[T]>`：共享不可变快照，clone 只加引用计数

当快照是一次 resolve、多处共享的只读数据（如能力 catalog、turn 的不可变上下文）时，用 `Arc<[T]>`：

```rust
capability_catalog: Arc<[Capability]>
```

- `[T]` 是长度固定、不可增删的 slice；`Arc` 是共享所有权——父任务、子任务、多个处理阶段都可以廉价持有同一份 catalog；
- `Arc::clone` 只增加引用计数，不复制整个数组——与 `Vec<T>`（复制成本随长度）和 `Arc<Vec<T>>`（多一层指针间接）区分；
- 多个持有者共享同一快照时，普通共享引用只给 `&[T]`。若没有其他强引用和弱引用，可以经 `Arc::get_mut` 取得独占的可变借用。快照是否保持不可变还取决于 `T` 有无内部可变性；
- 对应 Actor 分层原则：Actor 拥有 session mutable state；进入 turn 后只消费已经冻结的不可变事实——可变的归 Actor，只读快照用 `Arc<[T]>` 共享。

### `Send` 与 `Sync`

- `Send`：值的所有权可以安全地移动到另一个线程。
- `Sync`：多个线程可以安全地共享 `&T`。

常见 trait object 会写成：

```rust
Arc<dyn EventStore + Send + Sync>
```

意思是：

- `EventStore` 的具体实现运行时才确定；
- 该实现可以跨线程移动；
- 该实现的共享引用可以被多个线程使用。

Tokio 多线程 runtime 中，`tokio::spawn` 的 Future 通常需要 `Send`，因为任务可能在一次 `.await` 之后被调度到另一个 worker thread。

#### 用原子标志发布数据

线程间能安全共享类型之后，还要约定什么时候读取。一次性发布可用两个原子。`data` 是值，`ready` 是交接标志。生产者先写值，再用 Release 设置标志。消费者用 Acquire 读到 `true` 后再取值。例子使用 `thread::scope`，两个线程可以借用函数里的值，离开作用域前会等待它们结束。 [Rust Ordering](https://doc.rust-lang.org/std/sync/atomic/enum.Ordering.html) · [Rust thread::scope](https://doc.rust-lang.org/std/thread/fn.scope.html)

```rust
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use std::thread;

fn main() {
    let data = AtomicUsize::new(0);
    let ready = AtomicBool::new(false);

    thread::scope(|scope| {
        scope.spawn(|| {
            data.store(42, Ordering::Relaxed);
            ready.store(true, Ordering::Release);
        });
        scope.spawn(|| {
            while !ready.load(Ordering::Acquire) {
                thread::yield_now();
            }
            assert_eq!(data.load(Ordering::Relaxed), 42);
        });
    });
}
```

读方只可能从唯一一次 Release 读到 `true`。这条同步边把写 `data` 和读 `data` 排出先后，`data` 自身两次操作可用 Relaxed。如果把标志的两次操作也改成 Relaxed，这个全原子的例子仍可安全访问内存，但读到 `true` 时，语言不再保证 `data` 是 42。 [沿 happens-before 读同一个例子](./C++.md#acquirerelease-怎样把数据交给另一线程)

`thread::yield_now()` 在每次轮询未看到 `ready` 时，向操作系统表示当前线程愿意让出剩余的运行机会。调度器可以立即再次运行该线程，循环仍可能占用 CPU。读到发布值所需的同步来自 `Release` 和读到它的 `Acquire`。需要等待实际业务消息或维护多个字段时，可以用 channel 或锁。 [Rust `thread::yield_now`](https://doc.rust-lang.org/std/thread/fn.yield_now.html)

#### SPSC 环形队列怎样交接槽位

SPSC（Single Producer, Single Consumer）让一个端点入队、另一个端点出队。按本例命名，生产者独写 `tail`，消费者独写 `head`。各方读取自己的游标时用 `Relaxed`，观察对方发布的进度时用 `Acquire`。

- **交出数据。** 生产者初始化 `slots[tail]`，再以 `Release` 推进 `tail`。消费者以 `Acquire` 确认有已发布元素，再取出 `slots[head]`。
- **归还槽位。** 消费者取走元素后以 `Release` 推进 `head`。生产者以 `Acquire` 确认空位后，才复用相应槽位。

`head == tail` 表示空，推进后的 `tail` 等于 `head` 表示满。数组有 `N` 个槽，留一格区分空和满，可用容量为 `N - 1`。满时 `try_push` 返还原值，由调用方决定等待、重试或背压。`#[repr(align(64))]` 在预期为 64 字节缓存行的机器上把两个高频游标分开。 [Linux 内核环形缓冲区，head/tail 的命名与本例互换](https://docs.kernel.org/core-api/circular-buffers.html#using-memory-barriers-with-circular-buffers) · [伪共享与对齐](./Computer-Architecture.md#伪共享为何让独立写入也争用)

`UnsafeCell` 允许通过共享引用访问内部槽位，`MaybeUninit<T>` 表示空槽还没有一个可读取的 `T`。讲义的核心代码把 `try_push(&self)` 和 `try_pop(&self)` 开放在一个 `Sync` 对象上，安全调用者就能让两个生产者写同一槽位。下面通过一次独占借用拆出一对端点，分别用 `&mut self` 串行化各端的调用。端点借用结束后，队列析构负责销毁尚未取出的元素。 [讲义 §2.3，SPSC 原语](../Learning-Materials/distributed-systems-for-loopx/生产级系统工程与大模型服务权衡讲义.md#23-双语言对照手抄原语一流式半包解析与异步取消安全python-vs-rust) · [UnsafeCell](https://doc.rust-lang.org/std/cell/struct.UnsafeCell.html) · [MaybeUninit](https://doc.rust-lang.org/std/mem/union.MaybeUninit.html)

```rust
mod spsc {
    use std::cell::UnsafeCell;
    use std::mem::MaybeUninit;
    use std::sync::atomic::{
        AtomicUsize,
        Ordering::{Acquire, Relaxed, Release},
    };

    #[repr(align(64))]
    struct PaddedIndex(AtomicUsize);

    pub struct SpscRing<T, const N: usize> {
        head: PaddedIndex,
        tail: PaddedIndex,
        slots: [UnsafeCell<MaybeUninit<T>>; N],
    }

    pub struct Producer<'a, T, const N: usize>(&'a SpscRing<T, N>);
    pub struct Consumer<'a, T, const N: usize>(&'a SpscRing<T, N>);

    // SAFETY: split grants a single endpoint per side. The two cursors
    // transfer an initialized slot, then its free space, across threads.
    unsafe impl<T: Send, const N: usize> Sync for SpscRing<T, N> {}

    impl<T, const N: usize> SpscRing<T, N> {
        pub fn new() -> Self {
            assert!(N >= 2);
            Self {
                head: PaddedIndex(AtomicUsize::new(0)),
                tail: PaddedIndex(AtomicUsize::new(0)),
                slots: std::array::from_fn(|_| UnsafeCell::new(MaybeUninit::uninit())),
            }
        }

        pub fn split(&mut self) -> (Producer<'_, T, N>, Consumer<'_, T, N>) {
            (Producer(self), Consumer(self))
        }
    }

    impl<T, const N: usize> Producer<'_, T, N> {
        pub fn try_push(&mut self, value: T) -> Result<(), T> {
            let ring = self.0;
            let tail = ring.tail.0.load(Relaxed);
            let next = (tail + 1) % N;
            if next == ring.head.0.load(Acquire) {
                return Err(value);
            }
            // SAFETY: this producer owns the free slot at tail.
            unsafe { (*ring.slots[tail].get()).write(value) };
            ring.tail.0.store(next, Release);
            Ok(())
        }
    }

    impl<T, const N: usize> Consumer<'_, T, N> {
        pub fn try_pop(&mut self) -> Option<T> {
            let ring = self.0;
            let head = ring.head.0.load(Relaxed);
            if head == ring.tail.0.load(Acquire) {
                return None;
            }
            // SAFETY: tail has published this slot. This consumer takes it once.
            let value = unsafe { (*ring.slots[head].get()).assume_init_read() };
            ring.head.0.store((head + 1) % N, Release);
            Some(value)
        }
    }

    impl<T, const N: usize> Drop for SpscRing<T, N> {
        fn drop(&mut self) {
            let mut head = *self.head.0.get_mut();
            let tail = *self.tail.0.get_mut();
            while head != tail {
                // SAFETY: the endpoints are gone. [head, tail) is initialized.
                unsafe { self.slots[head].get_mut().assume_init_drop() };
                head = (head + 1) % N;
            }
        }
    }
}
```

例如 `N = 3`，连续两次入队后满。消费者取走第一个元素并发布 `head`，生产者就可以继续入队。核对实现时，分别验收回绕后的 FIFO 顺序、满时返还原值，以及销毁队列时留下的非 `Copy` 元素只析构一次。

### `Mutex<T>`：锁保护的是临界区

`Mutex` 提供互斥访问：同一时刻只有一个执行者能拿到内部数据。

```rust
let state = self.state.lock().await;
```

如果这里使用 `tokio::sync::Mutex`，`.lock().await` 会在锁不可用时让当前 task 暂停，把执行权还给 runtime。

但“异步代码”不意味着必须使用异步 Mutex。Tokio 的建议是：

- 临界区很短，且不会跨 `.await`：可以考虑 `std::sync::Mutex`；
- 必须持锁跨异步 I/O：才可能需要 `tokio::sync::Mutex`；
- 对需要异步操作的复杂资源，专用 Actor + channel 往往比大锁更清晰。

核心检查项：

```text
拿锁以后，直到 guard 被 drop 之间，是否出现了 .await？
```

Rust 可以防止很多不安全内存访问，但不能自动消灭锁顺序错误、活锁、饥饿或所有死锁。

#### `lock_owned()`：把锁的所有权本身交给后台 task

普通 `mutex.lock().await`（`tokio::sync::Mutex`）返回的 guard 是**借用**：它持有 `&Mutex<T>`，生命周期绑定当前函数作用域。`tokio::spawn` 要求 future 满足 `Send + 'static`，一个借用了局部 mutex 的 guard 跨不过这个边界。

```rust
let guard = scope_lock.lock_owned().await; // tokio::sync::OwnedMutexGuard

tokio::spawn(async move {
    // guard、path、payload 等局部值随 async move 一起进入 task
    append(path, payload, guard).await;
});
```

`lock_owned()` 的差异在所有权而不在锁本身：

- 它要求 mutex 是 `Arc<Mutex<T>>`，返回的 `OwnedMutexGuard` 自己持有那份 `Arc`，不再借用任何局部对象，因此满足 `'static`；
- `async move` 会把 guard 以及 append 所需的路径、载荷等局部值一起搬进 spawned task；即使外层 future 先被 drop，这些值仍由 child task 持有；
- task 结束时 guard drop，锁自动释放，语义和普通 guard 一致。

| 方式 | guard 持有什么 | 能否移入 `tokio::spawn` |
|---|---|---|
| `mutex.lock().await` | `&Mutex<T>`（借用） | 不能，借用有非 `'static` 生命周期 |
| `arc.lock_owned().await` | `Arc<Mutex<T>>`（所有权） | 可以，guard 自身是 `'static` 所有权值 |

注意：

- `lock_owned()` 是 `tokio::sync::Mutex` 的 API；`std::sync::Mutex` 没有等价形式，跨 task 持锁一般要自己组合 `Arc` + 合适的封装；
- `Arc<Mutex<T>>` 是“共享所有权 + 互斥访问”，移入 task 的只是当前这把 guard，mutex 本身仍可被其他持有 `Arc` 的代码使用；
- `lock_owned()` 不改变“该不该持锁”的判断：临界区覆盖到哪一步、是否跨 `.await`，仍由任务内何时 drop 决定。

### `Cell<T>`：单任务内部可变性

`Cell<T>` 提供 interior mutability：即使只有共享引用，也可以读取或替换内部值。

```rust
use std::cell::Cell;

struct RequestBudget {
    remaining: Cell<usize>,
}

impl RequestBudget {
    fn consume(&self) -> bool {
        let remaining = self.remaining.get();
        if remaining == 0 {
            return false;
        }
        self.remaining.set(remaining - 1);
        true
    }
}
```

这里 `consume` 只拿到 `&self`，仍能修改计数。`Cell` 适合 `usize`、`bool` 等小型 `Copy` 值，以及能保证状态只由一个线程或一个逻辑 task 独占访问的场景。

它不是轻量版 `Mutex`：`Cell` 不是 `Sync`，不能直接让多个线程并发共享；也不能像普通引用一样借出内部字段。需要跨 task / 线程共享时，通常使用 `Mutex`、原子类型或 Actor。

### `Box<T>`：缩小大型 enum 的外层尺寸

Rust 的 enum 通常要能在原地容纳最大的 variant，再加上用于区分 variant 的 discriminant：

```rust
struct ActiveRuntime {
    buffers: [u8; 4096],
}

enum RuntimeMode {
    Disabled,
    Active(Box<ActiveRuntime>),
}
```

若直接写成 `Active(ActiveRuntime)`，每个 `RuntimeMode` 都要按大型 variant 预留空间，即使当前值是 `Disabled`。改成 `Box<ActiveRuntime>` 后，`Active` payload 只在 enum 内保存固定大小的 heap pointer，不再内嵌整个大对象；大对象在真正构造 `Active` 时才分配。

这也是 Clippy `large_enum_variant` 常见修法。代价是一次 heap allocation 和一次指针间接访问；适合尺寸差异悬殊、创建频率低或生命周期长的 variant，不要为了“看到大 struct”就在高频路径机械装箱。

### `mem::replace`：从 `&mut` 借用中 move 大对象

`item` 是 `&mut MessageContent` 时，Rust 不允许直接把 enum 值从借用里 move 出来。需要先放入一个临时合法值，再取走原值所有权：

```rust
let original = std::mem::replace(item, MessageContent::Text(Text::new("")));
*item = self.project_user_content(original);
```

- `mem::replace` 取得原值 ownership，并按值 `match` 处理——能直接移动大块 payload（如 Base64 / URL），避免 clone 整个结构；
- 与 `Option::take` 的区别：`take` 是 `Option` 专用、原位留 `None`；`mem::replace` 是任意类型通用、原位放你指定的替换值；
- 逐 block 替换时保持原顺序；多个来源要聚合成单一 tool identity 时，用一条占位文本（保留 id / call_id）代替散落的媒体块。

## 异步 Rust：Future、Tokio 与任务

### `async` / `.await`：Future、暂停点与执行顺序

`async fn` 调用后返回 Future。Future 需要被 `.await` 或由 executor poll，里面的异步工作才会推进。

```rust
let events = store.load(session_id).await?;
```

`.await?` 解析为 `(store.load(session_id).await)?`，类型变化是：

```text
Future<Output = Result<T, E>>
  -- .await --> Result<T, E>
  -- ? ------> T，或遇到 Err(E) 时从当前函数提前返回
```

可以按顺序读成：

1. 调用 `load`，得到 Future；
2. `.await` 等待 Future 完成，等待期间当前 task 可以让出执行权；
3. 得到 `Result<Vec<Event>, StoreError>`；
4. `?` 在 `Err` 时提前返回，在 `Ok` 时取出列表。

`.await` 不是创建新线程，也不等于自动并行。下面两次调用仍然是串行的：

```rust
let a = load_a().await?;
let b = load_b().await?;
```

如果两者相互独立，才可能用 `tokio::join!` 等方式并发等待；名称后的 `!` 表示它是宏调用。

### `Box::pin` / `BoxFuture`：给大型 async 状态机建立固定边界

#### `async fn` 会编译成具体 Future 状态机

下面的 dispatcher 看起来只是一个 `match`：

```rust
async fn handle(
    &self,
    command: Command,
) -> Result<EventBatch, DispatchError> {
    match command {
        Command::Create(command) => {
            self.create(*command).await
        }
        Command::Update(command) => {
            self.lookup(&command.id)
                .await?
                .refresh(command)
                .await
        }
        Command::Execute(command) => {
            self.execute(command).await
        }
    }
}
```

编译器会将它转换成一个匿名状态机，概念上近似：

```rust
enum HandleFuture {
    Start,
    Creating(CreateFuture),
    Updating {
        lookup: LookupFuture,
        command: UpdateCommand,
    },
    Refreshing(RefreshFuture),
    Executing(ExecuteFuture),
    Done,
}
```

Future 需要保存：

- 当前执行到哪个 suspension point；
- 跨 `.await` 仍然存活的局部变量；
- 当前正在等待的子 Future；
- `match` 当前进入了哪个分支。

状态机的尺寸通常接近**最大状态/分支的尺寸，加上 discriminant 与 alignment**，不是所有分支简单相加。但只要某个分支包含很大的子 Future、跨 `.await` 的大对象或很深的 async 调用组合，整个 dispatcher Future 都可能变大。

这和递归导致的“调用栈越来越深”不同：

```text
递归栈溢出：
  同一个调用不断增加 stack frame

大型 Future：
  单个编译期状态机本身很大
  + 构造、移动、poll 时仍可能使用线程栈
  + 外层 async 状态机还可能继续内嵌它
```

async 不等于“不使用栈”。Future 最终可能存放在 task allocation 或其他 heap 对象中，但创建它、把它交给 runtime、poll 它以及执行 poll 内部的同步代码仍会使用线程栈。精确 placement 会受编译器优化和 runtime 实现影响，不能只靠源码形状下绝对结论。

#### 分支级装箱

可以把异构分支在 dispatcher 边界统一成 `BoxFuture`：

```rust
use futures::future::BoxFuture;

type DispatchFuture<'a> =
    BoxFuture<'a, Result<EventBatch, DispatchError>>;

fn dispatch(
    &self,
    command: Command,
) -> DispatchFuture<'_> {
    match command {
        Command::Create(command) => {
            Box::pin(self.create(*command))
        }
        Command::Update(command) => {
            Box::pin(async move {
                self.lookup(&command.id)
                    .await?
                    .refresh(command)
                    .await
            })
        }
        Command::Execute(command) => {
            Box::pin(self.execute(command))
        }
    }
}

async fn handle(
    &self,
    command: Command,
) -> Result<EventBatch, DispatchError> {
    self.dispatch(command).await
}
```

同步的 `dispatch` 先选择分支，每个分支立即返回同一种固定大小的 boxed handle。外层 `handle` 只需保存一个 `BoxFuture`，不再把所有 command 的具体 Future 状态合进自己的匿名类型。

关键不是“代码里出现了 Box”，而是：

> **type erasure / heap indirection 边界是否早于那个巨型组合状态机。**

如果先构造完整的巨大 dispatcher Future，再在更外层装箱，调用者拿到的确实是固定大小指针，但 dispatcher 自身的具体状态、heap allocation 大小以及构造过程仍然存在。分支级装箱直接阻止多个大型分支继续合并成同一个内联状态机。

#### 逐层读懂 `BoxFuture`

`futures::future::BoxFuture<'a, T>` 大致等价于：

```rust
use std::future::Future;
use std::pin::Pin;

type BoxFuture<'a, T> =
    Pin<Box<dyn Future<Output = T> + Send + 'a>>;
```

| 组成 | 解决的问题 |
|---|---|
| `Future<Output = T>` | 描述异步计算完成后产出什么 |
| `dyn Future` | 擦除具体 Future 类型，让不同分支返回同一种接口 |
| `Box<...>` | 把具体状态放到 heap；外层持有固定大小的指针 |
| `Pin<...>` | poll 开始后保持 Future 内部地址稳定 |
| `Send` | 允许 Future 随 task 在线程之间移动 |
| `'a` | Future 可以借用外部对象，但不能活得比这些借用更久 |

`Box` 与 `dyn` 不完全是一回事：

```text
Box<F>
  -> F 放在 heap
  -> F 的具体类型仍然保留

Box<dyn Future<...>>
  -> Future 放在 heap
  -> 具体类型同时被擦除，通过 vtable 动态分发 poll
```

`Box::pin(value)` 可以理解为“在 heap 上放置 value，并得到 `Pin<Box<T>>`”。普通 `Box::new(value)` 只负责 heap allocation，不自动提供 pinned API。

#### 为什么 Future 需要 `Pin`

`Future::poll` 的接收者形态是：

```rust
fn poll(
    self: Pin<&mut Self>,
    context: &mut Context<'_>,
) -> Poll<Self::Output>;
```

编译器生成的 async 状态机可能包含跨 `.await` 的内部引用，因此一旦开始 poll，随意移动内部对象可能让引用失效。`Pin` 保证的是 **被 pin 的 Future 本体不再随意换地址**：

- `Pin<Box<F>>` 中的 Box 指针变量仍可以移动；
- heap 上的 `F` 保持稳定地址；
- `Pin` 不表示 Future 不能 drop，也不表示 task 不能取消。

#### `Send` 与 `'a`

```rust
fn dispatch(&self, command: Command) -> BoxFuture<'_, Result<...>>
```

- `'_` 通常由编译器从 `&self` 推断：返回的 Future 借用了当前 dispatcher；
- 调用者不能让这个 Future 活得比 dispatcher 更久；
- `Send` 要求所有跨 `.await` 保留下来的捕获值都满足相应线程安全条件；
- 如果 Future 只能在单线程 executor 上运行，可以使用不要求 `Send` 的 `LocalBoxFuture`。

看到“future cannot be sent between threads safely”时，重点检查跨 `.await` 的 `Rc`、`RefCell`、非 `Send` guard 或 trait object；问题不一定出在 `.await` 本身。

#### `async move` 解决捕获值所有权

```rust
Box::pin(async move {
    self.lookup(&command.id).await?.refresh(command).await
})
```

`move` 会把捕获的 `command` 所有权移入 Future，使它能跨多个 `.await` 保存。若捕获的是 `&self`，被 move 的只是这份引用，Future 的可存活时间仍受 `'a` 限制。

`async move` 不表示创建线程，也不表示自动移到 heap；heap allocation 来自外面的 `Box::pin`。

再看一个 detached task：

```rust
let task = async move {
    context.run(route(stream)).await;
    release(guard).await;
};

tokio::spawn(task);
```

这里发生了三层不同的 move：

```text
构造 async move block
  -> context / stream / guard 从外层局部变量移入 Future

调用 tokio::spawn(task)
  -> Future 自身移入 Tokio scheduler

Future 被 poll
  -> stream 按值传给 route
  -> guard 按值传给 release
```

可以把编译器生成的 Future 粗略想成一个匿名 struct：

```rust
struct SpawnedFuture {
    context: RequestContext,
    stream: EventStream,
    guard: Option<SessionGuard>,
    state: FutureState,
}
```

这不是实际展开代码，但能解释所有权：`async move` 创建 Future 时，非 `Copy` 的 `stream` 和 `guard` 已经成为这个 Future 的字段，因此外层不能再使用它们。

```rust
let task = async move {
    route(stream).await;
    release(guard).await;
};

// use_stream(stream); // 编译错误：stream 已被 move
tokio::spawn(task);
```

之所以常和 `tokio::spawn` 搭配，是因为普通 spawn 的约束近似为：

```rust
fn spawn<F>(future: F) -> JoinHandle<F::Output>
where
    F: Future + Send + 'static,
    F::Output: Send + 'static;
```

spawn 出的 task 可能比当前函数活得更久。若 Future 只借用当前栈上的 `stream` 或 `guard`，当前函数返回后引用就可能悬空；把值的所有权交给 Future 后，Future 活多久，这些值就活多久。

这里的 `'static` 不是“task 永远不释放”，而是 Future 内不能保存会提前失效的非 `'static` 借用。把一个 `&self` move 进去，移动的仍只是一份引用；若 `self` 不是 `'static`，照样可能无法 spawn。常见做法是先 clone 一个 `Arc<Self>`：

```rust
let runtime = Arc::clone(&runtime);
tokio::spawn(async move {
    runtime.run().await;
});
```

`async move` 对不同值的效果也不同：

| 外层值 | 捕获结果 |
|---|---|
| `String`、stream、lock guard | 非 `Copy`，所有权移入 Future |
| `u64`、`bool` 等 `Copy` 类型 | 复制一份值进入 Future |
| `Arc<T>` | Arc handle 被 move；想保留外层 handle，先 `Arc::clone` |
| `&T` | 引用本身被 move，底层 `T` 没有被 move；lifetime 约束仍存在 |

为什么 guard 必须跨第一个 `.await` 保存？因为它在 `route(stream).await` 完成后才会交给 `release`。编译器因此必须把 guard 留在 Future 状态机里跨越这个 suspension point。stream 则在开始执行 `route(stream)` 时进入 route Future；等待 route 完成期间，该子 Future 也由外层状态机保存。

最后还要区分 **move 与 cleanup**：move 只明确“谁拥有 guard”，不保证异步释放一定执行完。task 被 abort 时，Future 及尚未消费的字段会被 drop；但 `Drop` 不能 `.await`。重要锁通常仍需 Drop 兜底、lease timeout、作用域化 task 或显式 cancellation cleanup。

一句话：**`async move` 把任务运行所需的行李装进 Future，`spawn` 再把整件行李交给 runtime；其中非 `Copy` 值的原所有者随之失去使用权。**

#### `?` 返回的是哪一层

`?` 总是从它所在的最近函数、closure 或 async block 提前返回。

```rust
Box::pin(async move {
    let target = self.lookup(&command.id).await?;
    target.refresh(command).await
})
```

这里 `lookup` 失败时：

```text
boxed async block
-> 完成为 Err(error)
-> 外层 await 得到 Err(error)
-> 外层仍有机会记录 status、metrics 或执行统一清理
```

如果同一个 `?` 原本直接位于外层 `async fn`，它可能在外层状态更新前就提前返回。最终 `Result` 可以完全相同，但外围 observability 可能从“提前 drop”变成明确的 `"error"`。

因此机械搬移 `?` 时，除了比较返回值，还要检查：

- metrics / tracing guard；
- cleanup / restore；
- retry / fallback；
- cancellation 与 Drop 行为。

#### 取消语义

外层丢弃 `BoxFuture` 时，Box 中的具体 Future 也会被 drop。分支级装箱本身通常不会把任务变成 detached task，也不会改变为 fire-and-forget。

但是“drop 即取消”只保证 Rust 对象被析构，不保证外部副作用回滚。Future 在取消前可能已经写数据库、发请求或投递消息；这些操作仍要靠事务、幂等键、receipt 或补偿机制处理。

#### 代价与选择

| 方案 | 优点 | 代价/边界 |
|---|---|---|
| 直接内联 async `match` | 无额外 allocation，便于静态优化 | 分支多且 Future 大时，组合状态机可能膨胀 |
| 分支级 `BoxFuture` | 固定 dispatch 边界，类型统一，减小外层 Future | 每次一次 heap allocation + vtable dispatch |
| 自定义 enum / `Either` | 避免 heap allocation | 分支类型和状态仍显式进入 enum，代码复杂度上升 |
| 拆成多个独立 handler | 缩小每个函数职责与 Future | 仍要在最终 dispatch 边界统一类型 |
| 增大线程栈 | 可做诊断或临时缓解 | 容易掩盖 Future 形状问题，不是稳定修复 |

对于本来就会访问存储、网络、Actor 或工具的 command，一次 allocation 和动态分发通常远小于业务 I/O 成本。高频、低延迟、纯内存热路径则应先测量再决定。

#### 验证大型 Future 修复

不要只验证“正常功能还能跑”。更有诊断性的检查是：

1. 在接近生产默认的较小 worker stack 下运行完整路径；
2. 保留 negative control，证明修改前能稳定复现、修改后消失；
3. 使用 `std::mem::size_of_val(&future)` 辅助比较 Future 尺寸，但不要把编译器相关的精确字节数当长期 API；
4. 覆盖每个 dispatch 分支的成功与错误传播；
5. 检查取消、Drop guard 和 metrics label 是否发生变化；
6. 确认问题与输入数据量无关，避免把代码形状问题误判成“大请求”。

一句话：

> `Box::pin` 把 Future 放到稳定的 heap 地址；`dyn Future` 统一异构分支；`BoxFuture` 把两者连同 `Send` 和 lifetime 组合成固定的 async dispatch 边界。

### Tokio：Rust 异步程序的 runtime

> 来源：[Tokio Tutorial](https://tokio.rs/tokio/tutorial)、[Spawning](https://tokio.rs/tokio/tutorial/spawning)、[`select!`](https://tokio.rs/tokio/tutorial/select)、[`spawn_blocking`](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html)。

Rust 标准库定义了 `Future` 和 `.await` 的协议，但没有提供完整的异步执行器。**Tokio 是第三方异步 runtime**，主要面向高并发 I/O 程序，负责：

- 调度并反复 poll Future；
- 在 socket、timer 等资源就绪时唤醒 task；
- 提供异步网络、时间、channel、锁和进程 API；
- 管理 task、runtime thread 与 blocking thread pool。

```text
async fn                编译成 Future 状态机
Future                  描述“怎样继续”，自身不会主动运行
Tokio task              被 runtime 调度的 Future
Tokio runtime           executor/scheduler + I/O driver + timer
OS thread               runtime 用来实际执行 task 的线程资源
```

`#[tokio::main]` 可以粗略理解为：创建 Tokio runtime，再用它 `block_on(main())`。它不是 Rust `main` 函数天然支持 `.await`。

| API | 心智模型 | 是否创建独立 task |
|---|---|---|
| `future.await` | 当前 task 等一个 Future；等待时让出执行权 | 否 |
| `tokio::join!(a, b)` | 在当前 task 内交替 poll，等全部完成 | 否 |
| `tokio::select!` | 在当前 task 内等待多个分支，先完成者胜出，其余 Future 通常被丢弃 | 否 |
| `tokio::spawn(future)` | 把 Future 交给 scheduler 独立推进，返回 `JoinHandle` | 是 |
| `tokio::task::spawn_blocking(f)` | 把阻塞函数放进专用 blocking thread pool | 是，但不是普通 async task |

`spawn` 不等于创建 OS 线程。Tokio task 类似轻量级 green thread，可能在同一线程并发运行，也可能被多线程 runtime 移到其他 worker thread。`spawn` 后即使不 `.await JoinHandle`，task 仍会运行；丢弃 handle 只是失去结果、panic 和取消状态的观察入口。

```rust
#[tokio::main]
async fn main() -> anyhow::Result<()> {
    let a = tokio::spawn(load_a());
    let b = load_b().await?;
    let a = a.await??; // 第一层 Result 是 task join，第二层是 load_a
    use_both(a, b);
    Ok(())
}
```

两个常见边界：

- `join!` / `select!` 提供并发，不保证多核并行；分支仍在当前 task 上被轮流 poll。
- async task 中执行阻塞 I/O 或长时间 CPU 计算，会占住 runtime worker，拖慢其他 task。短期阻塞工作用 `spawn_blocking`；大量 CPU 计算通常交给 Rayon 或专用线程池。

一句话：**Rust 提供 Future 语言协议，Tokio 提供让 Future 持续向前运行的执行系统。**

#### `select!` 取消与半帧恢复

在 `tokio::select!` 中，未完成的分支若由这次调用拥有，就会随该次选择结束而被丢弃。外部持有并 pin 住的 Future 可以通过 `&mut` 参与选择，在下一轮继续 poll。关键证据是 Future 已消费了几字节，以及这部分进度存在哪里。半帧如果只在被丢弃的 Future 局部变量里，下一次读会从已经推进的字节流接起。 [Tokio `select!` 的取消安全与借用例子](https://docs.rs/tokio/latest/tokio/macro.select.html#cancellation-safety)

Tokio 的 `read` / `read_buf` 在尚未完成、分支输给其他等待项时，保证这次读取未消费输入。`read_exact` 和 `read_to_end` 可能分多次取得输入，取消后重建会丢失调用内部的进度。续读同一连接时，可用具备取消安全保证的 `read`，成功后立即把实际收到的字节交给连接拥有的解码器，再进行下一次 `.await`。两次读取分别得到 `ab` 和 `c\n` 时，解码器保留 `ab`，最终交付一条 `abc` 帧。 [Tokio `AsyncReadExt`](https://docs.rs/tokio/latest/tokio/io/trait.AsyncReadExt.html#method.read) · [Python 增量解码器与 `asyncio.wait`](./python.md#用增量缓冲解析字节帧)

#### RAII 配额守卫

RAII（Resource Acquisition Is Initialization）把资源的持有期绑定在对象的生命周期上。成功扣减额度后得到 `PermitGuard`，它用 `Arc<PermitPool>` 让同一个池活到归还发生，`n` 记住归还数量。池里有 3 个名额时，申请 2 个后剩 1 个。若期间没有其他申请，guard 析构后回到 3 个。 [讲义 §2.3，RAII guard](../Learning-Materials/distributed-systems-for-loopx/生产级系统工程与大模型服务权衡讲义.md#23-双语言对照手抄原语一流式半包解析与异步取消安全python-vs-rust)

```rust
mod permits {
    use std::sync::atomic::{
        AtomicUsize,
        Ordering::{Acquire, Relaxed, Release},
    };
    use std::sync::Arc;

    pub struct PermitPool {
        available: AtomicUsize,
    }

    pub struct PermitGuard {
        pool: Arc<PermitPool>,
        n: usize,
    }

    impl PermitPool {
        pub fn new(available: usize) -> Arc<Self> {
            Arc::new(Self {
                available: AtomicUsize::new(available),
            })
        }

        pub fn try_acquire(self: &Arc<Self>, n: usize) -> Option<PermitGuard> {
            let pool = Arc::clone(self);
            pool.available
                .fetch_update(Acquire, Relaxed, |free| free.checked_sub(n))
                .ok()?;
            Some(PermitGuard { pool, n })
        }
    }

    impl Drop for PermitGuard {
        fn drop(&mut self) {
            self.pool.available.fetch_add(self.n, Release);
        }
    }
}
```

`fetch_update` 把检查额度和扣减合为一次原子更新。额度不足时立刻返回 `None`。扣减与构造 guard 之间没有 `.await`，归还也只做一次同步的原子加法。申请成功时的 `Acquire` 若读自某次 `Release` 归还或其 release sequence，就把归还前的访问排在接手后访问之前。若另设阻塞等待队列，还要有唤醒协议。 [Rust 原子内存序](https://doc.rust-lang.org/std/sync/atomic/enum.Ordering.html)

正常退出、`?` 提前返回、panic 栈展开，以及由 Future 持有 guard 时丢弃该 Future，都沿 `Drop` 归还额度。`panic = "abort"` 直接终止进程。这个守卫管理本地额度，已经提交的外部效果按各自的事务、幂等和恢复协议处理。 [Rust 析构作用域](https://doc.rust-lang.org/reference/destructors.html) · [panic 栈展开](https://doc.rust-lang.org/reference/panic.html#unwinding) · [Tokio 异步取消](https://tokio.rs/tokio/tutorial/select#cancellation)

### Task-local：给一次异步调用链附加隐式上下文

`tokio::task_local!` 类似异步世界的 thread-local，但状态跟随 Tokio task，而不是绑定某条 OS 线程：

```rust
tokio::task_local! {
    static REQUEST_BUDGET: RequestBudget;
}

async fn run_with_budget(limit: usize) {
    let state = RequestBudget {
        remaining: Cell::new(limit),
    };

    REQUEST_BUDGET.scope(state, run_work()).await;
}
```

这里的 `static REQUEST_BUDGET` 定义的是一个全局可见的访问键，不是一份全进程共享的 `RequestBudget`；每次 `.scope(...)` 才为当前 task 安装具体值。

- `.scope(state, future)` 只在该 Future 执行期间安装状态，结束后自动移除；
- 嵌套 scope 会暂时遮蔽外层值，结束后恢复外层状态；
- task-local 不会因为 task 被调度到另一条 worker thread 就失效；
- 新 `tokio::spawn` 出来的独立 task 不会自动继承当前 task-local。

它适合 trace context、deadline、单次请求预算等横切状态，可以避免把参数穿过整条函数链。代价是依赖隐式上下文：若缺少 scope 会影响正确性，应显式报错或提供清楚的默认语义，不能悄悄绕过约束。

有限预算尤其要区分“已消费”“已耗尽”“根本没有 scope”三种状态：

```rust
#[derive(Debug)]
enum BudgetError {
    Exhausted,
    MissingScope,
}

fn consume_one() -> Result<(), BudgetError> {
    match REQUEST_BUDGET.try_with(|budget| budget.consume()) {
        Ok(true) => Ok(()),
        Ok(false) => Err(BudgetError::Exhausted),
        Err(_) => Err(BudgetError::MissingScope),
    }
}
```

`try_with` 不会在 scope 缺失时 panic，适合把调用方契约错误转成 typed error。若有限预算是安全或成本边界，`MissingScope` 应 fail closed；否则漏包一层 `.scope(...)` 就会把“最多 N 次”静默退化成无限。预算应在真实副作用前消费：上限为 N 表示最多发出 N 次，第 N+1 次在出网、写盘或启动进程前被拒绝。

### 同步 admission，异步 completion

异步 HTTP 服务不必在“全程同步等待”和“立即 spawn 后返回成功”之间二选一。更实用的边界是：**在请求内同步确认权威状态机是否接纳命令，接纳后的事件流再交给后台 task 推进。**

```rust
async fn dispatch(
    runtime: &Runtime,
    command: Command,
    guard: Option<SessionGuard>,
) -> Result<Accepted, PublicError> {
    let stream = match runtime.admit(command).await {
        Ok(stream) => stream,
        Err(RuntimeError::Rejected(message)) => {
            release(guard).await;
            return Err(PublicError::bad_request(message));
        }
        Err(error) => {
            release(guard).await;
            return Err(PublicError::internal(error.to_string()));
        }
    };

    let context = RequestContext::capture();
    tokio::spawn(async move {
        context.run(route(stream)).await;
        release(guard).await;
    });

    Ok(Accepted)
}
```

这里的 HTTP 成功承诺的是：

```text
命令已经通过 actor / state machine 的同步校验并被接纳
```

它不承诺整个事件流已经消费完，也不承诺所有下游观察者都已处理。这个边界适合“校验与内存状态变更很短，但事件持久化、广播或 SSE 推送可能较长”的命令。

`tokio::spawn` 通常要求被提交的 Future 满足 `Send + 'static`。`async move` 会把 `stream`、`guard` 和 context snapshot 的所有权移入新 task：

- 外层返回后，这些值仍由后台 task 持有；
- `guard` 被 move 后，外层不能再次释放它，所有权系统避免 double release；
- guard 的生命周期被自然延长到事件流处理结束；
- task-local 不会自动跨 `spawn`，需要显式 capture / restore。

设计时仍要问：锁是否真的应覆盖整个后台阶段。若锁只保护 admission，就应尽早释放；若同一 session 的 projection 必须在下一条命令前完成，才应把 guard 一起移入 task，持有到 canonical event 路由结束。错误路径也必须显式释放，不能只写成功路径。

一句话：**同步等待到“可以诚实回复成功”的最小权威边界，再把其余工作异步化。**

admission 的顺序决定「拒绝」会不会留下半状态：

```text
结构 / MIME / Base64 校验
→ materialization
→ capability admission
→ reserve active turn
→ 生成 UserMessage
→ persistence
```

在 capability admission 明确 Unsupported 时直接 fail closed：不占 active turn、不产生 canonical UserMessage、不调用 provider、不留半个 session turn。拒绝点越靠前，越不需要补偿逻辑。错误信息只含「model X 不支持 fresh input 媒体类型 image=1, video=1」，不含媒体源内容。

### 没有 `.await`，不自动等于 fire-and-forget

**Fire-and-forget 描述的是结果所有权**：调用方发起工作后，不等待最终完成，也不接收成功、失败或返回值。它不等于“没有 `.await`”，也不等于并发。

| 形态 | 实际语义 |
|---|---|
| 调用 `async fn` 但不 `.await` | Future 被创建后丢弃，函数体通常根本没有执行 |
| 调用同步函数但忽略 `Result` | 工作已经执行，只是失败被忽略 |
| `tokio::spawn(...)` 后丢弃 `JoinHandle` | detached task，最接近 fire-and-forget；结果、panic 和中断通常无人观察 |
| `send(...).await` 后立即返回 | 可能只确认“已入队”，不确认消费者已经处理 |

判断时不要只找 `.await`，而要问：**调用方究竟确认到了哪一层——任务已启动、已入队、已持久化、已送达，还是已处理？**

例如 `append(...).await?; publish(...); Ok(seq)` 至少确认主存储成功；是否确认旁路投递，要看 `publish` 是未被 poll 的 Future、同步发送、内部 spawn，还是会等待远端 ACK。

## 错误处理、`Option` 与重试

### `Result<T, E>`：只传播已经建模的错误

`Result` 是 enum：

```rust
enum Result<T, E> {
    Ok(T),
    Err(E),
}
```

例如：

```rust
Result<Vec<Message>, StoreError>
```

表达的是：

- `Ok(messages)`：成功拿到一个列表；
- `Err(error)`：发生了已建模的存储错误。

但 `Ok(vec![])` 仍属于 `Ok`。Rust 不会自动把空列表解释成异常。

#### `Result::map`：校验成功后再构造

来源：[Result::map](https://doc.rust-lang.org/std/result/enum.Result.html#method.map)、[and_then](https://doc.rust-lang.org/std/result/enum.Result.html#method.and_then)、[map_err](https://doc.rust-lang.org/std/result/enum.Result.html#method.map_err)。以下使用通用配置构造示例。

假设 `Config` 不实现 `Copy`，`validate(&self) -> Result<(), ConfigError>` 只借用配置，`Client::from_config(&ClientBuilder, Config) -> Client` 消费配置。`ClientBuilder` 的方法可以写成：

```rust
pub fn build(
    &self,
    config: Config,
) -> Result<Client, ConfigError> {
    config
        .validate()
        .map(|()| Client::from_config(self, config))
}
```

**先校验；成功才构造 `Client` 并包装成 `Ok(client)`，失败则直接返回 `Err(error)`。**逐段读：

| 语法 | 含义 |
| --- | --- |
| `pub fn build`、`&self` | 公开方法，共享借用当前 builder，不取得 builder 的所有权 |
| `config: Config` | 参数按值传入，配置所有权移进方法；即使校验失败，也不会自动退回给调用方 |
| `Result<Client, ConfigError>` | 成功值的类型是 `Client`，错误值的类型是 `ConfigError`；返回 `Ok(client)` 或 `Err(error)`，不同时返回二者 |
| `Result<(), ConfigError>` | 校验成功只返回单位值 `()`，没有额外数据；失败携带具体错误 |
| `.map(闭包)` | 把 `Result<T, E>` 变为 `Result<U, E>`：只把 `Ok` 中的 `T` 交给闭包，再包装返回的 `U`；`Err` 原样通过，闭包体不执行 |
| `\|()\| ...` | 闭包接收一个 `()` 参数，用单位模式匹配它；不同于无参闭包 `\|\| ...` |
| `Client::from_config(self, config)` | 调用类型的关联函数，返回 `Client`；函数名本身没有特殊语法含义 |

这里 `T = ()`、`U = Client`、`E = ConfigError`。方法体最后的表达式没有分号，所以整个 `map` 结果直接作为返回值；参数末尾的逗号只是允许的尾随逗号。

等价的显式分支是：

```rust
match config.validate() {
    Ok(()) => Ok(Client::from_config(self, config)),
    Err(error) => Err(error),
}
```

也可用下一节的 `?` 写成 `config.validate()?;`，随后 `Ok(Client::from_config(self, config))`。校验借用结束后，闭包再将配置移入构造函数；`map` 接受 `FnOnce`，支持这种至多调用一次的闭包，无需 `clone`。若校验本身按值消费非 `Copy` 配置，就不能照此再次使用它。

选择方法看返回类型：**转换成功值用 `map`，串联另一个返回 `Result` 的步骤用 `and_then`，转换错误用 `map_err`**。若构造函数也返回 `Result<Client, ConfigError>`，这里用 `and_then` 可避免 `map` 产生嵌套的 `Result<Result<Client, ConfigError>, ConfigError>`。

#### `?` 的展开

```rust
let events = archive.fetch(session_id).await?;
```

可以近似理解为：

```rust
let events = match archive.fetch(session_id).await {
    Ok(events) => events,
    Err(error) => return Err(StoreError::from(error)),
};
```

`?` 有两个效果：

1. `Ok(value)`：取出 `value`，继续执行；
2. `Err(error)`：提前返回，并通过 `From` / `Into` 转成当前函数的错误类型。

它不会记录日志、重试或 fallback。是否做这些动作，仍由业务控制流决定。

#### 空结果 fallback 的真值表

```rust
let archived = archive.fetch(session_id).await?;

if !archived.is_empty() {
    return Ok(archived);
}

cache.load(session_id).await
```

| Archive 结果 | 行为 |
|---|---|
| `Err(error)` | `?` 立即向上返回，不执行 fallback |
| `Ok(non_empty)` | 直接返回归档结果 |
| `Ok(empty)` | 执行 cache fallback |
| Archive `Ok(empty)` + Cache `Ok(empty)` | 整体返回 `Ok(empty)` |

这说明“请求失败”和“请求成功但没有数据”是两条完全不同的控制流。

#### 恢复失败时，返回哪一个错误是一项 API 契约

```rust
match recover().await {
    Ok(value) => Ok(value),
    Err(recovery_error) => {
        tracing::warn!(?recovery_error, "recovery failed");
        Err(original_error)
    }
}
```

这段代码记录了恢复错误，却向调用方返回原始错误。它可能是刻意兼容旧契约，也可能遮蔽了更直接的失败原因。Rust 只保证返回类型正确，不会替系统判断哪个错误更重要。

设计恢复、fallback 或多层错误转换时，要明确：调用方看到哪个 canonical error code，次要原因是否进入 `source` / error chain，日志与对外错误是否保持一致。

#### 错误分类是事实，重试是策略

底层错误类型应描述“发生了什么”，恢复策略再决定“是否重试、等多久、最多几次”：

```rust
use std::time::Duration;

trait CodedError {
    fn code(&self) -> &'static str;
}

enum CallError {
    HttpStatus(u16),
    RemoteCode(String),
    OutputTruncated,
    Fatal(Box<dyn CodedError + Send + Sync>),
}

struct RetryDecision {
    delay: Duration,
    stable_code: String,
}
```

不要把“HTTP 错误都重试三次”硬编码在 enum 的转换里。更稳的流程是：先从 response body、HTTP status、transport error 等生成有优先级的候选 code，再由配置匹配最具体规则；例如明确的瞬时远端错误可以覆盖宽泛的 `403`，而普通认证/授权失败应快速失败，因为原样重放请求和认证输入不会改变结果。

候选 code 的顺序本身就是策略的一部分，可用 `find_map` 表达“第一个命中的最具体规则”：

```rust
fn select_retry_rule<'a>(
    candidates: impl IntoIterator<Item = &'a str>,
    rules: &'a std::collections::HashMap<String, RetryDecision>,
) -> Option<&'a RetryDecision> {
    candidates.into_iter().find_map(|code| rules.get(code))
}
```

调用方应按“远端稳定 code -> 具体协议状态 -> 状态类别 -> 默认规则”构造 `candidates`。这里不是“哪条规则优先级数字更大”，而是**候选事实先排好序，再取第一条已配置规则**；改动候选顺序会直接改变恢复语义，必须有覆盖冲突情形的测试。

多层 retry 还应共享“真实动作计数”，而不是每层各自重新计数。可以先把不同恢复原因归一成决策，再由唯一外层循环执行下一次动作：

```rust
enum RetryAction {
    RepeatAfter(Duration),
    RetryWith(String),
    Stop,
}

for physical_attempt in 1..=max_attempts.get() {
    let result = invoke(&input).await; // 每到这里一次，才算一次真实尝试

    match classify(result, physical_attempt).await? {
        RetryAction::RepeatAfter(delay) => tokio::time::sleep(delay).await,
        RetryAction::RetryWith(next_input) => input = next_input,
        RetryAction::Stop => break,
    }
}
```

若“结果不合格最多 3 次”和“远端故障最多 3 次”分别嵌套成两层循环，最坏会执行 9 次。共享物理计数后，两种 retry 只是消耗同一个额度的不同原因；日志也应同时记录 `physical_attempt` 与具体 `retry_cause`。

`Fatal(Box<dyn CodedError ...>)` 这类 variant 还可以让跨 crate 包装保留内部稳定 code，同时把 public message 继续映射成统一的脱敏错误。稳定 code、日志文本和公开协议是三个不同表面：保留 code 不等于向外暴露内部 message。

#### `binding @ pattern`：匹配 variant，同时保留整个值

```rust
fn to_public_error(error: RuntimeError) -> PublicError {
    match error {
        rejected @ RuntimeError::InvalidRequest { .. } => {
            PublicError::bad_request(rejected.to_string())
        }
        other => PublicError::internal(other.to_string()),
    }
}
```

`rejected @ RuntimeError::InvalidRequest { .. }` 同时做两件事：

1. 确认值属于 `InvalidRequest` variant；
2. 把完整的 `RuntimeError` 值绑定为 `rejected`，右侧仍可调用其方法或整体传走。

若只需要判断而不使用整个值，可以写 `RuntimeError::InvalidRequest { .. }`；若要拆字段，可以写 `error @ RuntimeError::InvalidRequest { code, .. }`。这种写法适合在模块边界做 typed error projection，例如把请求拒绝映射为 4xx，把内部持久化或执行失败映射为 5xx。

### `Option<T>`：表达缺失，不表达缺失原因

`Option` 也是 enum：

```rust
enum Option<T> {
    Some(T),
    None,
}
```

例如：

```rust
Option<ThreadId>
```

只能表达：

- `Some(thread_id)`：有 thread ID；
- `None`：没有 thread ID。

它不能表达：

- 这是一个尚未分配 thread 的新会话；
- thread 数据丢失；
- thread 正在迁移；
- thread 被主动释放。

当“为什么没有值”会改变业务行为时，应该定义更具体的 enum。

#### 同时匹配多个 `Option`：把覆盖规则写成真值表

当两个可选输入共同决定结果时，直接匹配 tuple 往往比连续 `map` / `or_else` 更清楚：

```rust
fn resolve_scope(
    configured: Option<Scope>,
    requested_path: Option<&String>,
) -> Option<Scope> {
    match (configured, requested_path) {
        (Some(mut scope), Some(path)) => {
            scope.current = Some(path.clone());
            Some(scope)
        }
        (Some(scope), None) => Some(scope),
        (None, Some(path)) => Some(Scope::single(path.clone())),
        (None, None) => None,
    }
}
```

四个 match arm 就是一张完整真值表，编译器会检查四种组合是否穷举。这里的所有权细节是：

- `configured` 按值进入 tuple，`Some(mut scope)` 取出并拥有 `scope`，因此可以修改再返回；
- `requested_path: Option<&String>` 只借用请求字段；常见来源是 `request.path.as_ref()`；
- `path.clone()` 把 `&String` 指向的字符串复制成新的 `String`；
- 若用 `request.path.map(...)`，会消费该 `Option<String>`，后面不能再整体借用相应字段。

连续的 `requested.map(...).or_else(|| configured)` 表达的是“请求值优先，配置只兜底”。如果真正语义是“配置定义稳定边界，请求只覆盖其中一个字段”，这种链式写法虽然类型正确，却会把业务合并规则写错。

#### `Option::take()`：移出旧值，并在原位留下 `None`

[`Option::take`](https://doc.rust-lang.org/std/option/enum.Option.html#method.take) 接收 `&mut Option<T>`，返回原来的 `Option<T>`，同时把原位置改成 `None`：

```rust
struct RuntimeState {
    active_job: Option<Job>,
}

fn finish_job(state: &mut RuntimeState) -> Option<Job> {
    state.active_job.take()
}
```

```text
调用前：active_job = Some(job)
返回值：Some(job)
调用后：active_job = None
```

它近似等价于：

```rust
std::mem::replace(&mut state.active_job, None)
```

当只有 `&mut self` 时，不能直接把非 `Copy` 字段移出去，因为那会让被借用的 struct 留下未初始化洞；`take()` 用合法的 `None` 当占位值，因此可以安全转移所有权，也不需要 clone。

常见用途是一次性消费状态：

```rust
if let Some(sender) = self.pending_sender.take() {
    let _ = sender.send(result); // sender 最多被消费一次
}
```

| 写法 | 效果 |
|---|---|
| `option.as_ref()` | 借用内部值，原处不变 |
| `option.clone()` | 复制一份，原处不变，要求 `T: Clone` |
| `option.take()` | 移出内部值，原处变成 `None` |
| `option.replace(new)` | 移出旧值，原处变成 `Some(new)` |

注意：`take()` 后若后续操作失败，原字段也已经是 `None`；需要事务语义时，要么先完成所有可能失败的校验，要么在失败分支把值放回去。它本身也不提供并发原子性；共享状态仍需 Actor 独占、`Mutex` 或其他同步边界。

#### `Option<NonZeroUsize>`：让配置中的非法状态无法表达

```rust
use std::num::NonZeroUsize;

struct RetryPolicy {
    max_attempts: Option<NonZeroUsize>,
}
```

这可以定义成：

- `None`：不设上限；
- `Some(n)`：上限是一个严格大于 0 的整数；
- `0`：不能成为 `NonZeroUsize`。`NonZeroUsize::new(0)` 会返回 `None`，反序列化为该类型时通常直接报配置错误。

相比用裸 `usize` 再约定“0 表示关闭还是无限”，这种组合把歧义移出 runtime。原则是：能用标准类型表达的不变量，不要只写在注释和 `if` 中。

`NonZeroU32`、`NonZeroUsize` 还把 `0` 留作 niche，`Option<NonZeroU32>` 因而不需要额外保存一个 `Some / None` discriminant。这个布局优化是额外收益，首要价值仍是让非法状态无法表达。

`Option<NonZeroUsize>` 也适合表达“尚未进入某类重试 / 已进入第 n 次重试”：

```rust
let mut retry_index: Option<NonZeroUsize> = None;
retry_index = Some(NonZeroUsize::MIN); // 第一次针对性重试，值为 1
```

这里 `None` 与 `Some(1)` 是不同业务状态，没必要再约定 `0` 是特殊哨兵。递增计数时仍应使用 `checked_add` 或 `saturating_add`，明确溢出策略。

有上限的连续计数可以直接把“递增失败或超过上限”都表达成 `None`：

```rust
use std::num::NonZeroU32;

fn next_attempt(
    previous: Option<NonZeroU32>,
    limit: NonZeroU32,
) -> Option<NonZeroU32> {
    match previous {
        None => Some(NonZeroU32::MIN),
        Some(value) => value.get().checked_add(1).and_then(NonZeroU32::new),
    }
    .filter(|attempt| *attempt <= limit)
}
```

#### `Option::filter()`：满足条件才保留 `Some`

`Option::filter` 的作用是：`Some(value)` 只有满足条件才保留，否则变成 `None`；原本是 `None` 时仍然是 `None`。

```rust
.filter(|attempt| *attempt <= limit)
```

逐段读：

- `|attempt| ...` 是一个闭包；
- `Option::filter` 把内部值的引用传给闭包，所以 `attempt` 的类型是 `&NonZeroU32`；
- `*attempt` 对引用解引用，得到 `NonZeroU32` 值。这里的 `*` 不是乘法；
- `*attempt <= limit` 为 `true` 时保留 `Some(attempt)`，为 `false` 时返回 `None`。

它大致等价于：

```rust
let candidate = match previous {
    None => Some(NonZeroU32::MIN),
    Some(value) => value.get().checked_add(1).and_then(NonZeroU32::new),
};

match candidate {
    Some(attempt) if attempt <= limit => Some(attempt),
    Some(_) | None => None,
}
```

由于 `NonZeroU32` 实现了 `Copy`，`*attempt` 得到的是一次轻量复制，不会把值从 `Option` 中非法移走。也可以写成更显式的整数比较：

```rust
.filter(|attempt| attempt.get() <= limit.get())
```

这里的两个 `None` 语义不同但处置相同：整数无法继续递增，或下一次已经超过业务上限。若调用方需要区分原因，应把返回值扩成专门的 enum，而不是继续叠 `Option`。

#### `Option<Result<T, E>>::transpose()`：可选动作也可能失败

```rust
let rendered: Result<Option<String>, RenderError> = retry_index
    .map(|index| render_retry_guidance(index)) // Option<Result<String, E>>
    .transpose();                              // Result<Option<String>, E>

let rendered = rendered?;
```

[`transpose()`](https://doc.rust-lang.org/std/option/enum.Option.html#method.transpose) 的三种结果是：`None -> Ok(None)`、`Some(Ok(v)) -> Ok(Some(v))`、`Some(Err(e)) -> Err(e)`。它适合“某个分支可以不执行；一旦执行，仍可能失败”的控制流，避免手写嵌套 `match`。

当可选函数本身也可能返回“没有产物”时，类型会多套一层 `Option`：

```rust
let resolved: Option<serde_json::Map<String, serde_json::Value>> = remote
    .as_ref()
    .map(resolve_optional_fields) // Option<Result<Option<Map<...>>, E>>
    .transpose()?                 // Option<Option<Map<...>>>
    .flatten();                   // Option<Map<...>>
```

逐步看类型比背调用链更可靠：

| 操作 | 类型 |
|---|---|
| `as_ref()` | `Option<&RemoteConfig>`，借用而不移动原值 |
| `map(resolve_optional_fields)` | `Option<Result<Option<Map<...>>, E>>` |
| `transpose()` | `Result<Option<Option<Map<...>>>, E>` |
| `?` | 遇到 `Err` 提前返回，否则取出 `Option<Option<_>>` |
| `flatten()` | 只压平一层：`Option<Option<T>> -> Option<T>` |

另一个常见收尾是 [`bool::then_some`](https://doc.rust-lang.org/std/primitive.bool.html#method.then_some)：

```rust
Ok((!resolved.is_empty()).then_some(resolved))
```

条件为真时得到 `Some(resolved)`，否则得到 `None`。`then_some(value)` 会立即求值 `value`；若构造值很昂贵，应使用惰性的 `condition.then(|| build_value())`。

#### `as_deref().unwrap_or(...)`：借用可选的拥有型值，否则借用 fallback

```rust
let generated: Option<String> = maybe_render();
let fallback: &str = "default";

let selected: &str = generated.as_deref().unwrap_or(fallback);
```

类型变化是：

```text
Option<String>
  --as_deref()--> Option<&str>
  --unwrap_or()--> &str
```

`String` 是拥有数据的类型，`&str` 是借用视图。直接对 `Option<String>` 调用 `unwrap_or(fallback)` 会类型不匹配：`unwrap_or` 的两条分支必须同为 `String`；先 `as_deref()`，就能让已有字符串和 fallback 都以 `&str` 参与选择，不需要 clone 或分配。

等价的 `match` 是：

```rust
let selected: &str = match &generated {
    Some(value) => value.as_str(),
    None => fallback,
};
```

`selected` 可能借用 `generated` 内的字符串，也可能借用 `fallback`，因此二者都必须活到 `selected` 最后一次使用之后。`as_deref()` 也适用于其他实现了 `Deref` 的拥有型值，例如把 `Option<PathBuf>` 借成 `Option<&Path>`。

另外两个常见借用技巧：

- [`matches!(&value, Pattern)`](https://doc.rust-lang.org/std/macro.matches.html) 用引用做模式判断，不移动非 `Copy` 的错误值。
- [`include_str!`](https://doc.rust-lang.org/std/macro.include_str.html) 可以在编译期把 prompt / schema 模板嵌入二进制：缺文件会编译失败，部署时无需再携带外部模板；代价是模板变更必须重新编译，并应同步推进可观测的 prompt version。

## Trait、多态与领域类型

### Wire DTO 与 Kernel ADT：边界类型与领域类型的分工

两个词常出现在“外部协议 → 核心领域”的分层代码里。全称：**Wire DTO = Wire Data Transfer Object（线上传输的数据传输对象）**；**Kernel ADT = Kernel Algebraic Data Type（核心领域的代数数据类型）**。这里的 kernel 指核心业务内核/领域层，不是操作系统内核。

* **Wire DTO（Wire Data Transfer Object，传输边界的数据传输对象）**：直接由网络字节反序列化出来的类型，形状跟着外部协议走
  * 任务只是“忠实接住 wire 的每一种可能”：字段缺失、显式 `null`、未知枚举、错类型都可能出现
  * 判断合法性发生在 DTO 之后，而不是让整个 decode 因一个非法字段失败；前面 [Serde 三态字段](#serde-三态字段缺失合法与显式非法) 的 `FieldState<T>` 就属于这一层
* **Kernel ADT（Kernel Algebraic Data Type，核心领域的代数数据类型）**：进入核心逻辑后的领域模型，形状由业务语义决定
  * ADT = algebraic data type，泛指用 `struct`（积类型）和 `enum`（和类型）组合表达“一个值可能是哪几种形态”
  * 例如 `enum Command { Execute(ExecuteCommand), Stop }` 显式建模命令集合；领域层只处理已经合法、已经映射好的 ADT
  * 它不直接暴露 wire 的脏形状：`Option<Value>`、原始 JSON、未校验字段不应继续往下传
* 边界规则
  * 两层之间用 mapper / translation 转换：wire DTO → 校验/错误分类 → Kernel ADT
  * 错误分类发生在边界：“整体 JSON 无法解码”和“字段存在但非法”（如未知枚举值）应归成不同错误，而不是都变成内部错误
  * 反模式：把外部服务专用 JSON 塞进核心领域对象的通用 `metadata`；应该用独立字段或包装类型显式携带
  * 判断口诀：形状跟着“外部协议”走的是 DTO；形状跟着“业务不变式”走的是 ADT

### 用 enum 让业务状态显式化

空 `Vec<Event>` 同时表示“新会话”和“恢复失败”，说明返回类型太窄。

可以把结果改成：

```rust
enum RestoreSource {
    PrimaryArchive,
    FastCache,
}

enum HistoryLoadOutcome {
    FreshSession,
    Restored {
        source: RestoreSource,
        events: Vec<StoredEvent>,
    },
    MissingOnResume {
        archive_count: usize,
        cache_count: usize,
    },
}
```

函数签名变成：

```rust
async fn load_history(
    &self,
    intent: SessionIntent,
) -> Result<HistoryLoadOutcome, StoreError>
```

创建与恢复意图也不必用模糊 bool：

```rust
enum SessionIntent {
    Create,
    Resume,
}
```

调用方必须显式处理每种状态：

```rust
match outcome {
    HistoryLoadOutcome::FreshSession => start_fresh(),
    HistoryLoadOutcome::Restored { events, .. } => replay(events)?,
    HistoryLoadOutcome::MissingOnResume { .. } => {
        return Err(ResumeError::HistoryMissing);
    }
}
```

`match` 默认要求穷举所有 variant。以后增加 `PartiallyRestored` 时，遗漏处理的位置会在编译期暴露。若滥用 `_` 通配分支，则会削弱这种保护：

```rust
match error {
    ServiceError::Unavailable => PublicError::unavailable(),
    _ => PublicError::internal(),
}
```

加入新的 `ServiceError::BudgetExhausted` 后，这段代码仍能编译，但新错误会被静默降级成 `internal`。在错误码、状态机和协议转换等边界，优先显式列出 variant；只有“未来任何新值都确实应采用同一语义”时才使用 `_`。

三态还可以表达“事实未知”，这是 bool / 两态 `Option` 覆盖不了的第二类场景：

```rust
enum FeatureSupport {
    Supported,   // 可信事实源明确声明支持
    Unsupported, // 可信事实源给出完整非空声明，但没列出该模态
    Unknown,     // 字段缺省、空数组、身份没匹配上、老版本上游无信息
}
```

**兼容性支点：Unknown != Unsupported。** 假如把缺省误判成 Unsupported，上游还没下发新字段时，所有历史请求都会被突然拒绝。策略是：`Unknown` → 沿用旧行为先发给 provider；`Unsupported` → 确定性提前拒绝。未识别的新 literal 先规范化、去重并保留用于告警，而不是直接失败（前向兼容）。

转换示例：`input_features` 缺省或 `[]` → 全部 `Unknown`；`["text"]` → image / audio / video 全部 `Unsupported`；`["text", "image"]` → image `Supported`、audio / video `Unsupported`。可见「无信息」与「明确不支持」必须区分成两个 variant。

#### 带数据的枚举：状态与证据绑定

```rust
enum DocumentLookup {
    NoSelection,
    NotIndexed { chosen: DocumentKey },
    Found { entry: Box<IndexEntry> },
}
```

这是带数据的 enum（和类型）：一个值只能处于一种 variant；无数据分支直接写名称，有数据分支可用 `{ 字段: 类型 }` 表达具名 payload。这里分别表示“尚未选择文档”“已选文档但未找到索引”“已取得索引记录”（示例命名与领域均已替换）。

* **状态与必需数据一起构造**：`NotIndexed` 必须携带文档标识，`Found` 必须携带记录；比 `status + Option<key> + Option<entry>` 少了“成功却没有记录”等非法组合。
* **保留失败原因与已有信息**：两个未取得记录的状态仍可区分，调用方能分别提示选择、尝试补建索引，不必从空值猜原因。
* **匹配即解构**：`match &lookup` 中写 `DocumentLookup::Found { entry } => …`，即可借用该分支的数据；完整枚举各分支时，新增状态会触发遗漏检查。
* **大 payload 按需装箱**：`Box<IndexEntry>` 独占堆上记录，避免大型记录撑大整个枚举的内联尺寸；代价是分配和间接访问，详见 [Box](#boxt缩小大型-enum-的外层尺寸)。具体类型的 `Box<T>` 不涉及动态分派。

类型保证形态一致，记录是否真实、标识是否匹配仍需构造入口校验。枚举也不会自动限制状态转移顺序；若需要，只通过受控方法产生下一状态。

#### 配置解析：先按 variant 分流，再施加对应不变量

配置解析的两种做法对比：

* 反模式：把所有后端可能用到的字段塞进一个全可空 struct，`Option` 遍地，合法性靠运行时约定和散落检查；
* 推荐：用 enum 表达“配置是几种形态之一”，先 `match` variant 选择要解析的配置，只对相应 variant 施加它专属的不变量（示例命名已脱敏）：

```rust
enum StorageSpec {
    Memory,
    File(FileSpec),
    Remote(RemoteSpec), // 连接、集群等校验只发生在这一支
    Agent(AgentSpec),
}
```

* 类型本身保证：拿到 `RemoteSpec` 时，Remote 所需字段已经完成校验——不存在“字段没填、到使用点才发现”的运行时状态；
* 非法组合不可表达：无需在业务代码里检查“A 为 None 但 B 有值”这类跨字段组合；
* 演进友好：新增后端 = 新增一个 variant + 对应 spec；`match` 穷尽性强制所有分支处理新形态；
* 错误定位更精准：校验失败发生在对应 variant 的解析层，而不是全可空 struct 的各个使用点。
* 成本与边界：适合各 variant 字段差异大、不变量按类型区分的场景；若多种形态共享大量公共字段，先拆公共 base struct 再组合，不要为“一个类型装所有情况”牺牲类型安全。

### newtype：避免混用外观相同的 ID

多个 ID 都可能存成 `String`，但语义不同：

```rust
struct SessionId(String);
struct ThreadId(String);
struct ActorId(String);
```

这叫 newtype pattern。它让下面的误用无法通过类型检查：

```rust
fn load_session(id: &SessionId) { /* ... */ }

let thread_id = ThreadId("thread-1".to_string());
// load_session(&thread_id); // 类型不匹配
```

它特别适合区分：

- 外部逻辑会话；
- 进程内 Actor；
- Actor 内部 thread；
- 存储记录主键。

这些对象看起来都是 ID，却有不同生命周期和连续性语义。

### 具名 product：把相关值绑成不可拆分的一体

当两个值必须「一起走、一起变」时，用具名 struct 而不是 tuple：

```rust
struct RuntimeSnapshot {
    provider: Arc<ProviderSnapshot>,
    capability_catalog: Arc<[Capability]>,
}
```

为什么不用 `(Arc<ProviderSnapshot>, Arc<[Capability]>)`？tuple 容易在调用点按位置解构、分别传递给不同函数，之后产生「endpoint 已切到 B、能力表还停在 A」的半更新状态。具名 struct 把「二者不可拆分」变成类型语义，调用点必须整体携带。

判断标准：如果「只更新其中一个、另一个不跟着换」就是 bug，就把它们绑成 named product；如果只是临时一起传参、各自有独立生命周期，tuple 够用。

### 快照包装类型：私有字段、访问器与 `From`

一个加载动作可能同时返回“核心领域对象”和“只供某层使用的已解析附加数据”。不要为了省事把附加数据塞进通用 `metadata`；可以建立一个边界清晰的包装类型：

```rust
use serde_json::{Map, Value};

#[derive(Debug, Clone, PartialEq)]
struct LoadedConfig {
    core: CoreConfig,
    resolved_runtime: Option<Map<String, Value>>,
}

impl LoadedConfig {
    fn new(core: CoreConfig) -> Self {
        Self {
            core,
            resolved_runtime: None,
        }
    }

    fn core(&self) -> &CoreConfig {
        &self.core
    }

    fn resolved_runtime(&self) -> Option<&Map<String, Value>> {
        self.resolved_runtime.as_ref()
    }

    fn into_core(self) -> CoreConfig {
        self.core
    }
}

impl From<CoreConfig> for LoadedConfig {
    fn from(core: CoreConfig) -> Self {
        Self::new(core)
    }
}
```

这几种方法表达不同所有权语义：

- `core(&self) -> &CoreConfig`：只借用，不复制；包装对象之后还能继续使用。
- `resolved_runtime(&self) -> Option<&Map<...>>`：借用可选字段，避免 clone 整棵 JSON。
- `into_core(self) -> CoreConfig`：消费包装对象，直接把内部值 move 出来，不需要 clone。
- `impl From<CoreConfig>`：声明一种无歧义、不会失败的转换，同时自动获得反向书写形式 `let loaded: LoadedConfig = core.into();`。它不是 `as` 数值转换，也不会自动做业务校验。

私有字段让 crate 外调用方只能通过这些受控接口读取或消费状态。包装类型也把“核心对象”和“adapter 已解析附加值”的关系放进类型系统，避免依赖约定俗成的 JSON key 或 metadata side channel。

#### `into_*`：方法名即所有权契约

`into_*` 是 Rust 惯例：方法消费 `self`，完成所有权转移，而不是借用（示例命名已脱敏）：

```rust
let (head, tail, meta) = request.into_parts();
```

* `into_parts()` 把 `request` 拆成独立部分，同时消费原值；
* 拆出的各部分不再依赖原 `request` 的生命周期，原值已被 move，后续无法意外复用旧 `request`；
* 方法名本身就是 API 契约：`&self` / `&mut self` 的方法不会叫 `into_*`；看到 `into_` 就要意识到“这个值用完就没了”。

**为什么恢复重试路径要显式 clone**

如果恢复逻辑要构造“下一次 request”，而本轮 request 将被 `into_parts()` 消费，就必须在拆解前显式 clone 首轮状态：

```rust
let next_request = request.clone();
let (head, tail, meta) = request.into_parts();
```

* 这不是随意复制，而是 async retry 状态所有权的要求：重试需要保留构造下一次请求所需的原始状态，当前请求的所有权则转移给本轮执行；
* 判断方法仍是那句：看到 clone 先问“后面的哪次 move 迫使这里提前保留数据？”——这里是 `into_parts()` 的消费。

### trait 与 `dyn Trait`：隔离实现边界

trait 类似接口，描述多个类型共享的行为：

```rust
#[async_trait::async_trait]
trait EventStore: Send + Sync {
    async fn load(
        &self,
        session_id: &SessionId,
    ) -> Result<Vec<StoredEvent>, StoreError>;
}
```

不同实现可以是：

- 内存 store；
- 快速缓存；
- 远端归档；
- 测试 fake。

调用方只依赖：

```rust
Arc<dyn EventStore + Send + Sync>
```

`dyn EventStore` 是 trait object，使用运行时动态分派。它适合在启动配置或依赖注入时选择实现。

#### `Box<dyn Trait>`：拥有一个类型擦除后的值

```rust
trait CodedError {
    fn code(&self) -> &'static str;
}

enum RequestError {
    Fatal(Box<dyn CodedError + Send + Sync>),
}
```

- `dyn CodedError` 擦除具体错误类型，调用方只依赖 trait；
- `Box` 在 heap 上拥有该具体值，因此可以把不同大小的错误放进同一个 enum variant；
- `Send + Sync` 允许它跨线程移动并通过共享引用访问；
- 方法通过 vtable 动态分派。

这种边界常用于底层模块不应依赖所有具体错误类型、但又要保留稳定错误码的场景。上层可以委托内部对象提供 `code()`，再在对外 API 层映射成公开错误类别；Rust 不会自动完成委托或脱敏，这仍需要显式转换。

与泛型的区别：

```rust
struct Runtime<S: EventStore> {
    store: Arc<S>,
}
```

| 方式 | 分派 | 特点 |
|---|---|---|
| `S: EventStore` | 静态分派 | 编译期确定类型，便于内联，但会让类型向上传播 |
| `dyn EventStore` | 动态分派 | 运行时选择实现，边界稳定，但有 vtable 和 dyn compatibility 约束 |

一个进阶细节：原生 `async fn` 可以写在 trait 中，但含原生 async 方法的 trait 目前不能直接作为普通 trait object 使用。需要动态分派时，项目常用 `async-trait`，或显式返回 boxed Future。阅读项目时应先确认它采用哪一种。

#### 用 boxed Future 给 `dyn Trait` 定义异步方法

```rust
use std::{future::Future, pin::Pin, time::Duration};

type DynFuture<'a, T> =
    Pin<Box<dyn Future<Output = T> + Send + 'a>>;

trait RetryGate: Send {
    fn recoverable<'a>(
        &'a mut self,
        error: &'a CallError,
    ) -> DynFuture<'a, Option<Duration>>;
}
```

- 返回 boxed Future 后，每个实现可以产生不同的 async 状态机，调用方仍能持有 `Box<dyn RetryGate>`。
- `&'a mut self` 允许 gate 在一次调用后更新连续失败计数；独占借用保证同一个 gate 不会被并发修改。
- `error: &'a CallError` 与返回 Future 共用 `'a`，表示 Future 在完成前可以继续借用 gate 和错误，但不能活得比它们更久。
- `Send` 使 Future 能进入多线程 async runtime；若只运行在单线程或 WASM 环境，项目可能用不同的 boxed Future 别名。

这里的 `Option<Duration>` 是一个紧凑协议：`Some(delay)` 表示“批准重试，并等待这段时间”，`None` 表示“拒绝重试”，不是“立即重试”。如果以后还要表达“立即重试”“改写输入”“切换后端”等动作，应升级成显式 enum，避免继续给 `Option` 偷塞新语义。

这类接口适合依赖反转：领域模块只询问“宿主是否批准重试”，HTTP 分类、metrics 和 backoff 仍由宿主拥有。每次操作创建一个新的 stateful gate，可避免不同请求意外共享连续失败计数。

### 用 supertrait 组合两个能力：`trait A: B + C<X>`

一个类型常常要同时扮演两个角色：既对外**声明自己提供什么**，又能被**某类输入调用**。把两件事塞进一个 fat trait 会让“描述”和“执行”耦在一起；用 supertrait 可以把它们组合成一个稳定的角色契约：

```rust
/// 只负责“我提供哪些能力”
pub trait ComponentCatalog: Send + Sync {
    fn definitions(&self) -> &[Definition];
}

/// 只负责“用什么输入调用我”
pub trait Invoke<Input> {
    type Output;
    type Error;

    fn invoke(&self, input: Input) -> Result<Self::Output, Self::Error>;
}

/// 角色契约：可登记，且可用 CapabilityRequest 调用
pub trait CapabilityComponent: ComponentCatalog + Invoke<CapabilityRequest> {}
```

名字可以换成任何领域（能力表 / 工具表 / 处理器），形状不变：**一个没有方法的 trait，用 supertrait 把「静态描述」和「可调用性」绑成一个角色**。

要点：

- **supertrait 是约束，不是继承实现**：写 `impl CapabilityComponent for T` 的前提是 `T` 已经实现 `ComponentCatalog` 与 `Invoke<CapabilityRequest>`；组合 trait 本身可以没有任何方法，它在类型系统里的作用是「角色标记 + 约束打包」。
- **调用方只依赖需要的那一半**：管理台 / 序列化只需要 `&dyn ComponentCatalog`，执行器才需要 `Invoke<...>`，于是登记面和执行面可以各自演进。
- **泛型参数让调用协议可变**：`Invoke<SearchRequest>` 和 `Invoke<UpdateRequest>` 是两个不同的 trait，同一个类型可以分别实现；也可以用它表达「这个组件只接受这一类请求」。
- **契约收口**：需要完整角色时写 `T: CapabilityComponent`，不必在每个签名里重复 `T: ComponentCatalog + Invoke<CapabilityRequest>`；将来调整角色的组成只有一个地方要改。

给这个空 trait 提供实现有两种写法，且二者互斥：

```rust
// 1) blanket impl：任何同时满足两半的类型自动获得这个角色
impl<T> CapabilityComponent for T where T: ComponentCatalog + Invoke<CapabilityRequest> {}

// 2) 显式空 impl：由实现者自己声明“我承担这个角色”
impl CapabilityComponent for LocalRegistry {}
```

| 写法 | 好处 | 代价 |
|---|---|---|
| blanket impl | 新类型只要实现两半就自动符合角色，不用逐个补写 | 之后不能再为「已满足两个 supertrait 的类型」写显式 impl（coherence 冲突）；等于把角色的实现权交给约束本身 |
| 显式空 impl | 谁在哪个模块承担了这个角色一目了然，也能配合额外约束 | 每处都要多写一行，漏写不会被自动补齐 |

常见坑：

- **方法名冲突**：两个 supertrait 若有同名方法，调用时要写完全限定语法（如 `ComponentCatalog::name(&x)`）；在组合 trait 里再声明同名方法并不能消除歧义。
- **dyn 兼容性**：像 `Invoke<Input>` 这种带泛型参数的 trait，只有把参数具体化之后才可能作为 trait object 使用。要把不同实现放进同一个集合，通常还得在 dyn 类型里固定关联类型（`dyn Invoke<CapabilityRequest, Output = Value, Error = Err>`），并额外做一层类型擦除，把各实现的结果统一成公共响应类型。
- **可见性**：`pub trait` 的 supertrait 也必须对调用方可见；私有 supertrait 出现在公开接口上会触发 `private_bounds` / E0445 类错误。反过来，这个性质常被用来做 sealed trait：用私有 supertrait 把实现限制在本 crate 内。
- **扩展成本**：给组合 trait 新增一个 supertrait 属于破坏性变更，所有实现点都得同时具备新能力。因此组合 trait 适合表达稳定角色；试验性能力更适合放独立 trait，用 `where T: A + B<C>` 在需要处就地组合。

判断标准：这两个能力是否**总是成对出现**、并且希望调用方用一个名字表达这个完整角色？是，就用组合 trait；否，就保留两个独立 trait，按需写 `where` 约束——签名啰嗦一点，但不会凭空造出新的破坏性变更面。

### 转发 trait 实现：delegation impl 与 UFCS 消歧

组合体（把若干子组件打包在一起的结构体）对上层暴露某个能力，而能力实际由其中一个字段提供时，常见做法是写一个**转发实现**：不复制逻辑，直接把 trait 方法转给内部字段。

```rust
use futures::future::BoxFuture;
use crate::store::{Entry, EntrySeq, RecordStore, StoreError, StoredEntry};

/// 组合体：把若干子组件聚成一个对象对外使用
impl<E, P, B, S> RecordStore<E> for Composite<P, B, S>
where
    E: Entry,
    P: Send + Sync,
    B: Send + Sync,
    S: StoreComponent<E>,
{
    fn append<'a>(
        &'a self,
        scope: &'a str,
        entry: &'a E,
    ) -> BoxFuture<'a, std::result::Result<EntrySeq, StoreError>> {
        self.store.append(scope, entry)
    }

    fn load<'a>(
        &'a self,
        scope: &'a str,
    ) -> BoxFuture<'a, std::result::Result<Vec<StoredEntry<E>>, StoreError>> {
        self.store.load(scope)
    }

    fn clear<'a>(&'a self, scope: &'a str) -> BoxFuture<'a, std::result::Result<(), StoreError>> {
        // 显式指定“调用 RecordStore 的实现”，落在内部组件上
        RecordStore::<E>::clear(self.store.as_ref(), scope)
    }

    fn ping<'a>(&'a self) -> BoxFuture<'a, std::result::Result<(), StoreError>> {
        RecordStore::<E>::ping(self.store.as_ref())
    }
}
```

要点：

- **转发而不复制**：`append` / `load` 直接返回内部字段的 future。因为接口本身是 `fn -> BoxFuture`（而不是 `async fn`），内部产生的 future 可以原样传出，不需要再包一层 `async move { ... .await }`。
- **只约束用到的参数**：`E` 要满足 `Entry`，`S` 要满足 `StoreComponent<E>`；而 `P`、`B` 只是组合体的其它部分，只给 `Send + Sync`（它们要跨线程共享）。泛型结构体的定义处不必堆 bound，把约束放到真正需要的 impl / 方法上，类型才不会一路把约束传播给所有使用者。
- **`BoxFuture<'a, _>` 与借用生命周期**：`&'a self`、`&'a str`、`&'a E` 都会被返回的 future 捕获，所以 future 的生命周期参数必须是 `'a`。这正是上一节「用 boxed Future 给 `dyn Trait` 定义异步方法」的用法——`dyn RecordStore<E>` 能用，而原生 `async fn` 在这里不行。
- **UFCS 消歧，避免自己调自己**：

  ```rust
  RecordStore::<E>::clear(self.store.as_ref(), scope)
  ```

  这行等价于「把内部字段当作 `RecordStore<E>` 来调用」，而不是调用 `Composite` 自己的 `clear`。如果写成 `self.clear(scope)`，解析到的就是本 impl 自身，结果是无限递归（或意外的借用错误）。当同一个 trait 名可以在多个接收者上解析时，`Trait::<泛型>::method(receiver, args)` 这种完全限定语法（UFCS）是最直接的消歧手段。
- **`as_ref()` 决定分派方式**：`self.store.as_ref()` 把持有的组件（或智能指针）转成 `&dyn RecordStore<E>`，这一次调用才是动态分派。要读得准，需要确认组件类型提供了哪种转换：字段是 `Arc<dyn RecordStore<E>>` 时 `as_ref()` 来自 `Arc`；否则通常由组件 trait 通过 `AsRef<dyn RecordStore<E>>` 之类的约束提供。如果省略 `as_ref()`，`self.store.clear(...)` 走的就是泛型静态分派。
- **一个组合体可以服务多种条目类型**：trait 以 `E` 为参数（`impl<E, P, B, S> RecordStore<E> for Composite<...>`），因此同一个组合体可以为不同的 `E` 各实现一次，只要内部组件满足对应约束。
- **`std::result::Result` 写全路径**：当 crate 自己定义了 `Result<T>` 别名（只固定一个错误类型）时，公共 trait 签名里写全路径可以避免歧义，也让签名在任何上下文都能编译。

边界与代价：

- 转发 impl 让组合体与内部字段共享同一套语义：内部换实现，上层行为跟着变，所以要保证两边一致（错误类型、幂等性、顺序保证、清理范围）。
- trait 里若有默认方法，转发实现要逐个确认是否需要覆盖，否则默认实现可能绕过内部委托。
- 转发层会多一次动态分派（用 `dyn` 时），也在类型上多一层包装；它换来的是「上层只依赖组合体这一个名字」，以及替换内部实现时不改调用方。

与上一节的关系：supertrait 那节解决「内部字段如何声明自己具备完整角色」，这一节解决「组合体如何把该角色原样转出去」，两者常成对出现。

## Runtime 工程模式与验证

### Rust 中的 SQL：字符串、SQLx 与 SQLite 的分工

> 参考：Codex commit `9d87b771` 的 [`account_thread_goal_usage`](https://github.com/openai/codex/blob/9d87b771cebd0f80e4637e80c93b0d66b10d86c0/codex-rs/state/src/runtime/goals.rs#L411-L523)、[SQLx 依赖配置](https://github.com/openai/codex/blob/9d87b771cebd0f80e4637e80c93b0d66b10d86c0/codex-rs/Cargo.toml#L380-L390)、[Rust raw string](https://doc.rust-lang.org/reference/tokens.html#raw-string-literals)、[SQLx QueryBuilder](https://docs.rs/sqlx/0.9.0/sqlx/struct.QueryBuilder.html)。

`.rs` 文件里可以出现 SQL，因为 SQL 是传给库函数的字符串。Rust 编译器处理字符串和函数调用；SQLx 负责绑定参数、调用数据库、返回结果；SQLite 引擎负责解析和执行 `UPDATE / CASE / WHERE`。这与 Python 调用 `sqlite3.execute(...)`、Java 通过 JDBC 执行 SQL 是同一种分工。

```text
Rust 业务逻辑 → SQLx（SQL 字符串 + 参数）→ SQLite 引擎 → 本地数据库文件
```

Codex 这里使用 `QueryBuilder::<Sqlite>` 动态构造查询。下面只保留“累加 token 用量”，用于展示调用方式；完整实现还包含状态判断、时间记账、goal 身份检查和 `RETURNING`：

```rust
use sqlx::{QueryBuilder, Sqlite, SqlitePool};

async fn add_usage(
    pool: &SqlitePool,
    thread_id: &str,
    token_delta: i64,
) -> Result<(), sqlx::Error> {
    let mut query = QueryBuilder::<Sqlite>::new(
        r#"UPDATE thread_goals SET tokens_used = tokens_used + "#,
    );
    query.push_bind(token_delta.max(0));
    query.push(" WHERE thread_id = ");
    query.push_bind(thread_id);
    query.build().execute(pool).await?;
    Ok(())
}
```

- `r#"..."#` 是 raw string，内容不处理反斜杠转义，可以跨行、包含双引号；`#` 是字符串边界的一部分，与 SQL 无关。普通字符串也能承载 SQL。
- `QueryBuilder::<Sqlite>` 中的 `Sqlite` 指定数据库类型；`push(...)` 添加 SQL 片段，`push_bind(value)` 添加占位符并单独绑定值。示例最终相当于 `... tokens_used + ? WHERE thread_id = ?`，参数按出现顺序绑定。
- 数据值用 bind；表名、列名和条件结构需要受控 SQL 片段。Codex 的状态过滤片段来自 Rust enum 分支中的固定字符串，不能把外部输入直接交给 `push(...)`。
- `build()` 构造查询；`execute(...).await?` 执行并传播错误。原实现使用 `RETURNING` 配合 `fetch_optional(...).await?`，读取更新后的行，再转成 Rust 的 `ThreadGoal`；没有匹配行时返回 `None`。
- 这条动态构造路径不会因为 Rust 编译通过就证明 SQL 语法、表名或列名正确；SQL 执行错误进入运行时 `Result`。SQLx 另有可做编译期查询检查的 `query!` 宏，与这里的 `QueryBuilder` 是不同接口。

SQLite 是进程内数据库库，无需另起 MySQL 一类的数据库服务。该版本 Codex 启用 SQLx 的 `sqlite-bundled` feature，并用[文件路径、WAL 与 busy timeout](https://github.com/openai/codex/blob/9d87b771cebd0f80e4637e80c93b0d66b10d86c0/codex-rs/state/src/runtime.rs#L350-L357)配置连接。SQLx 暴露异步接口，不代表 SQL 发往远程服务器，也不代表 SQLite 能同时执行多个写事务。

Goal 把“累计用量 + 超预算切换状态”放进同一条 SQL，是数据库并发控制的设计选择；Rust 所有权系统本身不保证数据库更新的原子性。具体例子见 [SQLite：原子累加与条件状态迁移](./Database.md#原子累加与条件状态迁移)。

补充两个容易读错的 Rust 细节（文章固定版本 `04483f4`）：

- [`let _accounting_permit = ...acquire().await?`](https://github.com/openai/codex/blob/04483f4ce5694d471e471583d4ca286908d7c8b7/codex-rs/ext/goal/src/tool.rs#L303-L365) 中，下划线前缀只抑制未使用变量警告；permit 仍被保留到作用域结束，drop 时释放信号量。这里保护的是“取 snapshot → 等数据库写入 → 推进记账基线”的整个过程，包含 `.await`。不要随意改成 `let _ = ...`，后者不保留 guard。
- [`i64::saturating_sub`](https://github.com/openai/codex/blob/04483f4ce5694d471e471583d4ca286908d7c8b7/codex-rs/ext/goal/src/accounting.rs#L313-L333) 在有符号整数溢出时截到 `i64::MIN/MAX`，不等于减法最低为 0：`3_i64.saturating_sub(5) == -2`。代码里 `output_tokens.max(0)`、snapshot 的非正增量过滤、SQL 层 delta 的 `.max(0)` 是另外的防线，不能把它们混成一个“饱和减法自动去负数”。

### 保存点与撤销日志（Undo Log）

一笔事务执行到一半，可以先标记当前位置。这个标记叫**保存点（savepoint）**，之后可以只撤销标记之后的改动。用内存键值表手写这个机制时，写入会立即更新 `data`，同时把每次写入前的旧值记入撤销日志 `undo`。`begin()` 把当时的日志长度压进 `savepoints`，两层嵌套事务就有两个回退位置。

`HashMap::insert` 会交回旧值。`Some(old)` 表示键原本存在，回滚时写回 `old`。`None` 表示键原本不存在，回滚时删除新插入的键。日志拥有旧值，所以 `V` 无需实现 `Clone`。`key.clone()` 留一份键给日志，另一份交给 `HashMap`。 [Rust `HashMap::insert`](https://doc.rust-lang.org/std/collections/struct.HashMap.html#method.insert)

| 步骤 | 当前 `data` | `undo` 记录的旧值，从早到晚 | `savepoints` |
| --- | --- | --- | --- |
| 初始 | `x=0` | `[]` | `[]` |
| 外层 `begin()`，写 `x=1` | `x=1` | `[(x, Some(0))]` | `[0]` |
| 内层 `begin()`，写 `x=2`，新增 `y=99` | `x=2, y=99` | `[(x, Some(0)), (x, Some(1)), (y, None)]` | `[0, 1]` |
| 内层 `commit()` | `x=2, y=99` | `[(x, Some(0)), (x, Some(1)), (y, None)]` | `[0]` |
| 外层 `rollback()` | `x=0` | `[]` | `[]` |

内层提交相当于把改动交给外层，只弹出内层的保存点 `1`，旧值仍需保留。外层回滚时倒着撤销，先删掉 `y`，再把 `x` 写回 `1`，最后写回 `0`。若内层改为执行 `rollback()`，它撤销到日志剩一条为止，得到 `x=1` 并删除 `y`，然后外层仍可提交。最外层提交才直接清空日志。

```rust
use std::collections::HashMap;
use std::hash::Hash;

pub struct NestedTxnKv<K, V> {
    data: HashMap<K, V>,
    undo: Vec<(K, Option<V>)>,
    savepoints: Vec<usize>,
}

impl<K: Eq + Hash + Clone, V> NestedTxnKv<K, V> {
    pub fn new() -> Self {
        Self {
            data: HashMap::new(),
            undo: Vec::new(),
            savepoints: Vec::new(),
        }
    }

    pub fn get(&self, key: &K) -> Option<&V> {
        self.data.get(key)
    }

    pub fn set(&mut self, key: K, value: V) {
        let previous = self.data.insert(key.clone(), value);
        if !self.savepoints.is_empty() {
            self.undo.push((key, previous));
        }
    }

    pub fn begin(&mut self) {
        self.savepoints.push(self.undo.len());
    }

    pub fn commit(&mut self) -> bool {
        if self.savepoints.pop().is_none() {
            return false;
        }
        if self.savepoints.is_empty() {
            self.undo.clear();
        }
        true
    }

    pub fn rollback(&mut self) -> bool {
        let Some(savepoint) = self.savepoints.pop() else {
            return false;
        };
        while self.undo.len() > savepoint {
            let (key, old) = self.undo.pop().unwrap();
            match old {
                Some(value) => {
                    self.data.insert(key, value);
                }
                None => {
                    self.data.remove(&key);
                }
            }
        }
        true
    }
}
```

`let Some(savepoint) = self.savepoints.pop() else { return false; };` 会取出栈顶的保存点。如果 `pop()` 返回 `None`，就提前返回。`Some(0)` 是合法的保存点，表示开始时撤销日志为空。回滚只处理目标保存点之后的记录。`undo.len() > savepoint` 保证循环内有记录可弹。没有活动事务时，`commit()` 和 `rollback()` 都返回 `false`。

这个例子演示的是单个内存对象的主动回滚。`&mut self` 给每次修改独占访问，进程崩溃后的恢复属于持久事务的职责。SQLite 的内层 `RELEASE` 同样把改动交给外层。SQLite 的 `ROLLBACK TO` 会保留目标保存点，上面 Rust 的 `rollback()` 则连本层保存点一起弹出。 [SQLite SAVEPOINT](https://sqlite.org/lang_savepoint.html) · [代码出处，讲义 §3.5](../Learning-Materials/distributed-systems-for-loopx/生产级系统工程与大模型服务权衡讲义.md#35-双语言对照手抄原语二fencing-幂等账本python与嵌套事务-undo-logrust)

### `serde_json::Map::extend`：用所有权表达 shallow merge

> 参考：[`serde_json::Map`](https://docs.rs/serde_json/latest/serde_json/map/struct.Map.html)、[`Option::take`](https://doc.rust-lang.org/std/option/enum.Option.html#method.take)。

多层 JSON 配置如果规定“高优先级顶层 key 覆盖低优先级 key”，可以直接用 `Map::extend`：

```rust
use serde_json::{Map, Value};

fn merge_layers(
    base: Option<Map<String, Value>>,
    override_value: Option<Value>,
) -> Option<Value> {
    match (base, override_value) {
        (Some(mut base), Some(Value::Object(high))) => {
            base.extend(high);
            Some(Value::Object(base))
        }
        (_, Some(high)) => Some(high),
        (Some(base), None) => Some(Value::Object(base)),
        (None, None) => None,
    }
}
```

`base.extend(high)` 会消费 `high` 的键值对并逐个插入 `base`；重复 key 使用后插入的高优先级值。它是 **shallow merge**：

```json
base: {"limits": {"read": 10, "write": 20}}
high: {"limits": {"read": 99}}
result: {"limits": {"read": 99}}
```

嵌套的 `limits` 整体被替换，`write` 不会自动保留。只有协议明确要求递归合并时才应实现 deep merge；否则“看起来更聪明”的递归规则反而可能改变下游配置方言的语义。

若高优先级值不是 object，上面的代码让它整体替换低层 object。这个分支很重要：它把类型变化也视为显式覆盖，而不是悄悄忽略。

把该规则应用到可变命令时，可以和 `Option::take()` 配合：

```rust
fn apply_snapshot(command: &mut Command, snapshot: Option<Map<String, Value>>) {
    if let Command::Execute(execute) = command {
        execute.params = merge_layers(snapshot, execute.params.take());
    }
}
```

- `command` 是 `&mut Command`，Rust 的 match ergonomics 让 `execute` 自动成为 `&mut ExecuteCommand`，不必写 `ref mut`。
- `execute.params.take()` 把原 `Option<Value>` 移出，并在字段原位留下 `None`，因此 merge 可以取得值的所有权而不 clone。
- 合并完成后再把新值赋回字段；在这段函数执行期间，借用检查器保证没有其他代码同时读写该字段。

这套写法可以命名为 **take → merge → writeback（取走-合并-写回）**，本质三步：

1. `take()`：从 `&mut` 借用中把 `Option` 字段整体取出，原位变成合法的 `None`，因此可以 move 出所有权而不 clone；
2. merge：消费取出的值（通常是高优先级覆盖），与低优先级快照合并；
3. writeback：把合并后的新值赋回字段，命令继续以拥有型字段携带结果。

方法版同样成立：`command.provider_request_params = self.merge(..., command.provider_request_params.take());` 中，`self` 只提供只读快照，可变借用只落在 `command` 上，二者不冲突。注意：如果 merge 之前还有可能失败的校验，先完成校验再 `take()`，否则失败路径会让字段停在 `None`。

若低优先级快照来自 `&self`，无法直接 move，通常需要 clone 一份再合并；若该对象本就只使用一次，则可以改成消费 `self` 的 API，省掉 clone。选择应由生命周期和调用频率决定，而不是一律追求“零 clone”。

### 用 `BTreeMap::entry` 做记录归一化：Vacant / Occupied 三分支

多个来源声明同一资源时，需要归一化（去重 + 冲突检测）。用 entry API 把三种情况写成类型化分支：

```rust
match records.entry(record.key.clone()) {
    Entry::Vacant(entry) => {
        entry.insert(record);
    }
    Entry::Occupied(entry) if entry.get() == &record => {}
    Entry::Occupied(entry) => {
        return Err(ConflictingDeclaration { ... });
    }
}
```

策略很清晰：

- 第一次出现：插入；
- 完全相同的重复声明：去重；
- 同一 key 不同事实：fail closed；
- 不允许「后写覆盖前写」，避免配置顺序成为隐式策略。

Entry API 的价值：把「不存在 / 已存在」的 map 更新分支变成类型化操作，避免先 `contains_key` 再 `get_mut` 的重复查找；也避免「默认值 + 覆盖」写法把顺序语义藏起来。

### 层叠配置：先判断 unresolved value 的形状，再决定 deep merge

HOCON 一类层叠配置不只是 `HashMap` 覆盖。include、substitution 和 concat 在解析完成前仍是 unresolved node；若过早把它们当 scalar，会错误阻断 reference/default 层的同级字段回填。

```rust
struct ConfigObject;

enum ConfigValue {
    Object(ConfigObject),
    Scalar(String),
}

enum ConfigNode {
    Object(ConfigObject),
    Substitution(String),
    Concat(Vec<ConfigNode>),
    Resolved(ConfigValue),
    Array(Vec<ConfigNode>),
}

fn may_resolve_to_object(node: &ConfigNode) -> bool {
    match node {
        ConfigNode::Object(_) | ConfigNode::Substitution(_) => true,
        ConfigNode::Concat(nodes) => nodes.iter().all(may_resolve_to_object),
        ConfigNode::Resolved(ConfigValue::Object(_)) => true,
        ConfigNode::Resolved(_) | ConfigNode::Array(_) => false,
    }
}
```

`nodes.iter().all(may_resolve_to_object)` 把函数名直接当 predicate 传入 iterator：只有 concat 的每一段都可能成为 object，整体才按 object 参与 deep merge。策略可以压成：

```text
receiver object + fallback object
  + prior 仍可能解析成 object -> 递归合并
  + prior 明确是 scalar          -> composition barrier，fallback object 不再回填
```

这里要保守分类：unresolved substitution 可能最后指向 object，不能提前判死；显式 scalar 则必须继续充当 barrier。相同判断若散落在 structure builder、substitution resolver 和跨层 merge 中，迟早会漂移，应收敛成一个私有 helper。

回归测试至少覆盖两条相反性质：`include object + leaf override` 仍保留 reference siblings；`scalar override + fallback object` 仍阻断 deep merge。只测最终一个字段存在不够，因为配置 bug 常表现为“显式覆盖生效了，但没有覆盖的兄弟字段悄悄消失”。

### Actor：把可变状态所有权集中起来

Actor Model 的基本思路是：

```text
一个 Actor 拥有一份可变状态
其他任务通过消息要求 Actor 修改状态
同一 Actor 内的消息按规则串行处理
```

它减少了到处共享 `Arc<Mutex<State>>` 的需要。

在会话 runtime 中，常见职责拆分是：

- `SessionRegistry`：把逻辑 session 路由到 Actor；
- `RuntimeActor`：拥有当前 session 的进程内可变状态；
- `EventStore`：在 Actor 重建时提供持久历史；
- `ModelProvider`：只消费已投影的消息，不负责持久化。

可以进一步抽象成四层职责，每一层只有一个 owner：

```text
Factory owns configuration       —— 配置解析、能力目录
Session actor owns mutable state —— 可变的会话状态
Turn owns immutable snapshot     —— 本轮只读事实（最终 provider + capability）
Interpreter owns effects         —— 副作用与请求改写
```

要点：可变状态集中在 Session actor；每轮 turn 的「最终用哪个 provider / model」要到 provider snapshot resolve 后才确定，因此 turn 级冻结成不可变 snapshot；Factory 与 Interpreter 不持有可变会话状态。这样「配置、状态、本轮事实、副作用」各有单一 owner，跨 `.await` 的共享可变性降到最低。

Actor 仍然只是进程内对象：

> Rust 可以保证 Actor 内存状态的所有权边界，但进程重启后的连续性必须由持久化和 replay 保证。

当一个 task 独占 Actor，并从 channel 串行收取事件时，状态方法可以直接使用 `&mut self`：

```rust
async fn handle_event(&mut self, event: RuntimeEvent) -> Result<(), RuntimeError> {
    self.state.apply(event)?;
    Ok(())
}
```

`&mut self` 表示当前调用独占整个对象；再结合“每个 Actor 只有一个事件循环 owner”，通常不需要把内部状态额外包成 `Arc<Mutex<_>>`。这不代表整个服务被串行化：不同 Actor 仍可由不同 task 并发运行。

#### 先完成旧生命周期，再启动恢复动作

收到失败事件时，不一定应立即启动下一次执行。常见做法是先记录 pending intent，等待同一 execution ID 的 `Idle / Settled` 事件，再 dispatch 新执行：

```text
RunFailed(id)
-> pending_recovery = id
-> RunIdle(id)
-> dispatch Resume with a new id
```

这样可以保证错误先可见、旧 owner 已释放、新旧执行不重叠。execution ID 是相关性约束，避免另一次运行的 Idle 误触发恢复。若 pending intent 只存在 Actor 内存里，进程重启时会丢失；需要重启级恢复时，应把 intent 或足以重建 intent 的事实写入 durable journal。

### 请求改写链：在 effect boundary 投影能力

当「按最终能力改写请求」需要在正确时机生效时，把它做成 effect boundary（真正执行副作用前）上的 aspect，而不是散落在具体 adapter 里的临时 if/else：

```rust
impl<M> Aspect<
    PreparedRequest<M>,
    ExecutorResult<M>,
    ExecutorError,
> for FeatureProjectionAspect
```

对任意实现 Executor 的请求，在调用下一个 handler 前改写 prepared request。安装顺序就是执行顺序：

```text
system-prompt
→ model-compaction（先压缩，得到最终 prompt）
→ capability projection（对最终请求做能力投影）
→ invisible retry（复用已投影的请求）
→ provider compatibility recovery（route 仍拒绝时兜底）
→ trace → run-progress / provider
```

要点：
- 先 compaction 后 projection，保证改写发生在「最终 prompt」上；
- retry 复用已投影请求，compatibility recovery 兜底，职责不重叠；
- `map_builder` 消费并返回原 `PreparedRequest`：改写内部 builder，但保留外层 request 的其它不变量（call index、tool names、stream callback、live history rewrite）——Rust ownership 让「改写内部、不丢外层旁路状态」成为可能。

### Event replay：事件、projection 与 hydrate

一个典型恢复过程：

```rust
let loaded = event_store.load(&session_id).await?;
let replayed = EventLog::from_stored(loaded).try_replay()?;

state.projection = replayed.state;
state.hydrated = true;
```

这里有三个概念：

- event：发生过的事实；
- replay：按顺序重新应用 event；
- projection：从 event 推导出的当前状态，例如 `Vec<Message>`。

#### 修改 source state 后，要同步失效旧的派生状态

例如某个 `last_measured_usage` 是基于旧 history 计算的；替换 history 后若继续保留它，下一轮判断会把旧测量误当成新事实，重复触发动作。最简单的修法是写入新 baseline 时同时设为 `None`，再等待基于新 baseline 的 fresh measurement；更复杂的系统可以给 source 和 derived state 绑定 generation/version。

`hydrated: bool` 只能表示“是 / 否”，无法表达恢复来源和异常原因。更清晰的状态可以是：

```rust
enum HydrationState {
    NotStarted,
    Restored {
        source: RestoreSource,
        event_count: usize,
    },
    Fresh,
    MissingOnResume,
}
```

这能避免：

```text
空事件 replay 成功
-> hydrated = true
-> 调用方误以为历史完整
```

#### 命令是意图，canonical event 才是 projection 的提交点

在 actor + event stream 系统中，入口层常同时维护一份便于 HTTP / SSE 使用的 projection。不要在收到请求时就抢先修改它：命令之后还可能被 actor 因权限、路径、并发状态或持久化失败而拒绝。

```rust
fn translate(&mut self, event: RuntimeEvent) -> Vec<WireEvent> {
    if let RuntimeEvent::WorkspaceChanged(change) = &event {
        self.workspace = Some(WorkspaceView {
            roots: change.workspace.roots.clone(),
            current: change.workspace.current.clone(),
        });
    }

    self.translator.translate(event)
}
```

这里先用 `&event` 借用匹配，复制 projection 所需字段，再把原始 `event` move 给 translator。若直接写 `if let ... = event`，可能提前消费 event，后面无法继续传递。

正确顺序是：

```text
request -> command intent -> actor validation/mutation
-> canonical event -> persistence/routing -> secondary projection
```

这样命令被拒绝时，actor 与入口 projection 都保持旧状态；成功事件则成为所有投影共同认可的 commit point。

**canonical facts 与 ephemeral projection 分离**：canonical（持久化的 goal / session 事实）只能来自可信事实源，是 durable recovery 的依据；provider projection（每次 resolve 出的 provider / capability 快照）是 ephemeral 的，只用于本轮执行，不写回 canonical。一个具体的安全边界：capability 只能通过 trusted materialization context 注入（普通 client 不能伪造「模型支持 X」），且 agent 与 capability 必须来自同一次 materialization，不能分别读取后再拼装。日志只记录 model id、capability source / revision、三态和未知 literal 数量，不记录媒体内容。

#### 一个逻辑变更尽量对应一个 aggregate command

若一个请求同时携带两个相关字段，不要未经设计就拆成两条独立命令：

```text
错误形态：先更新路径成功 -> 再更新策略失败 -> 请求只生效一半
更稳形态：一个 UpdateCommand { path: Some(...), policy: Some(...) }
         -> actor 一次校验整组字段
         -> 全部接受或全部拒绝
```

Rust 的 `Option<T>` 很适合表达 patch 中“这个字段是否出现”，但原子性来自命令边界和 actor 的验证顺序，不是 `Option` 本身。需要跨持久化系统的真正事务时，还要继续使用数据库事务、WAL、幂等键或补偿机制。

#### 稳定 authority 与可变 cursor 不应混成一个字段

文件 workspace、租户 scope、数据库 schema 等结构常同时包含两类状态：

```text
authority / roots：允许访问的稳定边界
cursor / cwd：当前选中的位置
```

请求指定新的 cwd，通常只是改变 cursor，不应把 roots 缩成 cwd。否则从一个子目录启动 session 后，之后即使切换到原 authority 内的 sibling 目录，也会被误判越界。

```rust
match (configured_scope, request.cwd.as_ref()) {
    (Some(mut scope), Some(cwd)) => {
        scope.cwd = Some(cwd.clone()); // 保留 roots，只替换 cursor
        Some(scope)
    }
    (None, Some(cwd)) => {
        Some(Scope::single_root(cwd.clone())) // 兼容无配置模式
    }
    // 其余组合省略
}
```

后续 resolver 仍必须 canonicalize 路径，并验证 `cwd` 位于至少一个 root 内。这里的关键不只是路径安全，而是状态建模：**配置提供 capability boundary，请求只能在 boundary 内选择初始位置。**

### 同步主写 + 异步旁路：`Ok` 到底确认了什么

再看一个常见双写形态：

```rust
let seq = primary.append(session_id, event).await?;
publisher.publish(event);
Ok(seq)
```

从 API 契约看，`Ok(seq)` 至少确认了 `primary.append` 成功；它是否确认 `publish` 成功，取决于 `publish` 是否返回并传播结果。

如果旁路投递对最终持久化很重要，可考虑：

```rust
let seq = primary.append(session_id, event).await?;
let receipt = publisher.publish(event).await?;
Ok(AppendReceipt { seq, receipt })
```

但这会把两个系统耦合到同一请求延迟和可用性。更常见的可靠设计是 transactional outbox：

```text
在同一主事务中写业务事件 + outbox
-> 独立 worker 重试投递 outbox
-> 投递成功后标记完成
```

Rust 能帮助把 receipt、错误和状态写进类型；是否采用同步双写、异步旁路还是 outbox，仍是系统设计决策。

### 编译器能保证什么，不能保证什么

| Rust 能帮助保证 | Rust 不会自动保证 |
|---|---|
| safe Rust 中的内存安全 | 远端归档一定有数据 |
| borrow 不会悬空 | 两个存储的数据一致 |
| `&mut T` 的独占访问 | TTL 与产品会话周期一致 |
| `match` 处理已定义的 enum variant | 空列表在业务上是否合法 |
| `Send` / `Sync` 线程边界 | 异步旁路一定投递成功 |
| `Result` 显式携带已建模错误 | 所有业务失败都已经被建模 |

一句话：

> Rust 可以让错误状态难以被误用，但前提是先把业务错误设计成类型，而不是继续用空列表、bool 和日志暗示它。

### 最小失败测试

适合初学者的第一个练习，是为“恢复已存在会话但两个后端都为空”写测试。

```rust
#[tokio::test]
async fn resume_with_empty_backends_fails_closed() {
    let archive = FakeArchive::returns_empty();
    let cache = FakeCache::returns_empty();
    let provider = RecordingProvider::new();

    let runtime = Runtime::new(archive, cache, provider.clone());

    let result = runtime
        .open(SessionIntent::Resume, SessionId::new("example"))
        .await;

    assert!(matches!(
        result,
        Err(ResumeError::HistoryMissing)
    ));
    assert_eq!(provider.call_count(), 0);
}
```

这个测试同时训练：

- `#[tokio::test]`：在 Tokio runtime 中执行 async test；
- fake implementation：用 trait 替换真实存储；
- `matches!`：按 enum variant 断言；
- fail-closed：恢复证据不足时不调用模型或执行后续副作用；
- 行为验收：不仅检查错误，还检查 provider 没被调用。

还应补充三组对照：

```text
Create + 两端为空 -> FreshSession
Resume + Archive 非空 -> Restored(PrimaryArchive)
Resume + Archive 为空 + Cache 非空 -> Restored(FastCache)
```

### 多 crate 工程重建与终端界面测试

#### 从依赖和行为契约选择修复位置

Cargo 的 package 是发布与依赖管理单位，可以包含库、可执行程序和测试等多个 crate target。workspace 把若干 package 放在同一个工程里管理，成员共用根目录的 `Cargo.lock` 和默认 `target/`。例如 `cas-cli` 可以依赖一个存储库，终端测试工具也可以单独做成库，给多个组件复用。 [Cargo Workspaces](https://doc.rust-lang.org/cargo/reference/workspaces.html)

重建工程时，公开函数签名只说明输入和返回类型。还要从调用方、规范和已有测试确认行为，例如缺记录时应该返回 `None` 还是某种错误、终端收到 EOF 时怎么退出。Rust 的 `todo!()` 可以作为许多返回类型下的占位实现，执行到它时会 panic。因此“能编译”“测试实际运行过”“输出符合契约”是三个验证点。

| 现象 | 优先核对 |
| --- | --- |
| 编译失败，测试没开始 | 第一条编译错误，缺的依赖或 feature，以及最早失败的 package |
| 测试运行到 `todo!()` 后 panic | 哪个入口触发，缺的函数行为由哪些调用方和测试约束 |
| 测试执行完但断言失败 | 最小反例的输入、返回值、副作用和错误类型 |
| 测试超时或进程退出异常 | 等待条件、子进程退出状态、输出是否持续被读，以及是否遗留子进程 |

通常先看依赖图，把“能解锁下游”的底层模块和“能独立跑完”的窄模块都列出来。如果某个存储模块受依赖环境阻塞，可以先完成一个有清晰契约的独立组件。评分器若按层加权，原生分还取决于层权重和哪些组件实际跑到了断言。 [EdgeBench CAS 组件规格](https://github.com/ByteDance-Seed/EdgeBench/blob/main/edgebench/tasks/rust_multicrate_reconstruction/environment/workspace/agent-start/SPEC.md)

#### PTY 提供终端环境，终端解析器还原画面

普通 CLI 的输入输出可以通过 pipe 捕获。TUI（文本用户界面）还会检测自己是否连着终端，读取窗口尺寸，接收按键，移动光标并重画屏幕。PTY 是一对虚拟终端设备。测试驱动持有 master，子进程连接 slave，读写仍是字节流，同时获得终端设备语义。按键和作业控制的底层关系见 [PTY、shell 与 job control](Shell-MIT-6-NULL.md#pty终端shell-和-job-control-的边界)。

终端模拟器还要把输出字节解释为屏幕状态。一个典型状态包括光标坐标、当前样式和二维字符格。比如在列 1 开始写 `abc`，收到 `ESC [ 1 G` 时把光标放回同一行第 1 列，再写 `Z`。屏幕是 `Zbc`，原始字节流却包含完整的 `abc`、转义序列和 `Z`。只断言 stdout 包含 `abc` 会漏掉这个差异。 [Linux pty(7)](https://man7.org/linux/man-pages/man7/pty.7.html) · [ECMA-48 终端控制序列](https://ecma-international.org/publications-and-standards/standards/ecma-48/)

可以在本地直接看到 pipe 与 PTY 对子进程 stdout 的区别。下面示例只给 stdout 连接终端设备，足够验证 `isatty`。交互测试还需要为子进程接好输入、终端大小和进程生命周期。

```python
import os
import pty
import subprocess
import sys

probe = [sys.executable, "-c", "import os; print(os.isatty(1))"]
plain = subprocess.check_output(probe, text=True).strip()
master, slave = pty.openpty()
try:
    subprocess.run(probe, stdout=slave, check=True)
    terminal = os.read(master, 64).decode().strip()
finally:
    os.close(slave)
    os.close(master)

assert (plain, terminal) == ("False", "True")
```

#### 按解析器、进程和交互分层测试

- 解析器单测喂固定字节流，断言格子、光标和样式。把同一个 UTF-8 字符或转义序列拆到两个读取块，验证解析器跨调用保留状态。再覆盖宽字符、组合字符、换行、清屏和滚动。
- PTY 进程测试用最小子程序，验证写入按键、调整窗口、持续读输出和回收退出进程。这个层次能定位挂起究竟发生在子进程、I/O 还是解析器。
- 交互测试用固定终端尺寸、`TERM`、locale 和明确的就绪条件。发送按键后等待某块屏幕内容出现，再断言最终屏幕或快照。给等待设置截止时间，失败时保存字节流、解析后的屏幕和退出状态。

EdgeBench 的 CAS 题有一个专门负责上述工作的 `cas-tui-test`。题面还区分正式组件与公开测试 helper 中的占位实现。公开 helper 可以用于补齐本地验证，评分器则在干净工作区注入额外测试来检查正式行为。工程修复的一个有效切片是从屏幕状态机、PTY runner 到断言工具串起一条完整路径，然后用受影响组件的独立分项确认结果。 [CAS 的 TUI 契约](https://github.com/ByteDance-Seed/EdgeBench/blob/main/edgebench/tasks/rust_multicrate_reconstruction/environment/workspace/agent-start/SPEC.md#cas-tui-test--terminal-ui-test-utilities) · [CAS 评分说明](https://github.com/ByteDance-Seed/EdgeBench/blob/main/edgebench/tasks/rust_multicrate_reconstruction/NOTES.md)

在带齐依赖的题目工作区，先跑 `cargo test --frozen -p cas-tui-test`。再按 manifest 和评分协议选择需要覆盖的 feature，最后检查直接依赖这个库的组件。`--frozen` 同时要求锁定依赖和离线运行。遇到 vendored 依赖文件缺失时，可以先在同版本干净镜像复现，记录环境证据，并用独立的小测试验证仍能构建的模块。局部测试覆盖的输入和功能要标明，等正式评分回来再判断能否外推。 [Cargo test](https://doc.rust-lang.org/cargo/commands/cargo-test.html)

## 源码阅读检查表

读一段异步 Rust 服务代码时，依次回答：

1. 这个函数拿走所有权，还是只借用？
2. `.clone()` 复制的是指针、handle，还是整份数据？
3. 哪些 `.await` 是潜在暂停点？
4. 是否持有 `MutexGuard` 跨越 `.await`？
5. `Result` 的 `Ok` 中是否还包含业务失败状态？
6. `Option::None` 是否混合了多种缺失原因？
7. 是否可以用 enum 取代 bool、空列表或魔法字符串？
8. `dyn Trait` 隔离了哪一层实现？
9. 某个 `Ok(...)` 究竟确认了哪些副作用？
10. 进程内所有权和跨进程持久化是否被混为一谈？

本节最值得记住的类型关系：

```text
Arc       -> 共享所有权
Mutex     -> 互斥访问
async     -> 构造 Future
.await    -> 等待并允许 task 暂停
Result    -> 成功或已建模错误
Option    -> 有值或无值
enum      -> 枚举业务状态
match     -> 穷举处理状态
dyn Trait -> 运行时多态
newtype   -> 隔离外观相同、语义不同的值
```
