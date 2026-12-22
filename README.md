# GitHub Radar

一个中文开源项目趋势观察应用，聚焦 AI、智能代理、游戏制作和开发工具。网站展示 20 个跨领域项目的深度分析、GitHub Stars 与 Forks、逐小时变化、近期推送信号、GitHub 官方本周 Trending 列表、GitHub Blog、Changelog、OpenAI 与 Unity 官方新闻，以及最近七天的历史快照。每日深度研究按 UTC 追加相关官方产品更新。

项目清单是每个方向 5 个项目组成的观察样本，不代表 GitHub 全站前 20 名。报告把短期 Trending Stars 与累计 Stars 分开显示，并链接到每个项目的官方仓库和文档。20 篇中文深度分析分别依据各自仓库的 README、官方文档和当前仓库信息整理；项目卡片与文章正文都展示每篇分析对应的本地图片，采集脚本会在每次更新前校验报告存在、长度、使用章节、文章图片与官方来源链接。

## 本地运行

需要 Python 3.10 或更高版本。采集脚本只使用 Python 标准库。

使用已登录的 GitHub CLI 为公开 API 查询提供较高请求额度，然后生成数据：

    GH_TOKEN="$(gh auth token)" python3 scripts/update_data.py

也可以省略 GH_TOKEN；GitHub 的未认证公开 API 额度较低。打开网页需要通过 HTTP 服务，不能直接以 file URL 运行：

    python3 -m http.server 8000

然后访问 http://localhost:8000。

本地可用标准库测试检查报告归档的七天 UTC 边界、过期文件删除、七天内逐小时报告的完整保留，以及工作流是否提交了过期文件的删除：

    python3 -B -m unittest discover -s tests -v

自动工作流会在每次采集和部署前运行这些检查，也会校验每日研究归档的索引、日期、原文链接与本地配图。每日深研除 GitHub、OpenAI 和 Unity 官方动态外，也会核验 Anthropic Newsroom、Alignment Blog 与产品文档更新；原文日期和研究整理日期分别标示。

## 自动更新和部署

GitHub Actions 在每小时第 23 分钟读取 20 个仓库的公开元数据、GitHub 官方本周 Trending 页面，以及 GitHub Blog、Changelog、OpenAI、Unity Editor Product Updates 和 Unity 官方标记 RSS 新闻。OpenAI RSS 未收录的研究出版物还会从 OpenAI 官方 Publication 索引补充。工作流生成报告并保存逐小时快照；每份报告会用本次榜单匹配、观察清单中周增 Stars 最高的项目和新闻日期生成趋势摘要。历史数据按 UTC 时间保留最近 7 天。首页按 UTC 日期优先显示当天新闻；若当天没有新文章，则显示最近文章并注明回退状态。首页另有按日期归档的今日深度研究，区分私有预览、公共预览、研究预览、预印本和厂商自报结果。推送网站代码或报告更新后，工作流也会刷新数据并部署 GitHub Pages。

每日深研通过 `data/daily-research-index.json` 发现最新已发布研究日期，首页可切换历史研究。标题、判断和证据提示随所选日期加载，正文也按该日期读取。每期分别保存整理日期、核验时间和来源实际发布时间；当日尚无新发布时明确说明，并保留前一日晚间更新的真实日期。编辑增加一期研究后需把日期加入索引；自动采集只更新新闻与仓库快照，不自动撰写深度分析。

工作流使用公开 GitHub API，不依赖模型服务密钥。第一次启用 Pages 时，将仓库 Pages 的构建来源设为 GitHub Actions，再运行 Hourly report 工作流。工作流需要 contents: write、pages: write 与 id-token: write 权限。若仓库尚未启用 Pages，先在仓库 Settings → Pages 将 Source 设为 GitHub Actions；之后可用 gh workflow run 执行首次部署。

## 数据口径

- GitHub Trending 本周榜：官方 Trending 页面中显示的 stars this week，表示短期关注信号。
- 官方新闻：GitHub Blog、Changelog、OpenAI、Unity Editor Product Updates 与 Unity 官方标记 RSS 中的官方文章，并补充 OpenAI Publication 官方索引中的出版物；保留来源给出的时间精度，按 UTC 日期排序，每小时快照最多保留最新 8 条。首页深度研究为编辑整理的一手来源分析，明确标注可用性和证据边界。
- 项目卡片 Stars：GitHub REST API 当前返回的累计 Stars。
- 采集以来变化：与上一份小时报告的累计 Stars 差值；首次采集没有前序值时显示零。
- 近期推送：仓库 API 的最近推送时间。它表示维护活动，不代表版本质量。
- 深度分析：逐仓库研究报告给出可复核的使用方法、适用场景、技术路线、限制和官方来源。使用命令前，应以项目当前文档为准。

## 文件结构

- index.html、assets/：静态浏览应用。
- content/deep-dives/：20 篇中文项目分析。
- content/summary.md：四个方向的横向汇总与采用建议。
- content/daily-research/：按 UTC 日期归档的一手来源深度新闻分析。
- data/projects.json：四个分类和观察清单。
- data/article-images.json：深度分析到本地文章图片的映射，供历史报告复用。
- data/daily-research-index.json：每日研究日期目录；首页默认读取最新日期，并可切换历史期数。
- data/daily-research-YYYY-MM-DD.json：按研究日期归档的卡片、核验时间与编辑判断；保留来源实际发布时间。
- data/latest.json：最近一次项目、趋势和新闻报告。
- data/reports/：最近 7 天的逐小时快照。
- scripts/update_data.py：GitHub 仓库元数据、Trending 和 RSS 新闻采集器。
- .github/workflows/hourly-report.yml：每小时更新与 Pages 部署。
