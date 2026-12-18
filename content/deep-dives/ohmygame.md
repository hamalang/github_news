---
repo: WhiteTowerAI/ohmygame
name: ohmygame
category: games
source_url: https://github.com/WhiteTowerAI/ohmygame
docs_url: https://ohmygame.ai/docs/
language: TypeScript
stars: 6466
forks: 748
license: Apache-2.0
last_pushed: 2026-12-17T09:56:52Z
quick_summary: An open-source AI game-making studio that connects an agent, game canvas, asset generation, live preview, playtesting, and publishing in one local-first app.
---

# OhMyGame：把 AI 代理、资产和试玩放进同一个游戏工作室

![OhMyGame 的游戏工作室界面](assets/article-images/ohmygame.webp)

*图片：OhMyGame 官方仓库截图（[查看原图](https://github.com/WhiteTowerAI/ohmygame/blob/main/docs/assets/screenshot.webp)）。*

## 一句话判断

OhMyGame 面向想用自然语言启动游戏原型、再在可视化画布与代码间迭代的个人开发者。它把设计文档、代码、生成的图片／视频／3D／音频、浏览器试玩和发布入口接到同一个本地引擎；可接入自带模型密钥和现有编码代理，发布后也能为网页游戏提供多人房间、登录、存档和排行榜。它更像一个“代理驱动的游戏工作台”，不是一个单独的游戏引擎或基础模型。

## 项目与热度

截至 **2026-12-17** 的 GitHub API 快照，仓库有 **6,466 Stars、748 Forks**，主要语言是 TypeScript，许可证为 Apache-2.0；最近一次推送时间是 **2026-12-17 09:56:52 UTC**。README 将产品标为 Beta，并提示仍可能有粗糙之处。Stars、最近推送和 Beta 声明是趋势与成熟度线索，不代表独立质量评测。

Apache-2.0 授权适用于代码；README 明确说明 OhMyGame 的名称和 Logo 不在该许可证范围内。

## 它怎么工作

桌面应用、浏览器页面、omg 命令行和同一 Wi-Fi 下的手机连接到用户机器上的一个 OhMyGame engine。引擎管理项目、画布、聊天、生成任务、模型和代理连接、插件、预览浏览器，以及本地文件和发布流程。常见状态在 ~/.ohmygame；设置 OMG_HOME 可换目录。闲置 30 分钟后 engine 会停止，omg stop 可以立即停止。

Engine 和前端使用本机的 HTTP/JSON 接口通信；令牌保存在 engine 的运行时目录中。代理可在获准后调用项目文件、画布、生成、浏览器、试玩和分享能力。由聊天代理触发的写入、花费或发布操作受引擎的风险等级和确认规则管理；发布仍会要求确认。

## 快速上手

**安装。** macOS 可从 DMG 安装；Windows 使用 x64 安装程序；终端安装入口为：

    curl -fsSL https://github.com/WhiteTowerAI/ohmygame/releases/latest/download/install.sh | sh

脚本安装后可以运行 omg open 打开本机页面。README 还提供 Windows PowerShell 安装方式：

    irm https://github.com/WhiteTowerAI/ohmygame/releases/latest/download/install.ps1 | iex

Windows 安装程序当前尚未代码签名，首次运行时 SmartScreen 可能显示提醒。Linux 的安装脚本通过浏览器使用本地 Web UI；不应把它误认为原生 Linux 桌面包。具体系统支持和安装方式应以当前 [Release 页面](https://github.com/WhiteTowerAI/ohmygame/releases)为准。

**配置模型。** 应用不内置模型。首次启动时，在 Settings → Providers 接入一个模型服务商并提供自己的 API key；也可用 omg providers 查看服务商，用 omg provider key <provider> <key> 设置密钥。尽量通过设置界面或安全的密钥管理器配置，避免把真实 key 留在 shell 历史或日志里。聊天和生成请求使用自己配置的服务商，不包含每次运行的 OhMyGame 积分费；仍需遵循模型供应商自己的价格与使用条款。

**创建与迭代。** 从应用的新建项目入口创建项目，再在聊天中描述游戏玩法和目标平台。代理会起草设计文档、编写项目代码，在实时预览里运行，尝试玩游戏并在发现问题时尝试修复。可以在聊天里继续修改，也能在画布中整理设计文档和资产。Web 游戏（例如 Phaser、Three.js、React Three Fiber）是 README 推荐的入门路线；通用项目也可用其他引擎或技术栈。

**发布。** 用发布到链接的流程分享 Web 游戏；用户可在浏览器里游玩，并可选择将游戏列入社区。README 表示支持的多人游戏可获得房间以及玩家登录、存档和排行榜能力。发布需要登录账户；项目文件和 API key 默认留在本机，只有你明确发布的游戏会对外可见。

## 主要使用方式

1. **用内置 Pi 代理创作。** 将自己的模型服务商 key 配给 Pi；代理在项目聊天里工作并使用 OhMyGame 的游戏工具。Pi 随应用提供，但模型密钥由用户提供。
2. **接入已有编码代理。** Claude Code、Codex、Antigravity、OpenCode 等可以使用各自的程序和登录状态。对 Claude Code 或 Codex 运行 omg setup；其他代理可通过 omg mcp 使用 OhMyGame 的工具。omg chat send <message> 会给当前项目的最新聊天发送消息；omg chat list 和 omg chat show 用于查看聊天，omg chat agents 可列出已识别的代理及说明。
3. **在桌面、浏览器和命令行之间切换。** 共享同一个本地 engine 和项目状态。omg doctor 检查代理、试玩浏览器、插件程序和网络地址等运行条件；omg doctor --bundle report.zip 可打包脱敏诊断信息。
4. **用插件扩展创作流程。** 从应用的 Plugins → Discover 安装插件，也可以用 omg plugin add godot 安装 Godot 插件。官方插件覆盖 Godot、Unity、Unreal、Blender、Aseprite 和 Tiled 等工具；插件可提供 Agent 技能、命令、模型供应商、项目模板或工作区面板。
5. **为代理加 Skills。** 从 Skills → Discover、GitHub、文件夹或 ZIP 安装；可设为全局或单项目使用，也可把成功对话保存成 Skill。命令行形式如 omg skill add <source> 和 omg skill add <source> --project。提交和分发 Skill 前，应检查它的脚本与要求的权限。
6. **连接自己的 coding agent。** Claude Code 和 Codex 使用 omg setup；其他 MCP 客户端使用 omg mcp。代理能在聊天之外调用 OhMyGame 画布、素材生成、试玩等能力，具体命令由对应 agent 文档确定。
7. **构建多人网页游戏。** 官方 @ohmygame/game-sdk 为游戏接入多人房间、登录、云端存档和分享链接；具体 API 与协议版本见 [SDK 文档](https://github.com/WhiteTowerAI/ohmygame/tree/main/sdk)。这是托管能力，需要使用相应的服务配置，不是任意本地项目自动变成线上多人游戏。

## 资产与画布

生成图像、视频、3D、动画、配音、音效和音乐的能力通过服务商和插件提供。画布集中保存设计文档、图片与其他资产；Agent 可读取主设计文档并以其为实现依据。不同模型或服务可能要求单独安装插件、配置 key 或付费账户。项目能否直接导入某类资产，还取决于游戏引擎和插件的支持范围。

## 安装与开发注意点

- Release 包面向普通使用者；从源码开发需 Bun 1.4.5+、Node.js 22.18+ 和 Rust。仓库指引是 bun install --frozen-lockfile，然后 bun run dev；bun run check 执行类型检查、lint 和测试。这里仅据文档说明命令，没有执行 OhMyGame 本身。
- 项目及 API key 默认保存在本地。Prompt 会直接发送到用户选用的模型供应商；README 声明产品不发送使用分析或崩溃报告。发布功能需要账户。
- 插件可执行自己的 Node 进程，访问范围由引擎插件边界约束；文档提醒插件仍能建立出站网络连接。只安装可信来源插件，并审查其声明的权限、密钥目标主机和使用的程序。
- 聊天代理可能修改文件、运行命令、调用会消耗额度的生成工具或发布作品。建议先在可回滚的项目副本里尝试，仔细查看确认提示和差异。
- 游戏的浏览器试玩、分享和多人 SDK 依赖目标平台与引擎支持。README 特别指出 Web 游戏最适合起步；用 Godot／Unity／Unreal 等非 Web 引擎前先检查相应插件的导出和浏览器预览限制。

## 趋势与定位判断

该项目近期推送活跃，主题覆盖自然语言游戏构建、代理工作台、生成式资产和多人 Web 游戏；其仓库标签也与 game-development、ai-game-dev 等方向相符。它吸引人的地方是将“设计—编码—试玩—发布”连成一个循环，并允许替换代理和服务商。当前产品仍标为 Beta，因此更适合快速原型、学习和个人项目验证；正式团队采用前，应实测目标操作系统、游戏引擎、代理权限、资产成本、发布后数据归属和长期维护能力。

## 官方来源

- [GitHub 仓库与 README](https://github.com/WhiteTowerAI/ohmygame)
- [在线文档：首次运行](https://ohmygame.ai/docs/first-run/)
- [模型服务商说明](https://ohmygame.ai/docs/models/)
- [Engine、CLI 与 Agent 架构](https://github.com/WhiteTowerAI/ohmygame/blob/main/docs/engine.md)
- [插件合同与安装](https://github.com/WhiteTowerAI/ohmygame/blob/main/docs/plugins.md)
- [Skills 文档](https://github.com/WhiteTowerAI/ohmygame/blob/main/docs/skills.md)
- [多人游戏 SDK](https://github.com/WhiteTowerAI/ohmygame/tree/main/sdk)
- [最新发行版](https://github.com/WhiteTowerAI/ohmygame/releases/latest)
