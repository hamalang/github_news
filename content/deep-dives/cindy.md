---
repo: makecindy/cindy
name: Cindy
category: agents
source_url: https://github.com/makecindy/cindy
docs_url: https://www.cindy.app/docs/en/
language: TypeScript
stars: 11284
forks: 1556
license: Apache-2.0
last_pushed: 2026-12-17T10:26:49Z
quick_summary: Cross-device open-source AI agent for coding and everyday computer tasks, with model choice, parallel workers, plugins, chat entry points and automation.
---

# Cindy：跨设备的个人 AI 工作代理

![Cindy 的桌面代理工作区](assets/article-images/cindy.webp)

*图片：Cindy 官方仓库 README 展示图（[查看原图](https://github.com/makecindy/cindy/blob/main/.github/assets/hero-en.webp)）。*

## 项目定位

Cindy 是一个面向桌面和手机的开源 AI agent 应用，目标是让同一套工作流覆盖代码、文件、浏览器和桌面任务。它把任务工作区、模型连接、执行引擎、工具插件和跨设备控制放在一个产品里。仓库采用 Apache-2.0 许可证，包含桌面端、移动端及共享组件；普通使用者安装发行版即可，不需要先自行编译。

它的核心区别在于把“agent 如何执行任务”和“模型从哪里来”分开处理：用户可使用 Cindy 的模型服务、自己的订阅或 API key、本地/自托管模型；项目还将 Claude Code、Codex 和 Pi 等执行 harness 集成到工作流中。可用的组合取决于模型能力、授权方式、当前设备和任务类型。

## 快速开始

1. 从[官方产品下载页](https://cindy.app/download)选择桌面发行版。macOS 按 Apple silicon 或 Intel 选择 DMG，拖入 Applications 后启动；Windows 使用 x64 安装器；Ubuntu 使用对应架构的 `.deb`，Arch、Omarchy 和 Fedora 按下载页提供的用户级安装命令操作。
2. 首次打开时，可以登录 Cindy 账户以连接手机和其他设备，也可以选 **Skip Sign-In** 在本机使用。跳过登录并不等于离线模型已自带：仍需配置可用模型。
3. 打开 **Settings → Model Providers**，添加一种模型来源：登录已有订阅、粘贴提供商 API key、选择 Cindy AI，或连接已经运行的本地/自托管服务。自定义服务要填实际可访问的 endpoint 和 model ID。
4. 新建任务，选中要处理的项目目录，在消息框旁选择模型，先发一条短请求确认连接，例如 “Reply with OK.”。之后描述目标、相关文件和完成条件；同一会话可继续追问或修订结果。

官方步骤见[安装与更新](https://www.cindy.app/docs/en/start/install/)和[第一次任务](https://www.cindy.app/docs/en/start/first-task/)。

## 使用方式

### 编码和项目工作

在任务中选择包含代码的目录，点名文件并说明期望结果。Git 项目可启用 **Run in isolated copy**，让任务在自己的 worktree 中修改，减少并行任务相互覆盖。多步骤任务应给出明确的完成条件（例如要通过哪些检查），完成后检查 diff、测试结果和变更范围，再决定是否提交。接入 GitHub 或 GitLab 插件后，可以让 Cindy 跟进 PR/MR，处理 CI 失败、评审意见和冲突；自动修改依然应由人审查。参见[项目任务与 worktree](https://www.cindy.app/docs/en/work/tasks/)。

### 多代理与远程执行

可以把独立工作拆给并行 Workers，由 lead agent 汇总，再交给独立 reviewer 检查。可以为 Workers 分配任务并设置模型与推理强度；具体可用引擎取决于运行设备。使用独立 worktree 时便于并行，但集成结果仍需要审查。另可在设置中登记 SSH 主机、核对主机指纹后指定远程工作目录，把任务放到另一台机器上执行。远程任务可用的 provider、模型和文件附件受连接路线限制，应按对应设备可访问的模型来选。

### 浏览器、桌面和文档任务

除编码外，Cindy 可操作项目文件和集成工具，也可用浏览器、桌面应用及 Office 文档完成研究、编辑或日常流程。每项工作仍绑定于本机或已配置的远程工作目录；模型只会看到为任务提供的上下文。涉及本机控制、访问账号或外部服务的任务，应在任务级权限提示中确认范围，并检查最后产生的文件和操作记录。

### 手机、远程桌面和聊天入口

登录后，可在桌面端打开远程控制设置，用 Cindy 手机应用扫描配对二维码并在电脑上批准；手机能打开电脑上的已有任务并继续对话。若要查看或操作屏幕，还须在目标电脑打开 **Settings → Remote Connection → Allow remote desktop**，并按系统提示授予屏幕录制和辅助功能权限。使用完毕可断开连接或撤销设备的控制权限。

可以把 WeChat、Feishu/Lark、DingTalk、WeCom、Slack、Telegram 或 Discord 接到桌面端的 IM bot 设置。按平台说明完成账号授权或配置 bot token，并限制允许发起任务的用户；测试机器人回复后再邀请进入群聊。消息从聊天端创建任务，任务实际在已配置的电脑上运行。参见[手机连接](https://www.cindy.app/docs/en/devices/mobile/)和[聊天渠道](https://www.cindy.app/docs/en/channels/overview/)。

### 插件、Skills 与定时任务

插件市场可连接 GitHub、日历或其他服务：安装前先检查详情页声明的权限，随后完成第三方账号授权，并确认当前项目已启用该插件。Skills 则提供某类工作的方法说明，可通过对应命令或任务描述调用。定时任务可在 **Automation** 中指定周期、时区、设备、工作目录、输入文件和结果去向；保存后核对下一次运行时间，并在历史记录里检查运行设备与输出。定时工作要求承载它的电脑保持 Cindy 运行并处于在线状态。

更多步骤见[插件和 Skills](https://www.cindy.app/docs/en/plugins/overview/)、[模型路由](https://www.cindy.app/docs/en/models/routing/)及[定时任务](https://www.cindy.app/docs/en/work/automation/)。

## 架构与工作流

从使用者视角，Cindy 由几层组成：桌面端管理任务、目录和权限；Claude Code、Codex、Pi 等 harness 执行 agent 循环；模型连接提供推理；插件连接外部系统；Workers、worktree 和远程主机支撑并行或分布式执行；手机和聊天渠道负责远程查看及提交新任务。模型组可以从多个已连接模型中按设置路由，但并非所有模型都能执行所有操作。

任务的主要边界是“任务会话 + 工作目录 + 被授权的连接”。这个结构适合在多个 harness、模型和设备之间延续工作；它也意味着需要明确选择工作目录、确认外部服务权限，并在并行修改结束后整理各 worker 的结果。产品文档说明 Cindy 会携带会话和项目变更在设备间迁移，但进程、服务器、依赖构建产物和本机登录状态不会一起搬走。

## 适用场景

- 已使用多个编码 agent，希望从一个界面切换 harness、模型和任务目录。
- 需要让多个 agent 并行处理可拆分的项目任务，并用 worktree 隔离改动。
- 想从手机或工作聊天软件派发任务、查看进度，或远程操作常驻电脑。
- 希望把代码协作、浏览器/桌面工作、Skills、插件和固定周期的个人自动化放在同一个任务工作台。

若只需要可脚本化的命令行 agent，或只需要单一模型 API，Cindy 的跨设备应用层可能带来额外配置；它更适合需要编排多种工作入口的人。

## 限制与风险

- **模型费用和能力各异。** Cindy 客户端采用 Apache-2.0 许可证，但订阅、API 和托管模型遵循各自的价格及配额；上下文、工具调用和多模态能力也会因模型而异。官方文档将本地模型标为 Beta；使用前先确认硬件、服务端点、模型 ID 和所选执行引擎兼容。
- **本地和云端的边界需要逐项确认。** 任务选择的文件和上下文会提供给所选模型服务；应按该服务的数据政策决定能否发送敏感内容。登录后可启用设备发现等同步功能。官方发行版的 TapDB 使用统计默认开启，可在桌面或手机设置中关闭；会收集应用启动/回访、设备与系统版本，登录后还会记录所选模型和 token 总量，但不采集聊天提示、文件内容或工作目录。Skip Sign-In 本机模式不会向 TapDB 报送；在线心跳与统计开关相互独立。使用前应阅读[隐私与统计说明](https://www.cindy.app/docs/en/reference/privacy/)和所选模型服务的政策。
- **插件和聊天机器人扩大了授权面。** 插件可能读取或写入第三方系统；机器人也可能接收群组中的任务请求。仅安装需要的插件，限定发起人，并检查每个任务的确认卡及变更。
- **远程执行依赖设备在线。** 手机继续任务、远程桌面和自动化依赖目标电脑运行、网络可达及权限配置；远程 provider 也可能与本机登录或本地模型不兼容。
- **自主修改不代替工程审查。** Worktree 只能隔离文件变更，不保证实现正确；检查代码 diff、测试、外部操作和凭据处理后再合并或发布。

## 趋势判断

Cindy 对应一个正在形成的产品方向：agent 工具由“单个代码助手”扩展为桌面任务中枢，把模型供应、执行 harness、并行代理、设备访问和第三方工具整合起来。它的价值主要来自流程编排与跨设备连续性，而不是自研一个模型。

该方向的关键验证点是权限是否细到任务级、云端和本地数据路径是否透明、并行工作是否真正便于复核，以及不同模型/harness 组合是否稳定。Cindy 当前仓库活动和社区关注度较高（本次元数据快照为 11,284 Stars；规模是关注信号，不等同于采用质量），适合继续跟踪其插件生态、远程能力和工作流可靠性。

## 总结

Cindy 适合把多个 agent、模型和工作入口纳入一个个人工作环境：桌面承担任务和本机工具执行，手机及聊天渠道提供入口，Workers 与 worktree 支持并行，插件和自动化连接外部流程。上手路径是先在一个项目目录内配置模型、完成一项小任务，再逐步添加 worktree、远程设备和插件。正式使用前，重点核对模型费用、外部数据传输、插件授权范围与任务权限。

## 官方来源

- [Cindy GitHub 仓库与 README](https://github.com/makecindy/cindy)
- [Cindy Docs](https://www.cindy.app/docs/en/)
- [安装和更新](https://www.cindy.app/docs/en/start/install/) · [第一次任务](https://www.cindy.app/docs/en/start/first-task/)
- [模型连接](https://www.cindy.app/docs/en/models/overview/) · [智能路由](https://www.cindy.app/docs/en/models/routing/)
- [项目任务和 worktree](https://www.cindy.app/docs/en/work/tasks/) · [自动化](https://www.cindy.app/docs/en/work/automation/)
- [手机配对](https://www.cindy.app/docs/en/devices/mobile/) · [远程桌面](https://www.cindy.app/docs/en/devices/remote-desktop/) · [SSH 主机](https://www.cindy.app/docs/en/devices/ssh/)
- [聊天渠道](https://www.cindy.app/docs/en/channels/overview/) · [插件与 Skills](https://www.cindy.app/docs/en/plugins/overview/)
- [隐私政策](https://www.cindy.app/privacy/index.html) · [隐私与使用统计说明](https://www.cindy.app/docs/en/reference/privacy/)
