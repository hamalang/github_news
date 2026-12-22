# Claude 5.6 进入 Copilot：可用模型增加，组织策略与数据处理要一起核对

**原文时间：** 2026-12-21 22:00:36 UTC · **研究整理：** 2026-12-22 · **来源：** [GitHub 官方 Changelog](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)

![Copilot 中 Opus 与 Sonnet 的可用性、组织策略和数据处理条件示意](assets/article-images/news-claude-copilot-56.svg)

GitHub 宣布 Claude Opus 5.6 与 Claude Sonnet 5.6 在 Copilot 正式可用。公告发布于 12 月 21 日晚间，本篇收录于 12 月 22 日研究；整理日期不改变原文发布日期。最需要团队确认的是三件事：自己的计划是否包含该模型、组织是否允许启用，以及请求适用怎样的数据保留条件。

## 哪些用户、哪些入口可以用

公告列出 Opus 5.6 适用于 Copilot Pro+、Max、Business 和 Enterprise；Sonnet 5.6 还覆盖 Pro。模型选择器入口包括 VS Code、Visual Studio、Copilot CLI、Copilot cloud agent、GitHub Copilot app 与 github.com。正式可用仍受计划资格、组织策略及实际客户端入口约束；个人可见某个模型，不能据此推断组织成员也已获准使用。

GitHub 把 Opus 定位于复杂编码与长任务，把 Sonnet 定位于日常编码和代理工作。公告只给出早期测试的定性比较：部分终端、多步任务完成更多、步数更少，Opus 在 VS Code 测试中达到前代相近表现而使用更少 token。它没有在这篇公告中公开完整任务集、逐任务结果与复现脚手架，因此不能从这些措辞推出具体提效比例或所有项目的胜率。

## Opus 的数据保留条件影响启用流程

GitHub 模型托管文档明确说明，Opus 5.6 默认会由 Anthropic 保留包括提示与输出在内的数据，用于安全分类器；这与“不用于训练”是两个独立维度。公告称数据不用于训练，但不能据此理解为请求内容不被存储。Anthropic 的 Covered Models 帮助页还给出相关保留政策及适用范围；团队应以自己的 Copilot 接入条款和获批配置为准。

符合条件的 Business / Enterprise 客户可向 GitHub 账户团队申请零数据保留（ZDR）。GitHub Support 无法判定资格或直接开通；获批后管理员仍须启用模型策略。托管文档还限制这种 Opus ZDR 用途为内部运营，包括为自身客户开发、评估产品，不能将模型端点或输出对外提供。不能把这条内部使用许可扩展为任意外部代理服务许可。

按发布公告，已加入 ZDR 的合资格企业沿用正常默认模型启用策略；其他组织中的 Opus 5.6 默认关闭，管理员须查看保留提示后显式启用。Sonnet 5.6 沿用常规模型默认策略。两者不能共用一个未经核对的“新模型自动开启”假设。

## 用自己的任务核验采用价值

先在管理员设置中确认模型资格、组织开关与实际数据处理条件，再用不含敏感信息的代表性任务做小范围试点。覆盖多文件修复、跨模块重构、长时间终端工作与日常补全，给出相同起点、工具权限、测试和完成标准。记录测试通过率、人工修订量、墙钟时间、输入/输出与缓存用量、总成本及失败类型。

GitHub 表示这些模型按用量采用供应商标价；token 更少不直接等于费用更低，还取决于模型单价、缓存、输出长度及重试次数。具体价格与计划额度应查看实时计费表，本篇不将早期效率描述折算成节省承诺。

**判断：** 此次发布让 Copilot 的日常编码与长任务有更多正式可用选择。采用顺序应是核对计划和组织策略、确认适用数据条件，再以项目自己的测试与账单比较任务质量和成本。公告中的表现描述提供试验方向，公开证据尚不足以替团队完成模型选型。

**一手资料：**

- [GitHub 发布公告](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)
- [GitHub 模型托管与 Anthropic 数据处理条件](https://docs.github.com/en/copilot/reference/ai-models/model-hosting#anthropic-models)
- [Copilot 模型与价格](https://docs.github.com/copilot/reference/copilot-billing/models-and-pricing)
- [组织 Copilot 策略设置](https://docs.github.com/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies)
- [Anthropic Covered Models 数据保留说明](https://support.claude.com/articles/15425996-data-retention-practices-for-covered-models)
