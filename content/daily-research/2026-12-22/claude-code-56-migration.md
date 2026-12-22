# Claude Code 2.1.354 默认切换 Claude 5.6：路由、Effort 与数据保留要一起核对

**原文时间：** 2026-12-21 19:35 UTC · **研究整理：** 2026-12-22 · **来源：** [Anthropic Claude Code v2.1.354 发布说明](https://github.com/anthropics/claude-code/releases/tag/v2.1.354) · [后续 v2.1.355 发布说明](https://github.com/anthropics/claude-code/releases/tag/v2.1.355)

![黑白终端示意图：Claude Code 的 Opus 与 Sonnet 默认版本切到 5.6，旁边提示 Effort、企业开关和数据保留条件](assets/article-images/news-claude-code-migration.svg)

Claude Code **v2.1.354** 把 Opus 5.6 与 Sonnet 5.6 设为大多数计划和提供商上的默认模型，并调整企业启用方式、推理 effort 和 Opus 数据保留条件。这是 CLI 的模型路由与配置迁移，影响现有团队的会话和账号默认值；它与 Anthropic 发布模型本身、或 GitHub Copilot 上架模型，是不同层面的变化。GitHub Releases 当前标记 **v2.1.355** 为最新版本，发布时间为 12 月 22 日 05:55 UTC；该版本说明只列出一般修复和可靠性改进，没有撤销 v2.1.354 的迁移说明。

## 默认别名与已保存选择可能一起改变

在大多数计划和提供商上，**opus** 与 **sonnet** 现在指向 5.6；从账号保存的 5.5 模型选择也可能转到 5.6。Enterprise 组织的规则不同：5.6 起初关闭，管理员启用后，别名和符合条件的已保存选择才会切换，默认仍留在 Opus 5.5。发布说明也区分了固定模型 ID 和跟随别名的设置：设置文件里已有的模型 ID 会保留，因此团队需要同时查看账号偏好、项目配置与组织策略，不能只检查一处。

5.6 模型把默认 effort 设为 **medium**。为 5.5 保存的 effort 或自动压缩窗口不会自动带到 5.6；升级后要重新运行 **/effort** 或 **/autocompact**，再用固定任务集确认输出质量、上下文使用与时延是否符合预期。若某个任务依赖特定模型，固定模型 ID 比假设别名永远指向同一代更可复现。

## Opus 默认路由也改变数据条件

发布说明指出，默认 Opus 路由现在会使用需要数据保留的模型，除非 Anthropic 已确认组织在该模型上符合零数据保留（ZDR）条件。Anthropic 的 Covered Model 政策把 Opus 5.6 列入范围：提示词和回复会为安全审查保留 30 天。该政策针对已经使用 ZDR 的特定组织；普通标准保留组织不受这项新政策影响。符合条件的企业可以在内部用途和用户不能直接提示模型的产品里继续使用 Legacy ZDR，否则要开启数据保留才能调用 5.6。资格按组织确认，不能从同一账户里的另一个组织推定。Anthropic 说明，商用 Covered Model 的保留数据未经明确许可不会用于训练，因此“数据是否保留”和“数据是否用于训练”是两项不同控制。

消费版 Claude 计划不在这项 ZDR 资格安排内，而遵循独立的消费者数据保留政策；例如删除对话会立即从历史记录移除，并在 30 天内从后端系统删除。Anthropic 说明，Free、Pro、Max 和 Ultra 计划（包括这些账户使用 Claude Code）原本就会保留输入和输出，因此不能把 CLI 更新概括成“所有用户的隐私政策今天一起改变”。数据策略严格的团队应先核对产品入口、合同、组织资格和管理员策略。若经 Amazon Bedrock 或 Google Cloud Agent Platform 调用，数据保留由云环境配置，保留数据留在 AWS 或 Google Cloud；不要把 Claude API 的处理方式直接套用到所有提供商。

如果暂时要留在 Opus 5.5，发布说明给出的回退方式是 **/model claude-opus-5-5**，或设置 **ANTHROPIC_DEFAULT_OPUS_MODEL**。这是明确的过渡办法，不会替团队自动验证另一个模型的可用性、成本或组织数据条件。发布说明还提示，部分云区域尚无 5.6 模型档案；缺少配额时，请求可能失败或挂起。部署前应检查实际提供商、区域、配额和回退设置，尤其是 Bedrock、Vertex 与自托管 runner。

## 一个小规模迁移检查表

1. 固定并记录 Claude Code 版本；在代表性仓库里检查当前模型、账号保存项、项目设置与组织策略。
2. Enterprise 先由管理员确认是否允许启用 5.6；数据负责人再核实 Opus 对应的 ZDR 确认状态与实际保留条款。
3. 重新设置 effort 和自动压缩偏好，对同一组修复、审查和长上下文任务比较通过率、人工返工、延迟、用量与拒绝情况。
4. 对云模型逐区域验证配额、回退和响应；需要稳定复现的任务固定模型 ID，并把迁移后的配置纳入团队文档。

**判断：** Claude Code 2.1.354 的关键影响不是模型名称更新，而是默认别名、企业开关、effort 继承和数据保留条件同时变化。模型升级可以在用户没有主动选择新模型时改变实际路由，所以先做组织范围的配置盘点，再进行小批量试运行。v2.1.355 是发布时点之后的最新补丁，但其公开说明没有提供更多迁移细节。

**一手资料：**

- [Anthropic Claude Code v2.1.354 发布说明：模型默认值、Enterprise、ZDR 与提供商行为](https://github.com/anthropics/claude-code/releases/tag/v2.1.354)
- [Anthropic Claude Code v2.1.355 发布说明：一般修复与可靠性改进](https://github.com/anthropics/claude-code/releases/tag/v2.1.355)
- [Anthropic Covered Model 数据保留政策：适用组织、30 天期限与提供商差异](https://privacy.claude.com/en/articles/15425996-data-retention-practices-for-covered-models)
- [Anthropic API 与数据保留文档：Covered Models、30 天保留与按组织确认的 ZDR](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)
- [Anthropic 消费产品数据保留政策](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data)
