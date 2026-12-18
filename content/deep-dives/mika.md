---
repo: wangzan101/Mika
name: Mika
category: agents
source_url: https://github.com/wangzan101/Mika
docs_url: https://github.com/wangzan101/Mika/tree/main/docs
language: Kotlin
stars: 11597
forks: 2597
license: Apache-2.0
last_pushed: 2026-12-17T09:50:03Z
quick_summary: 面向 Android 的本地优先 AI 手机代理，可在后台操作应用、浏览网页、处理文件和执行自动化。
---

# Mika：住在手机里的 Android AI 代理

![Mika 的 Android 手机代理界面](assets/article-images/mika.webp)

*图片：Mika 官方仓库演示图（[查看原图](https://github.com/wangzan101/Mika/blob/main/docs/media/readme/app-ask-screen-save.webp)）。*

## 项目定位

Mika 把自然语言任务交给手机上的代理执行：它能在后台屏幕打开应用、读取界面、点击和输入，访问网页，运行 Python/Node/shell，处理文件，拨打或接听电话，并把结果回到聊天中。项目强调“没有 Mika 中继服务器”：对话、屏幕内容和截图只发送到用户配置的模型提供商；代理本身免费，采用 Apache-2.0。

它的关键差异是“操作任意应用”，而不是为每个应用写 API 适配器。手机助手通过 Android 无线调试启动，应用在独立的后台虚拟屏幕运行，主屏幕可以继续使用。

## 快速开始

1. 从 [Releases](https://github.com/wangzan101/Mika/releases/latest) 安装 APK。聊天、网页和文件功能需要 Android 10+；操作手机应用需要 Android 12+，官方建议 Android 14+。Linux 沙箱目前要求 arm64 设备。
2. 在 Mika 的 Settings › Model 添加模型供应商和 API key，或登录 ChatGPT、xAI/Grok、OpenRouter。主模型必须支持 tool calling；也可以选择 Ollama、LM Studio 或任意兼容 OpenAI、Anthropic、Gemini、OpenAI Responses 的 Custom endpoint。
3. 只在需要操作手机应用时进入 Settings › Phone control，按向导打开开发者选项、USB debugging、Wireless debugging，并完成一次配对。Android 12+ 通常无需电脑；没有 Wireless debugging 的厂商系统可用 USB/ADB 启动助手。只聊天、浏览器、文件和网页任务可以跳过这一步。
4. 先试一个低风险任务，例如“设置明天上午 9:40 的闹钟”。涉及下单、付款、登录验证码或重要发送时，Mika 会停下来请求用户确认。

官方[设置向导](https://github.com/wangzan101/Mika/blob/main/docs/setup-guide.en.md)提醒：配对窗口关闭后六位配对码会失效；无线调试在换 Wi-Fi 或重启后可能被 Android 关闭，重新授权后 Mika 会尝试恢复连接。

## 使用方式

### 手机应用与网页

在任意应用打开浮动 capsule，选择 Ask about this screen，再说“把屏幕上的前三家咖啡店保存到大众点评”。也可以把 Mika 设为默认数字助理，长按电源键带着当前屏幕调用。后台浏览器可以保持登录、下载和上传文件；例如“比较两部手机并整理成表格”。内置知识文件覆盖常见应用和网站，但未列出的应用仍通过屏幕理解工作。

### 文件、代码与生成

每个会话可以使用手机上的 Linux 沙箱运行 Python、Node 和 shell：可从收据照片生成 PDF、把账单画成支出图、把录音转成会议纪要，或合并截图表格。图片和视频生成使用用户自己的 OpenAI、Gemini、火山方舟等模型 key。模型提供商和费用由用户控制。

### 电话、自动化与小应用

Mika 支持语音通话的自动接听、外呼和通话摘要，也支持定时任务、提醒、可复用模板、手机数据查询、MCP 服务器和插件。用户可以说“每天 8 点检查仓库的新 issue 并按严重度排序”，或在聊天中创建一个饮水记录小应用。任务运行时可以追加指令、暂停、继续或接管。

### 远程调用

微信、飞书等渠道可以把一句话发给手机；电脑上的 Claude Code、Codex 或其他 AI 产品也能通过 Mika 的 MCP/电脑接口交任务。远程渠道默认只接受绑定用户的私聊，凭据加密保存在手机上。

## 架构与数据边界

代理循环连接四类执行面：Android 无障碍/UI 结构和截图、内置桌面级浏览器、手机数据接口（短信、日历、联系人等）以及 arm64 Linux 沙箱。任务中心按会话排队，并允许不同对话并行；操作手机的任务受设备容量限制。模型负责规划下一步，Mika 在动作之间等待界面稳定并记录每一步，便于回放和审计。

API key 使用 Android Keystore 加密保存；记忆、对话、运行记录和 token 用量留在设备上。更新检查只访问 GitHub 和 About 中配置的下载镜像，用户可以关闭镜像。浏览器沙箱默认联网，但可以在设置中关闭；自定义本地模型可填局域网地址。

## 适用场景

- 需要跨多个没有 API 的手机应用完成查找、录入、比价、整理和提醒。
- 希望把手机当作电脑代理的执行端，让桌面 AI 交给它处理电话、短信、相册或移动端应用。
- 个人自动化、无障碍辅助、移动端研究和可复用的操作技能学习。

## 限制与风险

- 这是早期公开 beta，主要在一台 Android 14 手机上测试；不同厂商 ROM、Android 版本和后台限制可能影响配对、截图或无障碍服务。
- 支持模型、网络和手机性能决定任务成本与稳定性；手机应用改版后，屏幕代理可能需要重新尝试或补充知识。
- 支付、登录验证码、密码和受限截图会交回用户处理。自动操作第三方应用可能违反服务条款，触发风控、限制或封号；重要结果必须人工核对。
- “本地优先”不等于模型推理完全离线：屏幕和对话会发送到用户选择的模型提供商。启用云模型、远程渠道或联网沙箱前，应检查供应商数据策略。

## 趋势判断

Mika 代表移动代理从“聊天回答”转向“跨应用执行”。Android 无线调试、后台虚拟屏幕、统一屏幕理解和本地记忆把应用生态变成通用工具面；MCP 和远程渠道又把手机接入桌面代理编排。它的热度应结合版本稳定性、兼容设备数量和真实任务成功率判断，Stars 与演示数量不能替代这些指标。

## 官方来源

- [GitHub 仓库与 README](https://github.com/wangzan101/Mika)
- [安装与手机控制设置](https://github.com/wangzan101/Mika/blob/main/docs/setup-guide.en.md)
- [模型与登录](https://github.com/wangzan101/Mika/blob/main/docs/models.en.md)
- [功能详解](https://github.com/wangzan101/Mika/blob/main/docs/features.en.md)
- [架构说明](https://github.com/wangzan101/Mika/blob/main/docs/dev/architecture.md)
- [隐私与免责声明](https://github.com/wangzan101/Mika/blob/main/docs/disclaimer.en.md)
- [版本发布](https://github.com/wangzan101/Mika/releases)

