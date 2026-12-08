# 👋 Hi, I'm Aether.J

当 AI 不再是单机玩具，而是开始互相雇佣、互相交易、互相下载技能时，**光有聪明的大脑是不够的，它们需要信任基建。**

我正在构建 **The Agent Trust Stack** —— 一套专为 Agentic Economy 设计的底层基础设施。全部使用纯 Python 编写，**零运行时依赖**，**100% 测试覆盖率**，严格的事件溯源与静态分析。

---

## 🛡️ The Agent Trust Stack

### 1. [agent-contract](https://github.com/jiangyilun666/agent-contract)
**握手前：检查通信语义是否兼容。**
- 现有 MCP/A2A 等协议解决了“怎么通信”，却没解决“通信语义是否冲突”。
- 在连接前静态检查幂等性、副作用边界、失败语义与超时假设。
- 如果不兼容，直接拒绝连接，并输出精确的 JSON Pointer。

### 2. [agent-supply](https://github.com/jiangyilun666/agent-supply) *(Coming Soon)*
**执行前：审计技能权限与签名。**
- 防止 Agent 供应链投毒。
- 校验 Manifest 权限声明（防越权读取敏感文件、防恶意网络请求）。
- 基于轻量级密码学对技能包进行签名与防篡改验证。

### 3. [agent-deal](https://github.com/jiangyilun666/agent-deal)
**完成后：托管资金并裁决争议。**
- 现有支付层（如 x402）只解决了“怎么付钱”，不管“付了钱但交付物不合格怎么办”。
- 一笔 Agent 交易的完整生命周期状态机：托管 -> 交付 -> 验证 -> 争议 -> 裁决 -> 清算。
- 所有状态变更事件溯源，账本可从事件流随时重建。

---

## 🧠 设计哲学 (Design Philosophy)

- **Zero Dependencies**: 仅使用 Python 标准库（`argparse`, `json`, `sqlite3`, `hashlib`）。不引入臃肿的第三方库。
- **Deterministic**: 同样的输入永远产生同样的输出。无 LLM 幻觉，无网络波动，适合接入自动化 CI/CD。
- **Event-Sourced**: 状态机基于不可变的 Append-only 事件流，确保可重放、可对账。
- **100% Tested**: 不只是覆盖率数字，而是覆盖了恶意篡改、并发冲突、异常边界。

> *"Payments only move the money. Contracts only move the messages. Agent-Deal settles the deal."*

---
📫 如果你想探讨 Agentic Economy 的底层基建，欢迎开 Issue 或提交 PR！
