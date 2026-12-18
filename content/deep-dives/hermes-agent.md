---
repo: NousResearch/hermes-agent
name: hermes-agent
category: agents
source_url: https://github.com/NousResearch/hermes-agent
docs_url: https://hermesagent.com/docs
language: Python
stars: 273720
forks: 62466
license: MIT
last_pushed: 2026-12-17T10:22:54Z
quick_summary: A persistent, model-agnostic personal agent with a terminal interface, messaging gateway, tools, memory, skills, and scheduled automation.
---

# Hermes Agent：可持续运行的通用个人代理

![Hermes Agent 官方横幅](assets/article-images/hermes.png)

*图片：Hermes Agent 官方仓库横幅（[查看原图](https://github.com/NousResearch/hermes-agent/blob/main/assets/banner.png)）。*

## 项目定位

Hermes Agent 是 Nous Research 开发的开源通用代理。它把对话、模型调用、工具执行、记忆和渠道连接组织在一个能长期运行的 agent 中。它既能作为终端助手，也能通过后台 Gateway 接入聊天平台；项目强调跨会话记忆、把重复工作沉淀成 Skills，以及在本地、容器或远程终端中执行任务。仓库采用 MIT 许可证。

截至本次数据快照，仓库约有 27.4 万 Stars。这个规模说明项目获得了很高的关注，但不代表所有渠道、工具或安全配置都适合直接用于生产。下文把项目当前文档里的能力与建议分开说明。

## 安装与首次配置

Linux、macOS 和 WSL2 可用官方安装器安装 CLI；Windows 有 PowerShell 原生安装路径。macOS 和 Windows 用户也可选择 Hermes Desktop。

    curl -fsSL https://hermesagent.com/install.sh | bash
    source ~/.bashrc    # zsh 用户改为 source ~/.zshrc
    hermes doctor
    hermes setup

首次配置时选择模型提供方，并确认所选模型支持至少 64K tokens 的上下文窗口。也可运行 hermes model 单独更换提供方与模型。使用 Nous Portal 的简化路径是：

    hermes setup --portal

完成配置后，运行 hermes 打开终端对话。需要查看或修改工具权限时使用 hermes tools；常见诊断和升级命令是 hermes doctor 与 hermes update。配置把普通设置写在 ~/.hermes/config.yaml，把密钥和令牌放在 ~/.hermes/.env。不要把包含密钥的 .env 提交到代码仓库。

Windows PowerShell 的原生安装命令：

    iex (irm https://hermesagent.com/install.ps1)

安装方式、数据目录和平台支持随安装器版本而异；部署服务器前应查阅官方安装指南和平台支持表。

## 使用方式

| 入口 | 适用方式 | 开始命令 |
| --- | --- | --- |
| CLI / TUI | 交互问答、编码、终端和文件任务 | hermes 或 hermes --tui |
| Desktop | 在本机桌面聊天并管理 agent | 安装 Hermes Desktop 后打开 |
| Messaging Gateway | 从 Telegram、Discord、Slack、WhatsApp、Signal、Email 等渠道发任务 | hermes gateway setup，然后 hermes gateway start |
| 定时自动化 | 定期生成报告、检查或执行例行任务 | 在已配置的 CLI 或 Gateway 会话中创建 cron 任务 |
| Skills | 重复使用一套步骤，例如发布、检查或部署流程 | hermes skills browse；在对话中用 /技能名 调用 |
| MCP | 通过外部 MCP 服务添加工具 | 在工具设置中配置并检查服务权限 |

本机 CLI 首次聊天先验证一个普通请求和文件读取，再按需开启其它工具：

    hermes
    hermes --continue
    hermes tools

如果需要共享聊天入口，先完成 CLI 模型配置，再配置 Messaging Gateway：

    hermes gateway setup
    hermes gateway start
    hermes gateway status

Gateway 是后台进程，连接多个渠道、路由会话并分发消息。不同渠道的线程、文件、图片、语音等能力各有差异，具体支持情况以 Gateway 文档的平台对照表为准。启用机器人时还需要配置渠道令牌和用户授权策略。

## 能力与工作流

Hermes 的核心是一个通用 agent loop：读取当前会话和提示上下文，调用选定的模型；若模型请求工具，则将调用交给工具注册表和执行后端，再把结果送回模型，直到回复或达到停止条件。入口层包括终端、Gateway、API、批处理和编辑器集成；底层共享会话持久化、模型提供方解析、工具调度和配置。这样的结构允许同一套对话与工具逻辑在本地终端和聊天平台复用。

内置工具覆盖终端和文件、网页搜索与提取、浏览器自动化、图像理解与生成、语音、任务规划、子代理委派、持久记忆、会话检索及定时任务。工具可通过 Hermes 的工具配置启用，也能使用插件和 MCP 服务扩展。可选终端后端包括本地执行、Docker、SSH、Daytona、Modal、Vercel Sandbox 等；各后端的持久性、网络、密钥和资源边界并不相同。

持久记忆与技能承担不同职责：记忆保存跨会话有用的个人或项目事实；Skills 是任务流程说明，代理可在匹配任务时读取并复用，也能在实践中整理或改进。会话储存支持全文检索，适合追溯之前的决策。子代理和代码执行则用于并行拆分步骤，降低在主对话中逐条搬运中间结果的需要。

## 适用场景

- 个人工作助理：在终端或常用聊天渠道中委托研究、整理文件、检查代码和写作任务。
- 长期项目支持：保留项目上下文，检索过往会话，把稳定步骤沉淀成 Skills，减少反复解释。
- 远程执行：把 Gateway 部署在常开主机或服务器，再用手机聊天发送任务；使用 SSH 或容器后端隔离代码运行环境。
- 例行工作：按计划生成日报、备份提醒或周期性仓库检查，并将结果发回配置的聊天渠道。
- 代理实验：切换模型提供方，接入 MCP，组合工具并行运行多步研究与开发流程。

如果只需要一个封装单一模型 API 的聊天框，Hermes 的 Gateway、记忆和自动化会增加部署与配置成本；如果要使用本机文件或开发环境执行任务，则其终端和工作区能力更有价值。

## 限制与安全边界

1. 模型提供方仍决定模型质量、可用性、延迟和费用；浏览器、搜索、语音等能力也可能依赖额外工具、凭证或服务。跨提供方切换不意味着配置和能力完全一致。
2. 本地终端后端能访问其运行用户权限范围内的文件和命令。审批机制会识别危险命令并根据 smart、manual 或 off 模式处理；将 approvals.mode 设为 off 或启用 YOLO 会绕过常规确认，日常环境不应这样配置。
3. 对不可信代码或高影响操作，应优先使用 Docker、SSH 等隔离后端，并把工作目录、凭据、网络访问和用户授权收紧到任务所需范围。容器不是自动的完整安全边界，仍需按部署设置检查挂载、权限和持久化数据。
4. Gateway 对消息渠道有令牌、配对、白名单等配置。若将机器人加入群组，应明确哪些成员可以发消息、批准命令或管理 agent；不要把个人私有代理无意开放给整个群聊。
5. 记忆、Skills、会话历史和定时任务会保存长期信息并可能继续执行。应定期检查代理写入的内容、清理不再需要的自动化，并备份 ~/.hermes 数据目录。
6. 安装器下载运行代码并配置依赖；更新会改变本机执行代码。部署前固定并记录版本，在隔离环境验证升级与回滚路径。

以上是基于官方仓库和文档的功能分析，没有在本次研究中安装或运行 Hermes。命令、渠道和模型名单可能随上游更新。

## 趋势判断

Hermes 代表“常驻个人代理”的路线：CLI、桌面端和消息渠道共享 agent 与长期状态，模型与执行后端可分别替换。持久记忆、技能沉淀、调度和多代理让它从一次性问答转向持续服务，但也把凭证、授权、沙箱和运行成本变成部署者必须管理的一部分。观察其后续发展时，可以分别跟踪新渠道和工具的覆盖、默认权限与隔离设计、跨版本兼容性，以及安装、升级和备份的维护体验；单看 Star 总量不能说明这些能力是否稳定。

## 官方来源

- [GitHub 仓库与 README](https://github.com/NousResearch/hermes-agent)
- [官方文档首页](https://hermesagent.com/docs)
- [快速入门：安装、模型配置与首次对话](https://hermesagent.com/docs/getting-started/quickstart)
- [工具与终端后端](https://hermesagent.com/docs/user-guide/features/tools)
- [记忆系统](https://hermesagent.com/docs/user-guide/features/memory)
- [Skills 系统](https://hermesagent.com/docs/user-guide/features/skills)
- [Messaging Gateway 与平台能力](https://hermesagent.com/docs/user-guide/messaging)
- [安全模型与命令审批](https://hermesagent.com/docs/user-guide/security)
- [架构说明](https://hermesagent.com/docs/developer-guide/architecture)
- [MIT 许可证](https://github.com/NousResearch/hermes-agent/blob/main/LICENSE)
