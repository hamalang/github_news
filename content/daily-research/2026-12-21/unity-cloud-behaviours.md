# Unity Cloud Behaviours：把共享多人状态放到托管 C# 逻辑里

**发布日期：** 2026-12-21（Unity 论坛页面未标注时区） · **来源：** [Unity Multiplayer 更新](https://discussions.unity.com/t/latest-multiplayer-news-cloud-behaviours-is-live-and-some-multiplayer-services-are-now-free/1744492)

![两个游戏客户端通过 RPC 请求云端 C# 行为，由服务端校验并同步比赛状态](assets/article-images/news-unity-cloud-behaviours.svg)

Unity Multiplayer 在 12 月 21 日发了一篇月内更新汇总，重点是 Cloud Behaviours 进入正式可用，以及 Lobby、Matchmaker、Friends 和 Leaderboards 调整为受公平使用政策约束的免费服务。它是“本月新功能”的汇总帖，不代表四项服务与 Cloud Behaviours 都恰好在 12 月 21 日首次上线；论坛页面只显示日期，未提供可确认的时区时间，因此首页也只展示日期。

## Cloud Behaviours 做什么

Cloud Behaviours 在 Unity Cloud Code 上运行服务端 C#。开发者编写继承 `CloudBehaviour` 的类型后，Unity Editor 会为服务端模块和客户端调用生成配套代码。公开方法作为 RPC 入口，客户端可请求服务端执行规则；共享字段和属性则按 Cloud Behaviour 的状态同步机制提供给相关客户端。Cloud Code 还负责连接状态通道，让客户端收到状态变化而不必把服务端状态复制成各自可随意修改的数据。

这个模型让“客户端提出动作、服务端验证并更新共享状态”有一条相对直接的 C# 路径。Unity 文档列出的合适例子包括回合制棋盘、当前回合、比分、每个玩家的手牌和服务器计时器。与只返回一次结果的 Cloud Code 模块相比，Cloud Behaviour 适用于玩家需要持续看到共享状态变化的功能；默认每次调用变更后都会同步，过大的状态对象或高频写入会扩大流量和成本。把逻辑搬到 Cloud Code 并不会把 Unity 场景、渲染、物理或逐帧模拟搬到云端；对低延迟实时动作游戏，客户端模拟、专用游戏服务器或其他网络架构仍要按延迟和成本单独评估。

## 前置条件与快速上手

Unity 的 3.2 Cloud Code 文档列出 Unity 6.7（6000.7）或更新版本、Cloud Code Unity 包 3.2.0 或更新版本，并要求项目连接到 Unity Gaming Services。构建 Cloud Behaviours 需要 .NET 10 SDK；运行本地 Cloud Code server 需要 ASP.NET Core Runtime 10。编辑器中可从 `Assets > Create > Services > Cloud Behaviour Script` 创建脚本，再从 Deployment 窗口部署。先在本地服务器和 Multiplayer Play Mode 中验证双客户端交互，再发布到隔离的测试环境。

`Scope.MultiplayerSession` 项目还需要 Multiplayer Services 包 2.2.0 或更新版本；只使用 `Scope.Player` 不需要该包。建议按下面的顺序落地：

1. 选择明确的 MultiplayerSession 或 Player 状态边界，避免把整场比赛的所有数据都塞进一个可同步对象。
2. 将规则验证放在服务端，例如回合归属、资源是否足够、动作是否重复，以及比赛是否已结束。
3. 只暴露客户端真正需要的 RPC；管理员操作和服务间调用应使用更严格的访问策略。
4. 在两名以上测试客户端中验证断线重连、重复请求、并发动作、状态恢复与序列化兼容性。
5. 先部署到开发环境，观察调用量、计算时间和错误，再决定是否切换生产环境。

## 安全和边界比生成代码更重要

公开方法会生成端点，但默认访问级别取决于状态范围：玩家范围默认是 `Access.Player`，多人会话范围默认是 `Access.SessionMember`。可用 `CloudCodeAccess` 为单个端点设定其他访问策略；仅供服务调用的端点可用 `Access.Service`，会话主持人操作可使用 `Access.SessionHost`。因此不能把“逻辑运行在服务器”误读为“所有客户端调用天然可信”；每个玩家端点仍需验证比赛成员资格、参数范围、操作顺序和速率，并考虑重放与并发。

授权和隐私是两件事：访问级别限制谁能调用端点，却不限制状态变化发给谁。多人会话范围内端点变更的同步状态会发送给该作用域中的客户端。玩家私有手牌或个人数据应使用私有持久字段和 per-player state view，不要放进所有玩家共享可见的字段。

项目还要管理状态模式与部署版本：客户端版本不一致、Cloud Code 序列化变化和多版本并存，都会影响更新和重连。Cloud Behaviour 的生成代码减少了 RPC 与同步样板，但不会替代权限审查、数据迁移和可观测性。

## “免费多人服务”不等于整套 UGS 无限免费

截至本次研究，Unity 价格页给出的公平使用月度门槛是：Friends 与 Leaderboards 各 1,000 万 MAU，Lobby 创建 6,000 万个，Matchmaker 生成 3 亿张票，均按组织计算；Unity 保留对异常或超出预期用途的使用进行限制的权利。Cloud Code 单独计量，当前免费额度为每月 100 万次调用、20 计算小时与 1 GiB 出站流量，超出后按价格表收费。因此应按功能分别核对配额，而不是把论坛标题理解成所有游戏后端成本归零；Relay、语音、托管和流量也要按各自额度与负载估算。

## AI 编程代理的连接点

Unity 官方 [`build-live-game` skill](https://github.com/Unity-Technologies/skills/tree/main/skills/build-live-game) 为 Copilot、Claude Code、Codex 等代理提供游戏服务开发流程参考，包含 Cloud Code 与 Cloud Behaviours 资料。它适合帮助代理定位 Unity/UGS 版本、生成脚本和检查部署步骤；项目仍应在真实 Editor、Cloud Code 测试环境和多客户端会话中运行编译与行为测试，不能仅凭代理生成的 C# 代码就开放线上 RPC。

## 采用判断

Cloud Behaviours 的价值在于降低托管多人逻辑的接入成本，把请求、规则校验、共享状态和通知接成一个较熟悉的 C# 工作流。建议先用一个可回滚的小功能试点，测量客户端到云端往返延迟、重连后的状态一致性、每场比赛的调用和计算量，以及滥用输入下的权限边界。若玩法依赖每秒大量状态更新或严格的物理确定性，则先与专用服务器方案做基准比较。

**官方资料：**

- [Unity Cloud Behaviours 文档：版本、开发与部署](https://docs.unity.com/en-us/cloud-code/3.2/cloudbehaviours)
- [Cloud Behaviours 快速上手和系统要求](https://docs.unity.com/en-us/cloud-code/3.2/cloudbehaviours/get-started)
- [Cloud Behaviours 与 Cloud Code 模块的边界](https://docs.unity.com/en-us/cloud-code/3.2/cloudbehaviours-or-modules)
- [Cloud Behaviours 端点访问级别](https://docs.unity.com/en-us/cloud-code/3.2/cloudbehaviours/access-control)
- [Cloud Behaviours 多人游戏安全实践](https://docs.unity.com/en-us/cloud-code/3.2/cloudbehaviours/secure-multiplayer-game-logic)
- [Unity Gaming Services 价格与公平使用门槛](https://unity.com/products/gaming-services/pricing)
- [Unity 官方 build-live-game 代理技能](https://github.com/Unity-Technologies/skills/tree/main/skills/build-live-game)
