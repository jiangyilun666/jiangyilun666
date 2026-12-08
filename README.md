# 👋 Hi, I'm Aether.J

当 AI 不再只是聊天机器人，而是开始互相雇佣、互相交易、互相下载技能时，**光有聪明的大脑是不够的，它们需要信任基建。**

我正在构建 **The Agent Trust Stack** —— 一套专为 Agentic Economy 设计的底层基础设施。全部使用纯 Python 编写，**零运行时依赖**，**极高测试覆盖率**，严格的事件溯源与零信任设计。

---

## 🛡️ The Agent Trust Stack (四大信任防线)

在 Agent 互相协作的完整生命周期中，我们解决了四个致命的断层：

### 1. [agent-contract](https://github.com/jiangyilun666/agent-contract) — 握手前：防语义冲突
> *Static semantic contract checking.*
- 现有协议（MCP/A2A）解决了“怎么通信”，但没解决“语义是否兼容”。
- 在连接前静态检查：幂等性、副作用范围、失败语义、超时假设。
- 不一致直接拒绝连接，输出精确的 JSON Pointer，避免“一个以为可重试，一个认为是终态”的灾难。

### 2. [agent-supply](https://github.com/jiangyilun666/agent-supply) — 引入时：防供应链投毒
> *Supply-chain audit & signature verification.*
- Agent 随便拉取第三方技能极其危险。
- 深度审计技能 Manifest：拦截越权读写（如 `/etc/passwd`）、恶意网络请求、Shell 执行。
- 自带 HMAC-SHA256 签名验证，防止配置文件在传输中被恶意篡改。

### 3. [agent-sandbox](https://github.com/jiangyilun666/agent-sandbox) — 执行时：防逃逸与越权
> *Zero-trust pure Python execution sandbox.*
- 声明了权限不代表运行时绝对安全。
- 零依赖、纯 Python 实现的执行沙箱。通过 AST 拦截 `eval`/`__subclasses__` 逃逸。
- 劫持内置 `open`、`io.FileIO`、`pathlib` 实现虚拟文件系统（VFS）隔离，阻断未授权的网络与子进程调用。

### 4. [agent-deal](https://github.com/jiangyilun666/agent-deal) — 交易后：防赖账与争议
> *Verifiable escrow & dispute resolution state machine.*
- 支付层（如 x402）只管把钱转过去，不管交付物合不合格。
- 基于事件溯源的交易生命周期状态机：托管 -> 交付 -> 验证 -> 争议 -> 裁决 -> 清算。
- 验证失败自动触发争议流程，所有账本流水可从不可篡改的事件流中随时重建对账。

---

## 🧠 设计哲学 (Design Philosophy)

- **Zero Dependencies**: 拒绝臃肿的第三方库，仅使用 Python 标准库。极低的安全审计成本。
- **Deterministic**: 同样的输入永远产生同样的输出。无 LLM 幻觉，无网络波动，完美接入自动化 CI/CD。
- **Fail-Closed**: 遇到未知字段、畸形数据或权限越界，默认拒绝（Reject）而非放行。
- **Tested for Attacks**: 不仅看覆盖率数字，测试用例直接模拟恶意攻击（沙箱逃逸、路径穿越、签名篡改）。

---

## 🕸️ 它们如何协同工作？

```mermaid
sequenceDiagram
    participant A as Agent A (Buyer)
    participant C as agent-contract
    participant S as agent-supply
    participant X as agent-sandbox
    participant D as agent-deal
    
    A->>C: 1. 检查与 Agent B 的通信语义是否兼容
    C-->>A: 兼容 (幂等/只读/超时可接受)
    
    A->>S: 2. 审计 Agent B 提供的技能配置
    S-->>A: 审计通过 (签名合法，无危险权限)
    
    A->>D: 3. 锁定 12000 资金进入托管
    D-->>A: 托管成功 (ESCROWED)
    
    A->>X: 4. 在沙箱中执行交付的代码
    X-->>A: 执行成功 (无逃逸、无越权)
    
    A->>D: 5. 验证通过，确认结算
    D-->>A: 资金释放给 Agent B (SETTLED)
