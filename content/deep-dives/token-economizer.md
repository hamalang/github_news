---
repo: microsoft/TokenEconomizer
name: TokenEconomizer
category: ai
source_url: https://github.com/microsoft/TokenEconomizer
docs_url: https://github.com/microsoft/TokenEconomizer/blob/main/plugin/README.md
language: Python
stars: 9368
forks: 682
license: MIT
last_pushed: 2026-12-17T09:03:18Z
quick_summary: 通过跨会话经验、工具裁剪和失败循环干预，减少编码代理在熟悉仓库中的重复成本。
---

# TokenEconomizer 深度分析

![TokenEconomizer 的框架概览图](assets/article-images/token-economizer.png)

*图片：TokenEconomizer 官方仓库框架图（[查看原图](https://github.com/microsoft/TokenEconomizer/blob/main/docs/assets/framework_overview.png)）。*

> 取证日期：2026-12-17。星标、分叉与最近推送来自 GitHub API；安装方式、支持范围与实验结果来自项目官方文档。本报告核对了文档，未实际安装插件或独立复现实验。

## 它解决什么问题

编码代理反复进入同一仓库时，常常重新寻找测试命令、加载不需要的工具，或者围绕相同错误继续修改。TokenEconomizer 是套在现有代理外部的成本控制插件：从历史会话提取经验，在后续会话中注入仓库事实、裁掉长期不用的工具，并在疑似失败循环出现时给代理一次改换策略的提醒。它不训练模型，也不替换代理本身。

适合反复维护少量代码仓库、希望同时观察任务成功率和模型账单的开发者或团队。仅运行一次的临时任务，未必能摊薄学习阶段的额外模型成本。

## 三个核心机制与默认行为

| 机制 | 如何工作 | 使用判断 |
| --- | --- | --- |
| Micro-skills | 从跨会话重复失败和周期性模型复盘学习事实；默认每 3 次会话复盘，事实经过 3 次会话确认后注入，后续反证会淘汰事实 | 默认关闭。长期维护仓库更值得试；可以先用不调用模型的 `envfacts` 模式 |
| Tool pruning | 工具跨至少 2 次会话、累计 10 个提示未使用，或连续 5 次会话未使用，才形成裁剪证据 | 默认开启；Claude Code 按工具裁剪，Codex 按 capability package 裁剪，Copilot CLI 按 MCP server 裁剪 |
| Loop guard | 在积累至少 5 个良好结束的回合后识别重复失败；判定模型置信度达到 0.7 时给出重定向提示，默认每回合最多 1 次 | 默认开启；它不会自动停止代理，仍然需要代理自身的超时、预算或人工中断 |

工具裁剪默认等仓库会话空闲 60 分钟再写设置，考虑了提示缓存重写成本。事实、裁剪证据和正常回合长度按「代理 × 仓库」分别保存，设置可以共享。项目称学习数据保存在本机 `~/.tokeneconomizer`；可选复盘和判定会使用宿主代理的模型，因此“本机保存”不等于所有会话内容都不会进入模型服务。

## 安装前提

需要 Python 3.10 或更新版本在 `PATH` 中，并已有一个已登录的受支持代理。插件自身不另需 API key，但宿主代理的账号、模型使用费和插件发起的模型调用仍然适用。Python 包仅使用标准库。Claude Code、Codex、Copilot CLI 和 opencode 直接从克隆目录运行插件，安装后应保留该目录。

官方当前测试范围包括 Claude Code 2.1.300–2.1.329、Codex 0.153.1–0.171.0、Copilot CLI 1.0.83–1.0.114、Pi 1.2.0–1.5.2。更高版本不能仅凭版本号假定已经兼容；README 某些行为说明还单独涉及其他版本，应按具体适配器文档核对。

## 主要使用方式

### Claude Code

```sh
git clone https://github.com/microsoft/TokenEconomizer.git
claude plugin marketplace add "$PWD/TokenEconomizer"
claude plugin install tokeneconomizer@tokeneconomizer
```

进入工作仓库启动 `claude`，按宿主提示信任目录，运行 `/tokeneconomizer:status`。每台机器首次安装及 Claude Code 升级后，运行一次 `/tokeneconomizer:toolprune refresh-catalog`，记录当前工具目录。

### Codex

```sh
git clone https://github.com/microsoft/TokenEconomizer.git
codex plugin marketplace add "$PWD/TokenEconomizer"
codex plugin add tokeneconomizer@tokeneconomizer
```

进入工作仓库启动 `codex`，核对并信任插件 hooks；hooks 从下一次会话开始生效，因此用 `/exit` 退出并重开，随后运行 `$tokeneconomizer:status`。Codex 旧于 0.141.0 的版本不运行插件 hooks。

### Copilot CLI 与 VS Code

```sh
git clone https://github.com/microsoft/TokenEconomizer.git
copilot plugin marketplace add "$PWD/TokenEconomizer"
copilot plugin install tokeneconomizer@tokeneconomizer
```

进入仓库启动 `copilot`，运行 `/tokeneconomizer:status`；首次安装及 Copilot 更新后运行 `/tokeneconomizer:toolprune refresh-catalog`。Marketplace 路径要用上述绝对路径，避免 Copilot 将 `./TokenEconomizer` 当成 GitHub 仓库名。VS Code Copilot 也有编辑器安装入口，需选择 **Copilot session target**，见[官方编辑器配置说明](https://github.com/microsoft/TokenEconomizer/blob/main/plugin/README.md#github-copilot-in-vs-code)。

### Pi

```sh
pi install git:github.com/microsoft/TokenEconomizer
```

启动后运行 `/te status`；更新使用 `pi update --extensions`。Pi 自身仅加载少量工具，因此插件不执行工具裁剪。旧版 Pi 0.99.x 需要按官方方式用绝对路径 `--extension` 加载。

### 实验性宿主

以下构建命令均应在已克隆的 `TokenEconomizer` 仓库目录运行。实验性支持应先在个人试验仓库中评估。

| 宿主 | 官方入口与状态命令 | 明确限制 |
| --- | --- | --- |
| Cursor Agent | `python scripts/build_plugin.py --out ~/.cursor/plugins/local/`，重载 Cursor；终端运行 `~/.tokeneconomizer/bin/te --host cursor status` | macOS/Linux；会话成本不可用，交互式 TUI 尚未验证；无工具裁剪 |
| Grok Build | `grok plugin marketplace add "$PWD/TokenEconomizer"` 后 `grok plugin install tokeneconomizer --trust`；终端 `te --host grok status` | 应从克隆目录的父目录添加 marketplace；事实在首次工具调用时送达；无工具裁剪 |
| Antigravity CLI | `python scripts/build_plugin.py --out dist/marketplace` 后 `agy plugin install dist/marketplace/tokeneconomizer`；终端 `te --host antigravity status` | 仅不依赖模型调用的事实学习；付费提议器、判定模型和工具裁剪不可用 |
| opencode | 将 `plugin/opencode/tokeneconomizer.ts` 链接至 `~/.config/opencode/plugins/`；终端 `te --host opencode status` | 1.x/2.x 共用入口；2.x 可用 `/tokeneconomizer/status` 等命令；无工具裁剪 |
| Hermes Agent | 将 `plugin/hermes` 链接至 `~/.hermes/plugins/tokeneconomizer`，执行 `hermes plugins enable tokeneconomizer` 与 `hermes gateway restart` | 使用符号链接安装；官方说明普通插件安装路径会遗漏 launcher；ACP 与 subagents 被忽略，无工具裁剪 |
| Factory Droid | `python scripts/build_plugin.py --droid`，添加 `dist/tokeneconomizer-droid` marketplace 后安装 `tokeneconomizer@tokeneconomizer-droid --scope user` | 启动新会话后 `/tokeneconomizer-status`；无工具裁剪，模型 sidecall 默认关闭，见[Droid 文档](https://github.com/microsoft/TokenEconomizer/blob/main/docs/DROID.md) |

表中简写的终端 `te` 指 `~/.tokeneconomizer/bin/te`，并应在被分析的工作仓库中执行。Windows Antigravity 需要使用官方文档规定的 `<plugin>\scripts\te.cmd` 路径。

### 日常操作与配置

在目标仓库终端直接运行命令不消耗宿主代理的一次模型回合：

```sh
~/.tokeneconomizer/bin/te status
~/.tokeneconomizer/bin/te microskills
~/.tokeneconomizer/bin/te toolprune
~/.tokeneconomizer/bin/te config
~/.tokeneconomizer/bin/te config set microskills=envfacts
~/.tokeneconomizer/bin/te config set toolprune=propose
```

`toolprune=propose` 只建议裁剪，确认后可 `toolprune apply`；`toolprune restore` 恢复插件裁剪的工具，并防止再次自动裁剪。希望开启带模型复盘的完整事实学习可用 `config set microskills=on`，关闭机制用 `=off`，追加 `--global` 作用于所有仓库。单次会话停用可用 `TE_DISABLE=1 claude`；只停用 Codex 的循环干预可用 `TE_LOOPGUARD=off codex`。

Claude Code、Droid 与 Pi 可通过 `config set history_import=on --global` 导入较早会话；必须在插件尚未对该仓库学习前设置，导入产生的裁剪建议仍需手动 apply。反馈功能仅在用户选择 Share 后提交计数汇总，可用 `config set feedback=off --global` 停止询问。

## 架构与集成深度

`trace` 负责将不同宿主的日志转成统一轨迹；`ledger` 与 `pricing` 统一计费口径，含缓存价格与插件本身调用开销；`DomainAdapter` 隔离任务领域；`Stage` 提供任务前后及工具构建阶段接口。三套机制与插件宿主、实验 harness 解耦，便于新增日志适配器或领域。

插件侧通过宿主 hooks 在会话结束后更新事实与裁剪证据，循环干预则逐次工具调用运行。工具裁剪分别写 `.claude/settings.local.json`、`.codex/config.toml` 或 `.github/copilot/settings.local.json`；项目称只处理自己产生的设置，新增的本地配置会通过 `.git/info/exclude` 排除。如果设置文件不能安全修改，例如 Codex 配置已经被版本控制、JSON 无效或符号链接越出仓库，裁剪保留为建议。

## 实验结果如何理解

官方报告在 6 个仓库的 277 个 SWE-Bench 任务、5 组代理与模型组合中，平均成本下降 18.4%–30.9%，30 个「仓库 × 组合」单元均更便宜，Pass@1 在 5 组中有 4 组提高；另一组出现下降。因此应把它理解为特定实验条件下的成本与成功率权衡，而非任何项目都能达到的节省承诺。

该评估按仓库连续执行任务，正好能够累积经验；模型账单、任务类型、宿主工具集和缓存命中方式变化，都会影响实际收益。官方也报告 Web-Bench 与安全审计实验，但这些结果同样需要在自己的任务样本上重新验证。

## 优势、限制与采用建议

优势是改造范围小、可观察性明确、可逐项关闭、恢复路径具体，且把插件新增模型调用纳入成本核算。MIT 许可证也便于团队评估与集成。真正有价值的设计不是“压缩所有内容”，而是用仓库历史证据减少重复探索和无效循环。

限制在于宿主 hooks、日志格式与设置接口不断变化，多个实验性适配器缺乏完整端到端验证；工具裁剪粒度在不同宿主差异很大，裁掉整个 MCP server 可能比裁掉一个工具影响更广。Loop guard 不会自动终止失控任务，headless 场景仍需外部超时和预算控制。事实学习也有冷启动与过时问题；仓库迁移、测试流程变更后，应检查旧事实是否被纠正。

建议先记录一段不启用插件的同类任务成本与成功率，再以 `microskills=envfacts`、`toolprune=propose` 进行小范围试用。积累会话后比较真实账单、任务成功率、被恢复工具数和错误事实数，再决定是否开启完整模型复盘。不要仅用 token 数下降推断货币成本下降，尤其要考虑缓存价格。

## 趋势判断

截至取证时仓库有 9,368 stars、682 forks，最近推送为 2026-12-17 09:03:18 UTC，说明它已有关注且仍在维护；单次快照不能证明近期增长率或榜单位置。研究方向反映编码代理从“能够完成任务”转向“在固定成本下持续完成任务”：跨会话经验、工具预算和失败循环治理开始成为独立基础设施。

最值得继续跟踪的是新版本宿主兼容性、真实团队长期任务的节省数据，以及成功率是否稳定。若这些指标持续成立，它可成为多代理开发环境中的成本治理组件；如果工作流频繁切换仓库或宿主接口频繁破坏兼容，维护成本可能抵消节省。

## 官方证据与后续阅读

- [仓库与完整 README](https://github.com/microsoft/TokenEconomizer)：安装、支持版本、默认参数、结果与限制。
- [插件操作手册](https://github.com/microsoft/TokenEconomizer/blob/main/plugin/README.md)：全部命令、各宿主配置、卸载与故障排查。
- [架构说明](https://github.com/microsoft/TokenEconomizer/blob/main/docs/ARCHITECTURE.md)：日志、领域适配、成本账本和 Stage 边界。
- [插件 hooks 验证说明](https://github.com/microsoft/TokenEconomizer/blob/main/docs/PLUGIN.md)：宿主行为的实际验证范围。
- [实验复现入口](https://github.com/microsoft/TokenEconomizer/blob/main/experiments/README.md)：SWE-Bench、Web-Bench 的实验 harness 与命令。
- [官方项目页](https://tokeneconomizer.github.io)：交互式实验图表与案例。

结论：优先面向反复维护同一仓库的代理工作流；先测量、再逐项启用，收益应以总成本和任务成功率共同判断。
