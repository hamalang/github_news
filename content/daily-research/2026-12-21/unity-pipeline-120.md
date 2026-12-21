# Unity Pipeline 1.2.0：让游戏代理的操作可观测、可复核

**原文时间：** 2026-12-21 17:27:23 UTC · **来源：** [Unity Editor Product Updates](https://discussions.unity.com/t/unity-pipeline-1-2-0-is-out/1744535)

![Unity Pipeline 1.2.0 将代理命令、Game view 坐标、命中反馈和构建配置连成可验证的游戏操作闭环](assets/article-images/news-unity-pipeline.svg)

Unity 官方在 Editor Product Updates 分类发布 Unity Pipeline 1.2.0。这个版本重点是三件事：命令会说明结果是否被截断或只完成部分请求，脚本评估与方法重载可以处理更多项目代码，运行时控制和构建配置也更容易检查。它是 Unity 编辑器工程自动化工具包的版本更新，不是新的 Unity Engine 版本，也没有公布独立的 agent 成功率基准。

## 从点击到可核验的命中结果

<code>runtime simulate_pointer</code> 现在会返回 <code>Hits</code>，即模拟事件实际到达的对象；点击没有命中时会发出警告。<code>capture game_view</code> 会同时返回 <code>gameViewWidth</code> 和 <code>gameViewHeight</code>，这样代理或测试脚本可以把画面截图中的坐标映射回 Game view。<code>build activate_profile</code> 则可以切换 Build Profile 而不启动构建。

这三项组合起来，让“看画面—点击—确认点击是否有效—选择构建配置”更接近一个可记录的闭环。命中对象是有用的反馈信号，但它不代表按钮脚本执行成功、游戏状态正确或测试已通过；这些仍需要后续状态读取和断言。发布帖也说明，Unity Pipeline 的 agent skill 会引导代理使用 Input System，并提示只启用旧 Input Manager 的项目如何处理。

## 命令失败和代码修改更容易排查

这次更新补强了不完整结果的报告：例如批量任务结果被截断、字段路径或选择键没有匹配对象，以及 TSV 格式省略了复杂字段时会给出提示；异步测试筛选不到任何测试会直接拒绝运行。失败测试现在附带失败信息与堆栈，编译状态也能指向阻塞编译的程序集定义错误。<code>script eval --auto-import</code> 对扩展方法的导入处理更完整，方法重载支持表达式体和公开嵌套类型。

这些变化主要改善自动化的可诊断性：代理更容易分辨“命令调用成功”与“请求只部分完成”。它们不保证代理能自动修复每类项目问题，也不等同于某个模型能力提升。

## 升级前需要处理的兼容性变化

官方列出几项需要使用者主动处理的变化。使用 Unity Editor 6000.3.0f1 到 6000.3.10f1 的项目，需要先升级到至少 6000.3.11f1；Pipeline 1.2.0 依赖该补丁，否则 6.3 旧版本无法编译。<code>Unity.Pipeline.IlInterpreter</code> 和 <code>Unity.Pipeline.ScenePreview</code> 不再自动引用，调用它们的脚本需要在 asmdef 中明确添加程序集引用。<code>com.unity.test-framework</code> 也不再是包依赖，运行 <code>test run</code> 的项目必须自行安装。

此外，命令结果中的 <code>instanceId</code> 统一改为十进制字符串，JSON 消费端若按数字解析要相应调整；0.x 项目的旧设置不再直接迁移，应该先经过 1.0.x 或 1.1.x。运行 <code>unity pipeline upgrade</code> 前，最好在分支或副本上检查程序集引用、测试框架、结果解析和历史升级路径。

## 对游戏代理工作流的意义

版本方向指向更可观察的编辑器自动化：模拟点击带回命中对象，截图带回视口尺寸，构建配置可以独立切换，失败结果有更多结构化线索。对游戏原型代理来说，这比“只发出一次点击”更适合做逐步验证；团队也能把坐标映射、UI 命中和 Build Profile 选择纳入回归测试。

实用的验证顺序是：先在副本升级并解决兼容性项，再让代理捕获 Game view、执行一次已知坐标点击、核对 <code>Hits</code> 与预期对象，最后单独测试 Play Mode、异步测试筛选和目标 Build Profile。对没有命中或结果被截断的情况，应让工作流停止并报告，而不是继续把不确定状态当成成功。

**官方资料：**

- [Unity Pipeline 1.2.0 发布说明](https://discussions.unity.com/t/unity-pipeline-1-2-0-is-out/1744535)
- [Unity Pipeline 1.1.0 发布说明](https://discussions.unity.com/t/unity-pipeline-1-1-0-is-out/1744000)
- [Unity Editor Product Updates 官方分类与 RSS](https://discussions.unity.com/c/unity-editor/product-update/205)
