# Issue 时间线默认启用，Draft 状态为代理交接加上明确边界

**原文时间：** 2026-12-21 18:07 UTC · **来源：** [GitHub Changelog](https://blog.github.com/changelog/2026-12-21-issue-timeline-preview-on-by-default-and-draft-issue-status/)

![Issue 时间线把评论与关键事件放在前台，Draft 看板列用于人工审阅，PR 卡片展示合并状态](assets/article-images/news-issue-timeline.svg)

这篇公告把两类更新放在一起，但它们的可用性状态不同。GitHub 正在把 **focused issue timeline 公共预览** 逐步设为 github.com 所有套餐的默认体验，计划在接下来一周向所有用户推出；它仍然是 public preview，并非宣布正式 GA。**Issue statuses 与 repository boards 的改进也仍处于公共预览。**时间线变成默认，只表示进入预览的默认入口，不代表其余看板能力一并正式发布。

## 主要时间线更聚焦，完整历史仍可查

新的主时间线会预先加载更多评论和关键事件，并把评论与提及、分配等更新放在一起。GitHub 表示，和旧时间线相比，“Load more” 按钮出现次数减少了 45%；公告没有给出这项比例的测量方法或适用样本，所以应把它当作厂商报告的界面使用指标，而不是页面加载快 45%、处理效率提高 45% 或所有仓库都能得到的保证。“Mentioned in” 区块则汇总提到该 issue 的其他 issue 和 pull request。

公告还提到，issue 转移、标题变更、锁定与解锁、转换为 discussion，以及评论删除现在会回到时间线里。它补的是可追踪的讨论过程；项目归属、层级关系和字段改动等较结构化的变更则转到下面的 Activity 面板。

主视图的取舍是减少长时间线里不利于阅读讨论的事件。加入或移出项目、项目状态变化、父 issue/子 issue 关系、里程碑、类型或字段，以及 issue/评论的置顶和取消置顶，现在集中显示在 **Activity** 面板；当前字段值仍在 issue 本身可见。事件没有消失，但团队要查看“谁在何时改了什么”时，需要把 Activity 面板纳入排障与审计习惯。

用户可以从 issue conversation 顶部菜单选择关闭预览，也可以在 Feature preview 中关闭 **New issue timeline**。这提供了回退入口；对支持团队或培训文档而言，预览期间应写明界面可能因个人设置而不同。

## Draft issue 和 Merge status 改善交接

Issue status 公共预览新加入 **Draft** 状态：尚未准备好被接手的 issue 可以先保持草稿。GitHub 特别提出，代理可以创建 draft issue，再交给人审阅，然后才开始工作。这为“代理先整理问题和方案、人确认范围、执行者随后开工”提供了清楚的看板入口。

Draft 是清楚标记“尚未就绪”的工作状态，不等同权限闸门或锁定标志。此前的 issue-status 预览已经列出 GraphQL、REST API 与 MCP 的状态读写，并描述了若干自动状态转换；12 月 21 日公告没有说明 Draft 会如何参与这些转换，也没有声称它会拦住代理执行。如果工作流会在 issue 状态变化时自动启动任务，应先在测试仓库核对 Draft 的实际 API 可见性和触发行为；需要强制阻断时，仍要在执行器权限或自动化条件里明确实现。

Repository board 上的 Draft 列默认折叠，可由用户展开。新增的 **Merge status** 字段直接显示 pull request 当前状态，例如冲突、等待批准或可合并；新建的 repository saved view 默认显示该字段，也可以从 Fields 菜单隐藏。看板还可以按 Priority 等 issue 字段排序；没有字段值的泳道会排到末尾，被其他 issue 阻塞的卡片会显示阻塞标记。这里的可合并状态是可见性改进，仍需配合分支保护、必需检查和评审策略。

## 适合的落地方式

对使用编码代理的团队，可以把初始产物放入 Draft issue：记录问题背景、预期行为、复现方式、验收条件和尚未解决的问题，再由维护者核对范围后决定是否进入可执行状态。这样能把“代理完成了探索”与“团队批准开始改动”分开；它是流程建议，不是公告承诺的自动审批功能。

启用时间线预览后，可以抽样检查长讨论中的评论、提及和分配是否更容易扫读，再确认项目状态、父子关系和里程碑变化是否能在 Activity 中找到。若管理者希望看到 PR 的合并就绪程度，可在 repository saved view 检查 Merge status 是否可见，并在同一看板上验证冲突、审批和阻塞信号是否足以支持当前流程。对还依赖旧时间线的团队，应先用小范围样本验证，再决定是否关闭预览或更新内部操作文档。

**官方资料：**

- [本次 Changelog 公告：时间线默认启用与 Draft issue status](https://blog.github.com/changelog/2026-12-21-issue-timeline-preview-on-by-default-and-draft-issue-status/)
- [Focused issue timeline 进入公共预览（2026-12-03）](https://blog.github.com/changelog/2026-12-03-focused-issue-timeline-in-public-preview/)
- [Issue statuses 与 repository boards 进入公共预览（2026-11-23）](https://blog.github.com/changelog/2026-11-23-issue-statuses-and-repository-boards-are-in-public-preview/)
