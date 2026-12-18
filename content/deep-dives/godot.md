---
repo: godotengine/godot
name: Godot Engine
category: games
source_url: https://github.com/godotengine/godot
docs_url: https://docs.godotengine.org/en/4.8/
language: C++
stars: 122314
forks: 27997
license: MIT
last_pushed: 2026-12-17T10:22:19Z
quick_summary: "开源的跨平台 2D 与 3D 游戏引擎，提供完整编辑器、场景系统、脚本和多平台导出流程。"
---

# Godot Engine：开源的 2D 与 3D 游戏制作引擎

![Godot Engine 的 3D 编辑器场景](assets/article-images/godot.jpg)

*图片：Godot 官方设计仓库截图（[查看原图](https://github.com/godotengine/godot-design/blob/master/screenshots/editor_tps_demo_1920x1080.jpg)）。*

## 一句话总结

Godot 是一款用 C++ 编写、以 MIT 许可证发布的跨平台游戏引擎。它把场景编辑、脚本、素材管理、运行调试和导出放在同一个编辑器里，面向独立开发者、小型团队、教学与原型制作。项目的游戏逻辑可以用 GDScript、C# 或 C/C++ 扩展编写；大部分初学者从 GDScript 开始最直接。

截至 **2026 年 12 月 17 日**，GitHub 仓库有 **122,314 Stars** 和 **27,997 Forks**，当天仍有推送。当前稳定版是 **Godot 4.8**，于 **2026 年 12 月 10 日**发布。这说明它既有长期社区规模，也在持续开发；Stars 和提交频率不能替代对具体平台、项目性能和插件兼容性的验证。

## 它解决什么问题

制作一款游戏需要的不只是渲染：还要管理场景、输入、动画、物理、音频、资源、调试和平台打包。Godot 在一个项目和编辑器中提供这些基础能力。创作者可以从已有节点组合游戏对象，而无需先从零搭起引擎基础设施。

项目以 MIT 许可证开源，Godot 官方说明游戏作者拥有自己的游戏，不向引擎支付抽成。引擎本身与游戏项目分开：多数团队下载官方编辑器和导出模板即可开始制作；只有需要修改引擎或参与其开发时，才需要从源码编译。

## 核心概念与工作方式

Godot 的项目由可以组合和复用的场景构成。场景是节点树：节点负责具体工作，例如角色移动、摄像机、精灵、碰撞区域或界面控件。一个角色场景可以嵌入关卡场景，关卡再作为游戏主场景运行。

节点通过信号发送事件，例如按钮按下、物体进入区域或角色受到伤害。其他节点可以连接这些信号并响应事件，因此不同部件不用互相写死引用。项目资产和设置放在项目目录中，主配置文件为 project.godot；场景、脚本、资源和项目设置都能由编辑器管理。

引擎源码的大致分层如下：

- **Scene 层**：节点、场景与 SceneTree，构成游戏和应用的主要结构。
- **Server 层**：渲染、物理、音频等子系统，以服务器对象提供引擎能力。
- **Driver / Platform 层**：对接图形、音频、窗口系统及各操作系统平台。
- **Core 和 Main**：核心数据结构、内存管理、文件读写、启动和主循环。

这套结构让常见游戏逻辑留在较高层，同时让项目可以使用低层引擎接口或扩展来处理专门需求。

## 安装和开始使用

### 推荐路径：下载编辑器

1. 从 [Godot 4.8 官方下载页](https://godotengine.org/download/archive/4.8-stable/)选择与操作系统和 CPU 架构对应的编辑器。Windows 和 Linux 的标准版解压后即可运行；通常不需要安装器。
2. 如果项目需要 C#，下载名称带 **.NET** 的编辑器版本，并安装与 Godot 4.8 相符的 **.NET 10 SDK**。标准编辑器不包含 C# 支持。
3. 启动后在 Project Manager 点击 **Create**，选择项目名、空项目目录和渲染器，再创建项目。若打开已有项目，用 **Import** 选择目录或 project.godot 文件。
4. 新建主场景，从节点面板添加节点并保存为场景。把角色、敌人、界面和关卡拆成可复用场景，再通过实例化和信号连接起来。
5. 在脚本编辑器中将脚本附加到节点，设置输入映射、运行当前场景或整个项目，边运行边调试。

初学者可以跟随官方 [Step by step 教程](https://docs.godotengine.org/en/4.8/getting_started/step_by_step/index.html)，再完成 [第一个 2D 游戏](https://docs.godotengine.org/en/4.8/getting_started/first_2d_game/index.html)。官方 Project Manager 默认不联网；首次需要 Asset Library 时，要在设置中显式切到 online 模式。

### 从源码构建引擎

从源码构建适用于引擎开发、定制模块或编译自己的编辑器。普通游戏制作无需此步骤。官方引擎使用 SCons，构建前需要安装 C++ 编译器、Python、SCons 及目标平台所需工具链。下面以 Linux / BSD 主机上的编辑器为例，先固定到 4.8 稳定标签，再按照官方平台指南检查依赖：

    git clone --branch 4.8-stable https://github.com/godotengine/godot.git
    cd godot
    scons platform=linuxbsd target=editor

首次构建会花费较长时间，之后可复用构建结果。Windows、macOS、Android、iOS、Web 等目标平台需要各自的 SDK 和编译参数；需 C# / .NET 的源码构建还需额外开启 .NET 构建支持。开始编译前应阅读 [4.8 编译文档](https://docs.godotengine.org/en/4.8/engine_details/development/compiling/index.html)和对应平台页，不要把这个源码流程当成普通的编辑器安装流程。

## 脚本与扩展选择

Godot 支持多种游戏脚本方式，且一个项目可以混用语言：

- **GDScript**：Godot 专用、逐步类型化、缩进式语言，和节点、信号、编辑器补全集成紧密。官方建议初学者从它开始。常用于玩法、UI、关卡逻辑和工具脚本。
- **C# / .NET**：适合已有 C# 经验、依赖 .NET 生态或想使用强类型语言的团队。必须使用 .NET 编辑器版和 .NET SDK；4.8 要求 .NET 10。桌面目标可用，Android/iOS 支持仍有实验性限制，**Godot 4 的 C# 项目目前不能导出到 Web**。
- **C/C++ 与 GDExtension**：需要更高性能或接入原生库时，可以将 C/C++ 编译为扩展库，无需重编整个 Godot 引擎。引擎模块则属于更深的自定义，通常需要从源码构建自己的引擎。

脚本挂在节点上扩展节点行为。GDScript 和 C# 是主要的上层玩法语言；昂贵算法可以局部放到原生扩展中，避免全项目转向更复杂的语言。引擎的大多数渲染、物理等性能敏感工作本就在 C++ 实现，因此单纯因为担心速度，不必先把所有游戏逻辑改写成 C++。

## 从原型到发布

编辑器内可创建导出预设，选目标平台、架构和资源过滤方式。导出时还需安装与编辑器版本一致的 **export templates**；Android、iOS 等目标通常还要求平台 SDK。Godot 会在缺少模板或依赖时提示需要补齐的设置。

- **Export Project**：按所选预设生成可运行的游戏构建。
- **Export All**：为已配置且有输出路径的所有预设生成构建。
- **Export PCK/ZIP**：只打包项目资源，不包含引擎可执行文件；常用于补丁、DLC 或自定义加载流程。
- **Dedicated server**：可通过专用导出模式去除视觉资源，构建服务端游戏实例。

Godot 支持 Windows、macOS、Linux、Android、iOS 和 Web 等目标。主机平台需查看官方主机页面及对应的授权开发者、SDK 或移植伙伴要求，不能把常规桌面导出直接理解为可公开向所有主机发布。

CI 构建可使用命令行导出。先在项目中创建导出预设，并安装匹配模板，再按预设名称执行：

    godot --path /path/to/project --export-release "Windows Desktop" game.exe

发布凭据和加密密钥保存在 .godot/export_credentials.cfg 等机密配置中，不应提交到公开仓库；普通导出预设保存在 export_presets.cfg，可以纳入版本控制。多人协作可把项目文件交给 Git，采用小步提交并在合并后重新打开项目检查资源导入状态。

## 适用场景

- **2D 独立游戏**：Godot 的 2D 节点、动画、物理、TileMap 和 UI 工具适合快速搭原型并扩展为完整游戏。
- **中小型 3D 游戏**：可在同一编辑器中构建场景、材质、灯光和脚本，适合团队希望控制引擎成本、能接受自行评估图形与插件能力的项目。
- **教学和游戏原型**：项目可由少量场景和脚本组成，易于展示节点树、事件信号和玩法逻辑。
- **定制运行时或工具**：MIT 源码、GDExtension、引擎模块和无界面运行模式可用于自定义功能、命令行构建、专用服务器及自动化。

## 趋势与成熟度

Godot 是成熟的开源引擎而非刚出现的新项目。当前仓库记录 12 万级 Stars，2026 年 12 月 10 日发布 4.8 稳定版，且仓库在 12 月 17 日仍有更新。4.8 是受支持的稳定分支；这些数据表明项目仍在迭代，但不能单凭热度判断某个渲染器、插件或目标平台已适合发布。

对项目选型，建议做一个和最终目标一致的垂直切片：测试核心渲染路径、输入、目标设备性能、资源打包、控制器、存档和目标商店要求。插件、C# 目标平台、主机发布流程需要按具体游戏和团队能力分别核验。

## 限制与注意点

- 不同导出目标依赖各自的模板和平台工具链；跨平台项目需要逐个平台验证构建、图形和输入行为。
- Godot 4 的 C# 项目不能导出 Web。如果浏览器发行是硬性要求，优先使用 GDScript 或调整引擎/语言方案。
- Android 和 iOS 的 C# 支持是实验性的；iOS 导出需要 macOS。应先验证目标设备和发行链路。
- 自带编辑器和开源源码提供灵活性，也意味着团队需要管理引擎版本、插件兼容和自定义构建，不能依靠一次升级保证所有项目无改动运行。
- 主机发行还受到平台厂商 SDK、保密要求和认证流程约束，需单独申请与规划。

## 评估结论

如果你想要许可宽松、可查看源码、覆盖 2D 和 3D，并把主要精力放在玩法开发上，Godot 值得优先做原型验证。新手从官方编辑器、GDScript 和 2D 教程开始；已有 C# 团队应先确认 .NET 10 和目标平台限制；需原生能力时，再考虑 GDExtension 或构建引擎模块。选择前用实际目标平台跑一条从编辑到发布的完整流程，比对 Stars 更能证明它是否适合具体项目。

## 官方来源

- [Godot Engine GitHub 仓库](https://github.com/godotengine/godot)
- [Godot 4.8 stable 下载与导出模板](https://godotengine.org/download/archive/4.8-stable/)
- [Godot 4.8 发布说明](https://godotengine.org/releases/4.8/)
- [Godot 4.8 关键概念：节点、场景、SceneTree、信号](https://docs.godotengine.org/en/4.8/getting_started/introduction/key_concepts_overview.html)
- [Godot 4.8 Project Manager](https://docs.godotengine.org/en/4.8/tutorials/editor/project_manager.html)
- [Godot 4.8 脚本语言对比](https://docs.godotengine.org/en/4.8/getting_started/step_by_step/scripting_languages.html)
- [Godot 4.8 引擎架构](https://docs.godotengine.org/en/4.8/engine_details/architecture/godot_architecture_diagram.html)
- [Godot 4.8 从源码编译](https://docs.godotengine.org/en/4.8/engine_details/development/compiling/index.html)
- [Godot 4.8 导出项目](https://docs.godotengine.org/en/4.8/tutorials/export/exporting_projects.html)
- [Godot 4.8 发布策略](https://docs.godotengine.org/en/4.8/about/release_policy.html)
- [MIT 许可证](https://github.com/godotengine/godot/blob/4.8-stable/LICENSE.txt)
