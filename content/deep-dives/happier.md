---
repo: happier-dev/happier
name: happier
category: tools
source_url: https://github.com/happier-dev/happier
docs_url: https://docs.happier.dev
language: TypeScript
stars: 2808
forks: 307
license: MIT
last_pushed: 2026-12-17T10:26:28Z
quick_summary: Web, Desktop & Mobile client and orchestrator for Codex, Claude Code, OpenCode, Pi, Cursor, Grok, Antigravity, Kimi, Augment Code, Qwen, fully end-to-end encrypted
---

# Happier：跨设备编排编程代理的控制中心

![Happier 的桌面多代理会话控制台](assets/article-images/happier.png)

*图片：Happier 官方仓库桌面截图（[查看原图](https://github.com/happier-dev/happier/blob/dev/.github/desktop-2000.png)）。*

## 项目定位

Happier 把运行在自己电脑、服务器或 dev box 上的编程代理集中到一个多设备控制台。桌面端、手机端和网页端共享会话列表；用户可以从任意设备启动、跟进、审批和引导 Claude Code、Codex、OpenCode、Pi 等代理，也可以在同一会话中切换代理、派生子代理、审查 diff 和提交 Git 变更。项目是 MIT 许可证的开源软件，提供托管云和自托管中继两种部署路线。

它解决的是“代理已经能改代码，但人无法持续看管很多远程会话”的协调问题。Happier 不提供一个新的大模型，而是管理现有代理、模型订阅、工作目录、机器连接和人类审批。任何支持 ACP 的代理都可以在设置中加入，因此支持范围会随着 ACP 生态和内置适配器变化。

## 安装与快速开始

官方推荐先安装桌面应用，它会同时配置 CLI 和 daemon。macOS、Windows 和 Linux 的下载入口是 https://happier.dev/download。偏好终端时，可以直接安装 CLI 和守护进程：

    # macOS / Linux
    curl -fsSL https://happier.dev/install | bash

    # Windows PowerShell
    iwr https://happier.dev/install.ps1 -useb | iex

    # 也可以直接安装 npm 包
    npm install -g @happier-dev/cli

首次运行按登录提示绑定 Happier Cloud 或自托管中继。然后在项目目录中启动会话：

    happier            # 启动默认代理（通常为 Claude Code）
    happier codex      # 启动 Codex 会话
    happier opencode   # 启动 OpenCode 会话
    happier --help     # 查看当前版本支持的其他代理和命令

在移动端安装 iOS 或 Android 应用，用同一个账号登录即可看到机器、会话和设置。网页端可以使用 https://cloud.happier.dev。新会话也可直接在应用中创建：选择机器、项目文件夹、代理和模型，不必打开终端。

如果代理运行在远程电脑或 dev box，可以从本机通过 SSH 注册：

    happier machine setup --ssh user@host
    happier auth pair-remote --ssh user@host

远程主机没有浏览器时，可运行 happier auth login --no-open --method web，再把输出的授权 URL 交给已有浏览器批准。安装器发布签名、daemon 的生命周期和更新策略应以当前机器与 daemon 文档为准。

## 使用方式

### 跨设备跟进同一会话

在终端启动的代理会同步到桌面、手机和浏览器。用户可以在电脑继续输入，在手机上查看工具调用或审批请求，在网页里浏览完整历史。会话 ID、历史和设置会保留，便于离开电脑后继续工作。消息队列允许代理执行一轮时先排入后续要求，再调整顺序或编辑内容；steering 可以在不中断当前轮次的情况下补充方向。

### 并行会话与跨代理切换

每个会话可以选择不同机器、工作目录、代理和模型，多台机器的会话在同一个列表中显示。需要时可把 Claude 会话原地切到 Codex，或反过来；Happier 保留会话标识和近期上下文，并向新代理提供摘要。一个会话也能委派任务给另一个代理做规划、代码审查或实现，适合把主任务和独立检查拆开。

### Diff、Git 和 worktree

应用内可以查看代理修改的文件和差异，给具体代码行写批注，再把批注发回同一会话或新会话。Git 面板支持暂存、提交、推送、创建分支和发起 pull request。新会话可在现有目录中运行，也可以为本地或远程分支创建独立 worktree，降低多个代理同时修改同一工作区的冲突。

### 机器、终端和 MCP

连接机器后，Happier 可以浏览会话目录、编辑文件并打开内嵌终端。通过 happier mcp serve，其他 MCP 宿主可以创建会话、发送消息和执行会话操作；机器上的 MCP 服务器也可一次配置后供多个代理使用。对于长期运行的 VPS，可把 daemon 留在服务器上，把手机作为审批和观察入口。

### 自托管中继

希望控制网络和存储边界时，可以安装自己的 relay：

    happier relay host install --mode system
    happier relay host install --ssh user@host --mode system

官方也提供 Docker 和 Proxmox 路径。自托管的是中继和同步服务，代理进程仍在用户自己的机器上运行；模型请求由各个代理直接发送给其配置的模型提供方。

## 架构与数据边界

Happier 由客户端、relay、daemon 和代理适配器组成。手机、桌面和浏览器客户端通过 hosted 或自托管 relay 同步会话；每台工作机器上的 daemon 负责启动和管理 Claude Code、Codex、OpenCode 等本地进程，并把状态转发给客户端。代理与模型提供方之间的请求不需要绕经 Happier 模型服务。

默认情况下，代码、提示词、消息和对话内容在离开设备前就已端到端加密，relay 只能看到同步所需的会话 ID、时间戳、轮次状态和用量元数据。自托管部署可以自行选择存储策略和服务器配置，但仍需保护账户、配对令牌、daemon 所在机器和中继主机。端到端加密保护中继读取内容的能力，不会限制代理本身在工作目录中执行命令的权限。

## 适用场景

- 需要在手机上审批和引导办公室或家中电脑上的编码代理。
- 同时管理多台机器、多个仓库和一批并行代理会话。
- 让一个代理负责实现，另一个代理负责审查、测试或生成计划。
- 让代理在独立 Git worktree 中并行开发，再从移动端完成 diff 审查和提交。
- 团队希望使用自托管中继，或需要把会话控制能力接入自己的 MCP 工作流。

只想在本机偶尔运行一个代理时，Happier 的账号、relay、daemon 和多端同步会增加部署面；它的价值主要在于远程控制、并发会话和持续审批。

## 限制与安全边界

1. Happier 编排现有代理，并不替代代理自己的模型、工具和权限模型。模型质量、上下文限制、速率和订阅费用由 Claude、OpenAI、OpenCode 等对应服务决定。
2. daemon 会以安装用户的权限启动代理。代理可以读取工作区、执行命令和使用已有凭据；必须在正确的用户账户、目录和网络边界下运行，尤其不要把生产密钥或未审查仓库直接交给自动化会话。
3. 端到端加密不等于所有元数据都隐藏。relay 仍需要路由会话，托管服务或自托管运营者可以看到会话标识、时间和状态等元数据；自托管主机还承担日志、备份和更新责任。
4. SSH 配对、移动端登录、推送通知、共享会话和公开只读链接都会扩大账户的可达面。应及时撤销遗失设备，限制共享权限，并确认哪些成员可以审批工具调用或提交代码。
5. 跨代理切换依赖各适配器的会话摘要和能力映射。代理、模型、工具或权限并不总能一一对应；切换后应重新检查工作目录、当前分支和待执行操作。
6. stable、preview、dev 发布渠道的功能和兼容性不同。升级前固定版本，验证 daemon、客户端和 relay 的版本组合，并保留回滚路径。本报告依据当前官方 README 和文档整理，未在本次研究中安装或运行 Happier。

## 趋势判断

Happier 体现了编程代理从“单个终端工具”走向“多设备控制平面”的方向。它把并行会话、跨代理委派、移动审批、Git 审查和自托管加密放进同一个工作流，直接回应了代理数量增加后的人类协调成本。后续观察重点应放在 ACP 兼容代理数量、跨代理上下文保真度、远程 daemon 的升级和恢复体验、默认权限设置以及自托管部署的运维成本。Stars 和下载量能说明兴趣，但不能替代对加密实现、权限控制和长时间运行稳定性的审查。

## 官方来源

- [GitHub 仓库与英文 README](https://github.com/happier-dev/happier)
- [中文 README（安装、架构、自托管与安全）](https://github.com/happier-dev/happier/blob/main/README.zh-CN.md)
- [官方文档首页](https://docs.happier.dev)
- [CLI 文档](https://docs.happier.dev/apps/cli)
- [机器与 daemon](https://docs.happier.dev/apps/daemon)
- [会话审批与收件箱](https://docs.happier.dev/sessions/inbox-and-approvals)
- [跨代理继续会话](https://docs.happier.dev/sessions/continue-with-another-agent)
- [自托管运行时](https://docs.happier.dev/self-hosting/self-host-runtime)
- [加密与安全](https://docs.happier.dev/security/encryption)
- [MCP 服务器模式](https://docs.happier.dev/extending/happier-as-mcp-server)
- [MIT 许可证](https://github.com/happier-dev/happier/blob/main/LICENCE)
