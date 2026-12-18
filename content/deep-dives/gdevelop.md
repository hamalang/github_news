---
repo: 4ian/GDevelop
name: GDevelop
category: games
source_url: https://github.com/4ian/GDevelop
docs_url: https://wiki.gdevelop.io/gdevelop5/start/
language: JavaScript
stars: 30158
forks: 1739
license: "MIT for Core, editor, engine and extensions; project name and logo are reserved"
last_pushed: 2026-12-17T09:18:25Z
quick_summary: "A no-code, open-source editor and engine for 2D, 3D and multiplayer games across web, desktop and mobile."
---

# GDevelop：用事件和行为制作跨平台游戏

![GDevelop 的游戏编辑器界面](assets/article-images/gdevelop.png)

*图片：GDevelop 官方仓库编辑器截图（[查看原图](https://github.com/4ian/GDevelop/blob/master/newIDE/GDevelop%20screenshot.png)）。*

## 项目定位

GDevelop 是面向新手和专业开发者的开源游戏制作工具。它把场景、对象、行为和事件放在可视化编辑器里，让创作者用条件和动作描述游戏逻辑；也支持扩展、脚本和源码开发。仓库将它定位为无需编写代码即可开始的 2D、3D 与多人游戏引擎，编辑器还提供 AI 辅助创作功能。

截至 **2026 年 12 月 17 日**，GitHub API 记录 30,158 Stars、1,739 Forks，主仓库最近一次推送记录为同日 09:18 UTC。它是成熟、持续维护的项目；在本次采集的 GitHub 本周 Trending 名单中没有出现，因此当前证据体现的是长期采用和维护活跃度，不能据此声称短期热度正在加速。

## 快速开始：制作一个游戏

一般玩家和创作者不需要从 Git 克隆源码。README 建议从 [GDevelop 官网](https://gdevelop.io/download)下载桌面应用；官方入门文档还列出 iOS、Android 应用和 [浏览器版编辑器](https://editor.gdevelop.io)。

1. 打开 GDevelop，选择一个模板并修改，或创建空白项目。模板适合快速熟悉编辑器；从零开始则可以按自己的游戏类型组织场景。
2. 在场景中创建对象、导入图片和声音，再为对象添加行为。常见规则可以使用预设行为，例如移动、碰撞或物理效果。
3. 打开事件编辑器，用“条件 → 动作”组合游戏逻辑，例如“玩家按下右键 → 创建子弹对象”。事件和行为让常见玩法不必从头写代码；需要更特别的逻辑时，可编写扩展或使用代码功能。
4. 点击工具栏的 **Preview**，在独立预览窗口中试玩；修改后继续预览迭代。
5. 通过 **Share** 选择发布方式：
   - **gd.games**：登录 GDevelop 后选择 gd.games 并点击发布，平台会托管游戏并给出分享链接。可用单独版本链接让测试者试玩，而不覆盖当前公开版本。
   - **Web 文件夹**：导出 HTML5 游戏文件，再手动上传到网站或 itch.io、Newgrounds 等网页游戏平台。
   - **移动端和桌面端**：可使用云端打包生成 Android、iOS 或桌面构建；官方文档说明云打包属于 GDevelop 会员服务。高级用户也可导出 Cordova 项目（移动端）或 Electron 项目（桌面端），自行构建和发布。
   - **商店发布**：Android 导出可选择用于设备安装测试的 APK，或提交 Google Play 的 AAB。上架仍需遵守目标商店的账号、签名和内容要求。

官方流程和各导出方式见 [Getting started](https://wiki.gdevelop.io/gdevelop5/getting_started/)、[Publishing games](https://wiki.gdevelop.io/gdevelop5/publishing/)、[gd.games 发布说明](https://wiki.gdevelop.io/gdevelop5/publishing/web/)、[Android 发布说明](https://wiki.gdevelop.io/gdevelop5/publishing/android/)、[HTML5 手动导出说明](https://wiki.gdevelop.io/gdevelop5/publishing/html5_game_in_a_local_folder/)、[Cordova 手动导出](https://wiki.gdevelop.io/gdevelop5/publishing/android_and_ios_with_cordova/) 和 [Electron 手动导出](https://wiki.gdevelop.io/gdevelop5/publishing/windows-macos-linux-with-electron/)。

## 其他使用方式

- **AI 辅助创作**：仓库介绍支持 AI 协助创作或并肩构建游戏。普通场景、事件和行为仍可独立使用；使用 AI 前，应在应用内核对当期可用功能、服务条件和额度。
- **扩展作者**：可以按官方 [扩展教程](https://wiki.gdevelop.io/gdevelop5/extensions/create/)制作或改进扩展，既可通过无代码工具配置，也可编写代码。扩展能添加对象、行为或新功能。
- **模板和素材作者**：README 指向 Asset Store 的示例/模板提交和素材包上架流程，适合把通用关卡、玩法或美术资源分享给其他创作者。
- **编辑器、引擎或扩展贡献者**：先看仓库中的 [newIDE 开发说明](https://github.com/4ian/GDevelop/blob/master/newIDE/README.md)。安装 Git、Node.js 后，可在 newIDE/app 安装依赖并运行 npm start；单独桌面壳还需在 newIDE/electron-app 运行 npm start。常用维护命令包括 npm run test、npm run flow、npm run format 和 npm run storybook。此路线针对编辑器维护者，而非普通游戏制作用户。
- **自动化与 AI Agent 集成**：已安装的 GDevelop 桌面应用提供 CLI。可将函数调用通过 MCP stdio 交给 Agent，例如 Claude Code 命令 claude mcp add gdevelop -- gdevelop --mcp /path/to/game.json。使用 --read-only 限制为只读函数，或加 --show 在编辑器中观察工作过程。CLI 还支持 LIST_EDITOR_FUNCTIONS、RUN_EDITOR_FUNCTIONS 和 RUN_EDITOR_SCRIPT，可列出或调用编辑器函数、导出 HTML5、导入扩展及脚本化操作。使用前应确认所装 CLI 版本支持对应命令。

  示例命令：

      gdevelop --run-command LIST_EDITOR_FUNCTIONS --json /path/to/game.json
      gdevelop --run-command RUN_EDITOR_FUNCTIONS /path/to/game.json --json --cmd-args '[{"name":"create_scene","arguments":{"scene_name":"GameOver"}}]'
      gdevelop --mcp /path/to/game.json --read-only

  RUN_EDITOR_FUNCTIONS 按顺序执行并在首个失败处停止；默认会保存项目，添加 --dry-run 可不保存。MCP 的 --read-only 模式限制为只读函数。CLI 对 MCP 和编辑器函数的调用面应按代理权限审查。
- **自动化生成游戏**：RUN_AI_REQUEST 可将请求提交给 GDevelop AI 并等待生成结果，例如 gdevelop --run-command RUN_AI_REQUEST --json --cmd-args request.json。此能力要求 GDevelop 账号登录并消耗账号 AI credits；账号可使用 GDEVELOP_CLI_EMAIL 和 GDEVELOP_CLI_PASSWORD 环境变量在 CI 登录。不要将账户密码或其他凭据写入脚本仓库、命令历史或公开日志。若同一项目已经在运行中的编辑器打开，CLI 对其命令可能以 fire-and-forget 方式返回，无法据此确认任务真实结果。
- **翻译与社区**：可通过 Crowdin 协助翻译，也可使用官方论坛、Discord、教程和示例仓库学习或交流。

## 技术架构

仓库由编辑器、运行时、扩展和配套服务组成。Core 目录提供游戏结构和编辑器基础类；GDJS 是以 TypeScript 编写的游戏运行时，使用 PixiJS 与 Three.js 负责 2D、3D 渲染；GDevelop.js 使用 WebAssembly 将 Core、GDJS 和扩展绑定到 JavaScript；newIDE 编辑器基于 JavaScript、React、Electron、PixiJS 和 Three.js。Extensions 则提供对象、行为和功能扩展，包含 Box2D、Jolt Physics 等 WebAssembly 物理引擎。

## 优势与适用场景

- **快速从想法做到可玩原型**：场景编辑、预设行为和事件系统减少样板代码，适合教育、游戏 Jam、独立游戏和交互式原型。
- **发布路线较多**：同一项目可面向浏览器、桌面和移动设备；既能一键托管到 gd.games，也能手动导出文件或接入 Cordova、Electron 工作流。
- **不止是封闭编辑器**：代码扩展和开放仓库为高级需求提供了深化路径，开发者也可以检查或修改编辑器、运行时和扩展。
- **生态有学习与复用入口**：官方/社区扩展、示例、模板、教程、论坛和资源商店可帮助新用户学习并复用内容。

## 限制与注意事项

- **可视化逻辑有边界**：大型项目或复杂系统仍需良好的事件拆分和性能调试；超出内置能力时要编写扩展或代码。
- **云端能力有服务条件**：云打包、在线服务和 AI 辅助能力可能依赖账号、套餐或服务可用性；离线制作和导出途径需要按具体目标确认。
- **游戏导出不等于商店上架**：移动端签名、商店账号、审核素材和平台政策仍由发布者负责。Web 文件夹导出也需要自己选择托管平台。
- **许可需要分清代码与品牌**：仓库说明 Core、原生与 HTML5 引擎、IDE 和扩展适用 MIT 许可；GDevelop 名称与 Logo 属于保留的品牌资产。游戏发行时可按代码许可销售作品，但不得据此推断品牌标识也可自由使用。
- **未复现项目运行**：本分析基于仓库 README、官方 Wiki 与 GitHub 元数据整理，没有在本次任务中安装编辑器或验证打包产物。

## 趋势判断

GDevelop 的信号组合是高累计 Stars、稳定的跨平台游戏制作定位，以及 2026 年 12 月持续推送。它解决的是“让更多人能做出可发布游戏”的长期工具需求；当前观察到的证据支持其生态成熟、仍在维护，但本次未从 GitHub 本周 Trending 榜读到它的周新增 Stars，因此不把它描述为短期爆发项目。跟踪时应把总 Stars、小时差值、推送活动和周榜位置并列观察。

## 官方来源

- [GitHub 仓库与架构说明](https://github.com/4ian/GDevelop)
- [GDevelop 文档首页](https://wiki.gdevelop.io/gdevelop5/start/)
- [开始制作](https://wiki.gdevelop.io/gdevelop5/getting_started/)
- [事件与游戏基础概念](https://wiki.gdevelop.io/gdevelop5/tutorials/)
- [发布游戏](https://wiki.gdevelop.io/gdevelop5/publishing/)
- [扩展开发](https://wiki.gdevelop.io/gdevelop5/extensions/create/)
- [编辑器开发说明](https://github.com/4ian/GDevelop/blob/master/newIDE/README.md)
- [CLI、AI 请求与 MCP 使用说明](https://github.com/4ian/GDevelop/blob/master/newIDE/README.md#optional-building-a-portable-bundle-for-ci--headless-usage)
- [官方 AI Agent / MCP 接入文档](https://wiki.gdevelop.io/gdevelop5/interface/ai/mcp/)
