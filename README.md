# Aether.J

我正在探索并构建 Agentic Economy（智能体经济）的底层信任与验证基础设施。目前开源了 **Agent Trust Stack (ATS)**：一组纯 Python 实现、零运行时第三方依赖、以高测试覆盖率为 CI 门禁的参考实现，覆盖 AI Agent 互操作、供应链引入、执行策略与交易结算。

## 组件概览

### 1. [agent-contract](https://github.com/jiangyilun666/agent-contract) - Agent Semantic Middleware (v4.1.0)
- **能力**：适配 MCP 工具定义（`tools/list`、`server.json` 等输入形态）；使用有界的 DNF/域求解器检查前置/后置条件的逻辑矛盾；提供 fail-closed 的请求阻断和响应检查。
- **边界**：无法证明复杂的业务算术逻辑；求解器不是完备的形式化证明器；运行时 guard 是库内可选中间件，直接调用业务 handler 仍可绕过，不是协议级强制。

### 2. [agent-supply](https://github.com/jiangyilun666/agent-supply) - 供应链策略引擎 (v4.2.0)
- **能力**：以 AST 比对源码能力与 Manifest 权限声明；基于 Levenshtein 距离与仿冒前后缀的 Typosquatting 检测；支持 Ed25519 参考签名、DID 信任策略与本地 Receipt。
- **边界**：静态 AST 无法拦截动态生成或反射调用；内置的 568 个包名基线是人工维护的快照，不是实时安全数据库；纯 Python 签名仅为参考实现，不适用于生产环境；Receipt 的公共透明性需外部 Rekor/SCITT 服务。

### 3. [agent-sandbox](https://github.com/jiangyilun666/agent-sandbox) - 逻辑沙箱与回执引擎 (v5.0.1)
- **能力**：内存 VFS 劫持以限制文件读写；AST/字节码门禁；API Key 凭据自动掩码；生成可选的带签名执行回执（Attestation，默认无签名，需调用 `sign_attestation`）。
- **边界**：这不是 VM 或 gVisor，不提供内核级隔离；无法拦截已加载 Native C 扩展的裸系统调用；审计 hook 只用于观测，不是安全边界。

### 4. [agent-deal](https://github.com/jiangyilun666/agent-deal) - 状态机与争议托管 (v2.2.0)
- **能力**：SCITT-shaped 的回执/争议状态机参考实现；强制事件 Ed25519 签名；RFC 8785 (JCS) 规范化；基于 Merkle Tree 的离线锚定校验；基于真实执行回执的谓词验证。
- **演示**：`web_demo/` 提供纯标准库的实时全栈演示——一条命令启动，真实调用四个组件，在 UI 里看到锁定、验证、放款或退款。
- **边界**：这是 SCITT-shaped 的参考实现，不是经 IETF 认证或一致性测试的 SCITT 实现；不是分布式共识网络（无 BFT、无 P2P 同步）；不涉及真实资金流转与法币清算，默认 `MockLedger` 只记流水；网络级强制需要上层网关配合，当前实现是单节点状态机参考。

**外部接入**：跨组件契约以 [Draft Interop Spec (v0.1)](https://github.com/jiangyilun666/agent-deal/tree/main/spec) 发布（JSON Schema + 一致性向量）；非 Python 实现可从这里开始：[10 分钟接入指南](https://github.com/jiangyilun666/agent-deal/blob/main/spec/ADOPTION_GUIDE.md)。

## 设计原则

- **Fail-Closed**：在遇到未验证条件或权限不足时，默认拒绝执行（需显式配置，例如 supply 真正的例外是 `--ignore-unknown`，sandbox 的例外是 `allow_degraded`）。
- **Explicit Boundaries**：在 README 中明确标注已知安全限制与非目标。
- **Zero Runtime Dependencies**：仅依赖 Python 标准库，降低供应链攻击面与审计成本。
