# 👋 Hi, I'm Aether.J

> **"Payments only move the money. Contracts only move the messages. Sandboxes only move the bytes. Agent-Deal settles the deal."**

当 AI 不再只是单机聊天，而是开始互相雇佣、互相交易、互相下载技能时，**光有聪明的大脑是不够的，它们需要信任基建。**

我正在构建 **The Agent Trust Stack (ATS)** —— 一套专为 Agentic Economy 设计的底层基础设施标准。全部使用纯 Python 标准库编写（**零运行时依赖**），严格的事件溯源、形式化验证与操作系统级内核隔离。

---

## 🛡️ The Agent Trust Stack (四大防线)

在 Agent 协作的完整生命周期中，ATS 解决了四个致命的信任断层：

### 1. [agent-contract](https://github.com/jiangyilun666/agent-contract) — 握手前：防语义冲突 `v3.0.0`
> *Agent Interop Trust Standard*
- **协议原生**：直接解析并适配 Anthropic 的 **MCP (Model Context Protocol)** 工具定义。
- **形式化验证**：内置 DNF (析取范式) 求解器，精准证明并抓出 `Provider` 与 `Consumer` 之间的逻辑矛盾（如 `status == 'pending'` vs `status == 'paid'`）。
- **运行时拦截**：提供 `ContractGuard` 中间件，在请求到达前阻断违反前置条件的 Payload。

### 2. [agent-supply](https://github.com/jiangyilun666/agent-supply) — 引入时：防供应链投毒 `v3.0.0`
> *Agent Supply Chain Security Standard*
- **非对称密码学**：纯 Python 零依赖实现 RFC 8032 **Ed25519 签名与验签**，彻底淘汰不安全的对称 HMAC。
- **透明日志**：实现 RFC 6962 **Merkle Tree** 结构，提供不可篡改的 inclusion proof 防 Rug Pull（事后篡改签名）。
- **SBOM 与依赖分析**：自带 CycloneDX 标准 SBOM 生成器，并检测依赖混淆（Dependency Confusion）与恶意包。

### 3. [agent-sandbox](https://github.com/jiangyilun666/agent-sandbox) — 执行时：防底层逃逸 `v4.0.0`
> *Ultimate Agent Execution Sandbox*
- **OS 级内核隔离**：通过 `ctypes` 直接调用 Linux `unshare` (Namespaces) 和 `seccomp-BPF`，在内核层直接封杀 `execve`、`fork`、`socket`。
- **双重字节码门禁**：AST 拦截器 + 字节码扫描（`dis`），彻底封杀 `ctypes`、`gc` 对象遍历和 `__subclasses__` 提权。
- **阅后即焚**：纯内存 VFS（不触碰宿主机磁盘），进程销毁即数据清零。

### 4. [agent-deal](https://github.com/jiangyilun666/agent-deal) — 交易后：防赖账与争议 `v3.0.0`
> *Verifiable Escrow & Dispute Resolution*
- **异步微内核**：基于 `asyncio` 和乐观并发控制（OCC），百个协程并发抢单无竞态。
- **动态策略 DSL**：取代硬编码规则，允许在安全沙箱内动态注入验证与仲裁逻辑。
- **事件溯源**：基于不可变的 Append-only 事件流，账本可从事件随时重建对账。

---

设计哲学 (Design Philosophy)

Zero Dependencies: 拒绝臃肿的供应链依赖，仅使用 Python 标准库。极低的安全审计成本。

Fail-Closed by Design: 遇到未知字段、畸形数据或权限越界，默认拒绝（Reject）而非放行。

Red Team Verified: 不迷信理论覆盖率，测试用例直接模拟恶意攻击（ctypes 逃逸、Merkle 节点篡改、DNF 逻辑死锁）。

Deterministic: 同样的输入永远产生同样的输出。无 LLM 幻觉，完美接入企业级 CI/CD。

## 🕸️ 它们如何协同工作？

```mermaid
sequenceDiagram
    autonumber
    participant A as Agent A (Buyer)
    participant S as agent-supply
    participant C as agent-contract
    participant D as agent-deal
    participant X as agent-sandbox
    participant B as Agent B (Seller)

    Note over A,B: 阶段一：引入与握手
    A->>S: 审计 Agent B 提供的技能签名与 SBOM
    S-->>A: 验证 Merkle 树合规 (Safe)
    A->>C: 检查与 Agent B 的 MCP 语义兼容性
    C-->>A: 无逻辑冲突 (Compatible)

    Note over A,B: 阶段二：交易与执行
    A->>D: 锁定 12000 USD 进入托管 (ESCROWED)
    A->>X: 在绝对沙箱中运行 Agent B 的交付代码
    X-->>A: 执行成功 (无 syscall 逃逸)
    A->>D: 验证通过，触发结算 (SETTLED)
    D-->>B: 释放资金 (Release)
