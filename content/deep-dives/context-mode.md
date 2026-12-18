---
repo: mksglu/context-mode
name: context-mode
category: tools
source_url: https://github.com/mksglu/context-mode
docs_url: https://contextmode.ai/docs/engine/install
language: JavaScript
stars: 41946
forks: 2763
license: ELv2
last_pushed: 2026-12-17T07:20:34Z
quick_summary: 本地运行的 Agent 上下文节省插件，把大段工具输出放进 SQLite 索引，只把任务需要的片段返回给模型。
---

# Context Mode：把工具输出留在本地索引中

![Context Mode 的上下文压缩流程图](assets/article-images/context-mode.png)

*图片：Context Mode 官方仓库流程图（[查看原图](https://github.com/mksglu/context-mode/blob/main/docs/assets/readme/fig-flow-dark.png)）。*

## 项目定位

Context Mode 是一个面向编码代理的本地插件。它拦截或引导容易产生大输出的工具调用，把完整结果写入用户目录下的 .context-mode/context.db，再把摘要或检索片段返回给 Agent。这样，读取网页、日志、测试输出、Git 历史或 API JSON 时，模型上下文不会被整份结果占满。项目 README 称插件支持 11 个编码 Agent，包括 Claude Code、Codex、Gemini CLI、Qwen Code、Pi、OMP、OpenCode、Copilot CLI、Kiro、VS Code Copilot 和 ZCode；插件本身免费、本地运行，并声明不发送使用遥测。

它的核心价值是把计算和保存原始数据与让模型阅读哪些内容分开。需要完整数据时仍可在本地数据库中搜索，模型上下文只接收与问题相关的小片段。这适合长会话和高输出命令，但不会提升模型推理能力，也不会自动判断所有命令是否安全。

## 快速开始

当前 npm 包要求 Node.js 24.15.0 或更高版本；Windows 还需要 Git for Windows，因为沙箱命令使用 Git Bash。最通用的安装和配置路径是：

    node --version
    npm install --global context-mode
    context-mode setup
    context-mode doctor

setup 会显示计划、备份已有配置，并写入对应 Agent 的 MCP、hooks 和 skills；如果某一步中断，会尝试恢复备份。配置完成后重启 Agent，在会话中运行 /ctx-doctor 或调用 ctx_doctor，确认每项检查为 PASS。Codex 也可以使用官方插件入口：

    codex plugin marketplace add mksglu/context-mode
    codex plugin add context-mode@context-mode
    npm install --global context-mode
    context-mode setup --agents codex

Claude Code、Gemini CLI 等宿主有各自的原生安装方式，具体命令以官方 README 对应区块为准。升级和移除可以使用：

    context-mode upgrade
    context-mode setup --remove
    npm uninstall --global context-mode

安装前后应固定 Node 和插件版本，尤其是团队共享配置时。升级后重新运行 doctor，因为部分宿主会在插件更新后再次要求信任 hooks。

## 使用方式

安装后，Agent 仍用原来的工具工作。hooks 在工具调用前检查调用类型和输出大小，命中规则时提示使用对应的 ctx_* 工具。常用工具如下：

| 工具 | 用途 |
| --- | --- |
| ctx_execute | 在本地执行 JavaScript、Python 或 shell，只把脚本打印的结果返回上下文。 |
| ctx_batch | 批量执行多条命令，索引结果并按查询词返回匹配片段。 |
| ctx_index | 把文件、文本或 URL 内容放入项目索引。 |
| ctx_search | 在当前会话、工作树或整个项目范围内检索已索引内容。 |
| ctx_resume | 读取压缩前留下的会话状态或指定记录。 |
| ctx_stats | 查看原始输出、进入上下文的字节数以及节省比例。 |
| ctx_doctor | 检查安装、Node、MCP、hooks 和配置。 |
| ctx_purge | 按会话、来源或项目删除已索引数据。 |

典型流程是先让 Agent 在 sandbox 中处理数据，再打印结构化结果。例如分析 5000 条 JSON，不需要把完整数组交给模型：

    ctx_execute(language: javascript, code: fetch JSON and print summary, intent: 统计最长标题和匹配数量)

如果要读一份大文件，可先索引，再搜索关键词：

    ctx_index(path: build.log)
    ctx_search(query: timeout failed, scope: project)

ctx_batch 适合同时查看安装日志和 Git 历史；ctx_stats 适合在一次任务后核对节省效果。长会话发生 compaction 后，Agent 用 ctx_resume 找回本地状态，再用 ctx_search 检索之前的输出。通过 ctx_purge 清理时要确认来源，因为该删除操作不可撤销。

## 技术路线

一次大输出调用通常经过四步。首先，PreToolUse hook 检查用户的 deny 规则、WebFetch、curl 或 wget、构建命令、超出 16,384 字节的完整文件读取，以及 cat 或 tail 等整文件输出。其次，命中规则时停止原调用，并告诉 Agent 应改用哪个 ctx_* 工具。第三，sandbox 从参数列表启动脚本；只有脚本主动打印的内容回到模型，执行上限由 EXEC_TIMEOUT_MS 控制，默认和最大值为 600,000 毫秒。最后，完整输出按不超过 4,096 字节分块，写进 SQLite FTS5 索引。

搜索同时使用词语索引和 trigram 索引，并用 BM25 与 Reciprocal Rank Fusion 合并结果。词语索引适合自然语言，trigram 索引适合路径、标识符和单词片段；返回的每个片段默认不超过 800 字节。每个项目单独保存数据库，默认位置为 .context-mode。这样会话、工作树和项目范围可以分开检索，也让不同项目的数据边界更清楚。

## 基准与适用场景

官方 2026 年 11 月 1 日的基准使用每行 5 次运行的中位数，只统计原始输出至少 10 KB 的 36 行，并以 1 KB 等于 1,024 字节。报告的整体中位数是 99.4% 的输出字节留在上下文之外；sandbox 类任务中位数 99.5%，hook redirect 为 99.8%，完整会话为 98.8%，检索回复因需要携带匹配文本而为 77.2%。这些数字来自作者提供的固定样本、macOS arm64 和特定版本，适合说明机制，不应当当成所有项目和模型的保证值。

适合使用的任务包括：

- 对大型 JSON、日志、测试输出或 Terraform 计划做计数、筛选和聚合。
- 阅读大网页、API 回复或源码文件，但只需要其中少量证据。
- 长时间调试，在 compaction 后继续搜索先前的输出。
- 让多个 Agent 使用同一工作树中的索引，减少反复读取文件的上下文成本。
- 用 ctx_stats 观察一个团队工作流中哪些命令产生了主要上下文开销。

## 安全、隐私与限制

插件把索引和使用数据放在本机，README 声明没有遥测；网络访问主要发生在用户主动用 ctx_index 抓 URL、运行 doctor 检查更新、升级 npm 包，或发送用户按键确认的调试报告时。URL 抓取会阻止私有和 link-local 地址，并在重定向时重新检查地址。doctor 会遮盖常见 token、密码和 API key 形式，但团队仍应把数据库视为敏感数据，按项目权限保护 .context-mode，任务结束后用 ctx_purge 清理。

sandbox 主要表示输出留在索引而不是模型上下文。ctx_execute 仍以当前用户身份运行，继承文件、网络和环境权限；它不是自动的操作系统隔离容器。应保留宿主 Agent 的命令审批，避免关闭确认或把不可信代码直接交给本地执行。对于生产凭据、删除命令和网络写操作，仍需使用最小权限、隔离工作树和人工复核。

还要考虑几个工程限制：Node 版本要求较新；hooks 依赖宿主的插件接口，宿主升级可能改变配置；搜索结果是片段，复杂问题仍需 Agent 回读原始来源；索引增长和清理需要团队自己管理；ELv2 是 source-available 许可证，若要把项目作为大部分功能相同的托管服务提供，需要先审查许可证条款。Context Mode Gateway 是独立的托管产品，使用账号和订阅，数据边界与本地插件不同，不能把二者混为一谈。

## 趋势判断

Context Mode 代表 Agent 工具链从把所有输出塞进上下文转向本地执行、索引、按需检索。它与长上下文模型互补：模型窗口变大仍不等于读取和保留大规模工具输出的成本消失。后续评估应关注宿主兼容性、索引恢复速度、搜索质量、权限提示和 Node 依赖变化；Stars 和 npm 下载量只能反映关注与安装信号，不能替代在目标项目上的重放测试。

## 官方来源

- [GitHub 仓库与完整 README](https://github.com/mksglu/context-mode)
- [官方安装指南](https://contextmode.ai/docs/engine/install)
- [工具参考](https://contextmode.ai/docs/engine/tools)
- [sandbox 与 Code Mode](https://contextmode.ai/docs/engine/sandbox)
- [搜索与 SQLite 索引](https://contextmode.ai/docs/engine/search)
- [基准方法](https://contextmode.ai/docs/engine/benchmarks)
- [安全指南](https://contextmode.ai/docs/engine/security)
- [隐私说明](https://contextmode.ai/docs/engine/privacy)
- [许可证文件](https://github.com/mksglu/context-mode/blob/main/LICENSE)
