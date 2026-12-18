---
repo: OpenHands/OpenHands
name: OpenHands Agent Canvas
category: agents
source_url: https://github.com/OpenHands/OpenHands
docs_url: https://docs.openhands.dev/openhands/usage/agent-canvas/first-time-setup
language: TypeScript
stars: 95749
forks: 12867
license: MIT
last_pushed: 2026-12-17
quick_summary: 自托管的编码 Agent 控制台，可连接本机、Docker、远程或云端 Agent，并支持定时和事件触发的自动化。
---

# OpenHands Agent Canvas：自托管的编码 Agent 控制中心

![OpenHands Agent Canvas 的自动化界面](assets/article-images/openhands.png)

*图片：OpenHands 官方站点截图（[查看原图](https://assets.openhands.dev/screenshot/automation-preview.png)）。*

> 数据快照：2026-12-17。星标数、Fork 数和最近推送时间来自 GitHub 仓库 API；会随上游变化。安装与安全说明依据项目 README、架构文档和自托管指南整理，未在本机安装或复现。

## 项目解决什么问题

OpenHands Agent Canvas 是一个面向开发工作的自托管控制台。它把对话、终端、浏览器、文件、设置和自动化入口放在一个界面里，并允许在多个 Agent 后端之间切换。项目内置 OpenHands Agent，也可以连接 Claude Code、Codex、Gemini CLI、Pi、OpenCode，以及遵循 Agent Client Protocol（ACP）的 Agent。

它本身主要负责界面、后端选择与服务编排；Agent Server 执行实际的 Agent 操作，Automation Server 负责定时或事件触发的任务。因此，它更像运行和管理 Agent 的工作台，不是单独的模型或沙箱。

## 主要能力

- **多个执行位置**：本机、Docker 容器、虚拟机、远程 Agent Server 或 OpenHands Cloud。
- **多 Agent 后端**：在支持的后端之间切换；ACP 兼容 Agent 可以通过对应后端接入。
- **会话与开发工具**：在 Canvas 中查看对话、终端、浏览器和工作区文件。
- **模型配置**：按文档创建 LLM profile，使用所选模型服务商提供的凭据。
- **自动化**：连接 GitHub、Slack、Linear、Notion 等服务，根据计划或 webhook 事件启动任务；具体可用集成取决于 automation 定义和配置。
- **嵌入式组件**：npm 包还提供库入口，供其他 Web 应用嵌入 Canvas 的部分界面。

## 使用方式与快速开始

### 1. 本机运行，不启用沙箱

适合可信的个人开发环境和快速试用。要求 Node.js 24 或更新版本以及 `uv`。这种模式会让 Agent Server 直接运行在安装机器上；Agent 可以访问该机器的文件系统、执行命令并访问网络。只给它开放你愿意让 Agent 操作的项目。

```sh
npm install -g @openhands/agent-canvas
agent-canvas
```

启动摘要出现 `Main UI: http://localhost:8000/` 后打开该地址。也可以拆分启动：

```sh
agent-canvas --frontend-only
agent-canvas --backend-only
```

第一次使用时，按照 [First Time Setup](https://docs.openhands.dev/openhands/usage/agent-canvas/first-time-setup) 选择 Agent、检查后端、配置 LLM profile，然后新建会话。模型 API 凭据应在对应后端/配置界面按服务商文档设置。

### 2. 使用 Docker 沙箱

适合在本机试用时限制 Agent 进程对宿主文件的直接访问。安装并启动 Docker Desktop 或 Docker Engine；将待处理项目放入专用目录。容器内的 Agent 仍能访问挂载到 `/projects` 的内容，所以这个目录内的文件就是授权给 Agent 操作的范围。

macOS / Linux 示例：

```sh
export PROJECTS_PATH="$HOME/projects"
mkdir -p "$PROJECTS_PATH"

docker run -it --rm \
  -p 127.0.0.1:8000:8000 \
  -e AGENT_CANVAS_ALLOW_LAN_SESSION_KEY=true \
  -v openhands-state:/home/openhands/.openhands \
  -v "${PROJECTS_PATH}:/projects" \
  ghcr.io/openhands/agent-canvas:1.54.0
```

打开 `http://localhost:8000/canvas`。命名 Docker volume `openhands-state` 用于保留设置、密钥和对话。示例同时将宿主端口限制到 `127.0.0.1`；如果要在局域网或公网暴露服务，应移除会把 session key 注入界面的 `AGENT_CANVAS_ALLOW_LAN_SESSION_KEY=true`，配置强 `LOCAL_BACKEND_API_KEY`，并按自托管指南设置网络防火墙和 HTTPS。

Linux Docker Engine 的挂载目录必须允许容器内 uid 10001 读写。README 提供了 ACL/所有权建议，也列出一种对所有本机用户开放的权限命令；不要把这种宽权限做法用于保存密钥的 `.openhands` 状态目录。SELinux 环境还可能需要挂载标签。

### 3. 每个会话使用独立 Docker 沙箱

适合并行处理多个会话。Canvas 和外层服务仍在宿主机运行，由它为新对话创建独立容器；这并不等同于把整个 Canvas 和自动化服务也放进沙箱。要求 Node.js 24、`uv`、Docker，并确保启动用户可以运行 Docker：

```sh
npm install -g @openhands/agent-canvas
OH_CONVERSATION_RUNTIME=docker agent-canvas
```

各容器分别保留会话工作区和状态，但使用同一个宿主工作区的会话仍会共同改动这些文件。并行修改时宜使用不同目录或 Git worktree。已有本机会话不会自动迁移为 Docker 会话。

### 4. 从源码运行

适合贡献代码或开发 Canvas。本模式和不带沙箱的本机模式一样，会让 Agent Server 直接访问运行机器。要求 Node.js 24、仓库锁定版本的 npm，以及 `uv`：

```sh
git clone https://github.com/OpenHands/OpenHands.git
cd OpenHands
npm ci
npm run dev
```

`npm ci` 按提交的 lockfile 安装依赖；开发服务器地址同样会在启动摘要中显示。架构文档还列出 `npm run dev:minimal`、`npm run dev:static` 和 `npm run dev:mock`，以及独立应用和组件库的构建命令。

### 5. 在 VM 上自托管并供远程访问

官方指南建议先限制防火墙入站规则，再用 public mode 运行。此模式不会把 API key 写进前端，访问者需要在界面输入密钥。按官方指南在服务器上生成并安全保存 key，然后运行：

```sh
export LOCAL_BACKEND_API_KEY="$(openssl rand -base64 32)"
npx @openhands/agent-canvas --public
```

服务默认经 `127.0.0.1:8000` 的单一入口提供；需要公网浏览器访问时，应在前面配置 nginx/TLS，并按指南配置防火墙、域名、证书和反向代理。若通过本地 Canvas 使用远程机器，可在 Manage backends 中添加 HTTPS 地址与 session API key。具体步骤见[自托管指南](https://github.com/OpenHands/OpenHands/blob/main/docs/SELF_HOSTING.md)。

## 典型用例

1. **协助完成编码任务**：连接一个 Agent 后端，指定项目，要求它理解代码、修改文件并通过 Canvas 查看过程。
2. **并行任务**：开启多个会话并选择 Docker runtime，为会话隔离执行容器；若工作区相同，仍需自行处理文件冲突。
3. **远程常驻 Agent**：把 Canvas 放在专用 VM 上，使任务不依赖个人笔记本持续开机。
4. **重复工程流程**：借助 Automation Server 设置定时任务，或响应 webhook，触发报告生成、Issue 分解、代码检查等工作。自动化的集成范围由相应定义和外部服务权限决定。
5. **Agent 后端控制台**：在一个前端登记本地、团队远程和云端后端，按任务切换。

## 架构与组件边界

Canvas 是 React / TypeScript 前端与本地栈启动器，负责呈现对话、终端、浏览器、文件、配置、后端切换和自动化界面。核心执行层是独立仓库 [OpenHands/software-agent-sdk](https://github.com/OpenHands/software-agent-sdk) 中的 Agent Server REST API。浏览器端调用经 [TypeScript client](https://github.com/OpenHands/typescript-client) 接入；[OpenHands/automation](https://github.com/OpenHands/automation) 可负责调度、webhook 和运行记录。可选 ingress 代理把静态前端、Agent Server 和 automation 服务通过一个本机入口提供。

这些边界意味着：Canvas 前端并不提供执行隔离；隔离取决于后端运行方式。自动化任务也必须有 Automation Server 支持，单有静态 UI 不会自动定时运行 Agent。

## 优点、限制和安全边界

**优点**：支持多类 Agent 和多种部署后端；既可本地使用，也能构建远程常驻工作台；项目把手动对话与定时/webhook 自动化放在同一控制面；官方文档区分了 Canvas、Agent Server、SDK 与自动化服务的职责。

**限制和注意事项**：

- 无沙箱模式下，Agent 对宿主机文件、命令执行和网络拥有与运行用户相关的访问能力。Docker 模式只隔离未挂载的宿主内容；挂载到 `/projects` 的目录仍可被 Agent 读写。
- 多容器模式只为会话运行环境创建容器；Canvas、automation 和宿主服务不因此自动隔离。
- 远程服务的 API key 等于使用 Agent Server 的权限凭据。自托管指南要求按生产机器保护，先配置防火墙、公网模式和强密钥；不要公开暴露管理端口。
- 官方自托管文档指出，Canvas 内嵌编辑器与主界面共享浏览器来源；同源脚本可访问浏览器 localStorage 中登记的后端密钥。这是部署威胁模型的一部分，公网部署应审慎评估并限制访问。
- 自动化会代表配置者访问 GitHub、Slack、Linear 等外部服务。需要按最小权限发放外部凭据，并审查任务定义和触发条件。
- 模型和后端的行为取决于所选 Agent、LLM、工具权限与配置；项目的高星数或 CI 标记本身不构成对安全性、输出正确性或成本的保证。

## 趋势与成熟度判断

截至 **2026-12-17**，GitHub 仓库 API 显示 95,749 stars、12,867 forks，仓库创建于 2024-03-13，默认分支在当天仍有提交；README 标示 Agent Canvas 版本 v1.54.0，最新 Release 页面显示该版本发布于 2026-12-12。该证据表明项目受关注且仍在维护。数字是采集时的总量快照，不能单独代表近期增速或产品质量。

一个值得关注的方向是把编码 Agent 做成可切换后端、可持久运行和可自动触发的工作台。这也提升了部署复杂度：Agent Server 本质上能执行代码并访问文件与网络，因此权限、沙箱和部署隔离比普通聊天 UI 更关键。评估时宜先用专用工作区和低权限凭据试跑，再按需要接入远程服务与自动化。

## 官方来源

- [仓库 README 与 Quickstart](https://github.com/OpenHands/OpenHands#quickstart)
- [架构概览](https://github.com/OpenHands/OpenHands/blob/main/docs/architecture.md)
- [自托管与安全加固指南](https://github.com/OpenHands/OpenHands/blob/main/docs/SELF_HOSTING.md)
- [首次设置指南](https://docs.openhands.dev/openhands/usage/agent-canvas/first-time-setup)
- [LLM profiles 配置](https://docs.openhands.dev/openhands/usage/settings/llm-settings#llm-profiles)
- [ACP Agents](https://docs.openhands.dev/openhands/usage/agent-canvas/acp-agents)
- [预置自动化](https://docs.openhands.dev/openhands/usage/agent-canvas/prebuilt-automations)
- [v1.54.0 Release](https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0)
