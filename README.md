# Aether.J

我正在探索并构建 Agentic Economy（智能体经济）的底层信任与验证基础设施。

目前，我开源了 **Agent Trust Stack (ATS)**。这是一组纯 Python 实现、零运行时第三方依赖、高测试覆盖率的参考实现，旨在覆盖 AI Agent 互操作、供应链引入、执行策略与交易结算的完整生命周期。

## 核心组件

### 1. [agent-contract](https://github.com/jiangyilun666/agent-contract) - 语义中间件
*   **定位**：Agent 通信的静态检查与运行时拦截中间件。
*   **能力**：原生适配 MCP 协议；使用 DNF 求解器进行前置/后置条件的形式化验证；提供 fail-closed 的请求阻断。
*   **边界**：无法证明复杂的业务算术逻辑，未验证的条件默认拦截；自研求解器非形式化证明。

### 2. [agent-supply](https://github.com/jiangyilun666/agent-supply) - 供应链策略引擎
*   **定位**：技能包引入时的代码级 AST 审计与依赖防投毒工具。
*   **能力**：比对源码与 Manifest 的权限一致性；基于 Levenshtein 距离的 Typosquatting 检测；基于 Ed25519 的参考实现签名。
*   **边界**：静态 AST 无法拦截动态生成或反射调用；内置的包名基线不是实时更新的安全数据库；纯 Python 签名为参考实现，不适用于生产环境。

### 3. [agent-sandbox](https://github.com/jiangyilun666/agent-sandbox) - 逻辑沙箱与回执生成
*   **定位**：Python 逻辑层的策略执行与执行回执（Attestation）产出。
*   **能力**：基于 AST 和字节码的拦截；内存 VFS 劫持防越权写；API Key 凭据自动掩码；生成带签名的标准化执行回执。
*   **边界**：这不是 VM 或 gVisor，不提供内核级隔离；无法拦截 Native C 扩展的裸系统调用。

### 4. [agent-deal](https://github.com/jiangyilun666/agent-deal) - 状态机与争议托管
*   **定位**：对齐 IETF SCITT Profile 的可验证状态机与托管参考实现。
*   **能力**：强制事件 Ed25519 签名（防抵赖）；RFC 8785 (JCS) 规范化；基于 Merkle Tree 的离线锚定校验；基于真实执行回执的谓词验证。
*   **边界**：这不是分布式共识网络；不涉及真实资金流转与法币清算；需依赖上层网关实现网络级强制。

## 设计原则
*   **Fail-Closed**：在遇到未验证条件或权限不足时，默认拒绝执行。
*   **Explicit Boundaries**：在 README 中明确标注所有已知安全限制与非目标。
*   **Zero Runtime Dependencies**：仅依赖 Python 标准库，降低供应链攻击面与审计成本。
