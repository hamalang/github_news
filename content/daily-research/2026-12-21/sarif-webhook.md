# SARIF 处理完成 Webhook：让代码扫描流水线等待真正的终态

**原文时间：** 2026-12-21 08:46 UTC · **来源：** [GitHub Changelog](https://blog.github.com/changelog/2026-12-21-new-webhook-event-for-sarif-processing-completion/)

![SARIF 上传完成后将扫描分析结果通知下游系统](assets/article-images/news-sarif-webhook.svg)

GitHub 新增 `code_scanning_analysis` Webhook 事件，用于通知集成系统 GitHub Code Scanning 已完成 SARIF 上传的处理。事件在处理成功或失败后发出；如果成功，负载包含该上传对应分析的 API 地址，警报则可从 API 读取；如果失败，负载包含经过清理的错误信息。由 GitHub Actions 发起的上传还会附带工作流运行信息，便于关联到具体一次 CI 执行。

这项能力目前处于 GitHub.com 公共预览。订阅事件后，外部流水线可以等“处理完成”再汇总新警报、更新扫描状态或发出通知，而不是反复轮询或在 SARIF 刚上传时就读取尚未完成的结果。

## 设计集成时的注意事项

把事件作为异步工作流的唤醒信号，仍需处理 Webhook 校验、重试和幂等。应使用仓库和运行标识匹配对应上传，并在接到成功事件后通过官方 API 读取完整分析结果。对重复投递或乱序事件，要避免重复创建工单、错误关闭旧告警或把晚到结果关联到错误的工作流。

错误消息经清理后更适合外部传递，但集成也不应依赖其具体措辞做精细机器分类。预览功能的行为和负载结构在正式发布前可能变化，宜将其用于可观测性和减少轮询，再根据现网负载决定是否升级为关键发布门禁。

## 为什么它比“多一个通知”更重要

安全工具输出往往是多阶段处理：上传、解析、分析、生成警报。Webhook 把完成边界显式化，降低了集成层自己猜测何时可以读取数据的复杂度。这是一种务实的代理与自动化基础设施改进：它不会替代代码扫描，却让扫描结果更容易可靠地进入后续流程。

**官方入门：** [创建 Webhook](https://docs.github.com/webhooks/using-webhooks/creating-webhooks)。
