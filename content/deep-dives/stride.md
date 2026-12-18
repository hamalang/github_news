---
repo: stride3d/stride
name: Stride
category: games
source_url: https://github.com/stride3d/stride
website_url: https://www.stride3d.net/
docs_url: https://doc.stride3d.net/latest/en/manual/
language: C#
stars: 8005
forks: 1209
license: MIT
last_pushed: 2026-12-17T09:54:41Z
quick_summary: Open-source C# game engine with a visual editor, asset pipeline, and command-line project templates.
---

# Stride：面向 C# 的开源游戏引擎

![Stride 的 C# 脚本编辑器](assets/article-images/stride.png)

*图片：Stride 官方网站截图（[查看原图](https://stride3d.net/images/external/script-editor.png)）。*

## 项目定位

Stride（早期名称 Xenko）是一套使用 C# 与 .NET 的开源游戏引擎，包含 Game Studio 场景/资产编辑器、C# 项目、运行时和资源编译流程。它的特点是把场景编辑和 .NET 工程放在一起：设计师可以用编辑器组织实体与资源，程序员可以直接在 C# 项目中实现游戏逻辑。

这个仓库是引擎源码、测试、样例和模板的主仓库。普通游戏开发者通常不必先编译整个引擎；可以通过官方安装器或 Stride CLI 新建项目。仓库 README 明确建议游戏作者阅读用户手册，而源码构建说明面向引擎开发和贡献者。

截至这份观察记录，仓库约有 8,005 Stars、1,209 Forks，采用 MIT 许可证，主要语言为 C#。这些是 GitHub 仓库信号，不代表引擎性能、功能完整度或项目适配性。

## 安装与快速开始

在 Windows 上，官方最直接的桌面编辑器路径是从 Stride 官网下载安装器，安装 Stride Launcher，再从 Launcher 安装当前引擎版本。可以选择安装 Visual Studio 集成，但不是必须项。详见[官方安装说明](https://doc.stride3d.net/latest/en/manual/install-and-update/install-stride.html)。

如果已安装 .NET SDK，也可以通过 CLI 创建并运行样例，无需先打开编辑器：

~~~bash
dotnet tool install -g Stride.Cli
stride sdk install
stride new fps -n MyShooter
cd MyShooter
dotnet run --project MyShooter.Windows
~~~

fps 是 README 展示的项目模板。需要常规游戏模板时，可改用 .NET 模板：

~~~bash
dotnet new install Stride.Templates.Games
dotnet new stride-game -n MyGame
cd MyGame
dotnet run --project MyGame.Windows
~~~

创建项目和选择目标平台的其他参数见 [Stride CLI 手册](https://doc.stride3d.net/latest/en/manual/get-started/stride-cli.html)与[创建项目指南](https://doc.stride3d.net/latest/en/manual/get-started/create-a-project.html)。在 Windows 上用 Launcher 启动 Game Studio 后，也可通过可视化向导创建项目。初次使用建议从官方模板开始，先编译并运行空项目，再添加内容。

## 主要使用方式

**用 Game Studio 搭场景。** 新项目会提供初始场景。场景由实体组成；实体通过组件获得模型、灯光、相机、物理或脚本等功能。编辑器的 Scene Editor 用来管理实体层级和位置，Property Grid 用来编辑组件属性，Solution Explorer 管理对应的 C# 工程。创建场景、添加实体和设置游戏默认场景可参照[场景指南](https://doc.stride3d.net/latest/en/manual/game-studio/scenes.html)、[实体指南](https://doc.stride3d.net/latest/en/manual/game-studio/add-entities.html)和[Game Studio 入门](https://doc.stride3d.net/latest/en/manual/get-started/game-studio.html)。

**用 C# 编写交互逻辑。** 游戏代码位于模板的代码项目中，可以在 C# 中编写行为，再将相应脚本/组件关联到实体。项目也可直接使用 .NET 工具链构建、运行和调试。使用 CLI 的团队可以把项目生成、构建与测试纳入命令行和 CI 流程。

**导入并管理游戏资源。** Game Studio 的资产视图支持创建资产、导入模型/纹理等外部文件、查看预览及修改属性。资产会经过 Stride 的编译和优化流程，打包为运行时资源。构建时默认只纳入被根资产标记或被其他已纳入资产引用的内容；若代码在运行时按 URL 加载一个未被引用的资产，需要把它设置为 root asset，否则可能不会进入构建产物。详见[资产指南](https://doc.stride3d.net/latest/en/manual/game-studio/assets.html)和[资产构建说明](https://doc.stride3d.net/latest/en/manual/game-studio/manage-assets.html)。

**复用预制体和拆分场景。** Prefab 可作为一组实体在场景中重复实例化，适合玩家、敌人、道具等组合对象；较大的游戏可拆分多个场景并按需加载。详情见[Prefab 使用说明](https://doc.stride3d.net/latest/en/manual/game-studio/prefabs/use-prefabs.html)和[运行时加载场景](https://doc.stride3d.net/latest/en/manual/game-studio/load-scenes.html)。

## 技术路线与平台

Stride 的编辑器资产是项目中的设计时描述，构建时由资产编译器处理，生成游戏运行时使用的资源包。项目代码仍然是标准 C#/.NET 工程，并按平台将入口或特定代码放在对应平台项目中。这种组织方式能让资源工作流与 IDE、版本控制和自动化构建相结合。

官方平台说明将 Windows 10/11 列为完整支持的开发平台，包含 Game Studio。Linux、macOS 的代码构建支持有限或部分可用；目标平台列表还包括 Linux、macOS、Android 与 iOS，但各目标有独立限制，需按平台指南检查 SDK 与打包条件。当前手册指出 Game Studio 仍以 Windows 为主要支持环境；Linux 可用 Wine/Proton 等兼容层尝试运行编辑器，但官方标注该方式不受支持，可能出现图形问题或更新后失效。跨平台开发前应先在计划使用的宿主机和目标设备上验证。参考[官方平台矩阵](https://doc.stride3d.net/latest/en/manual/platforms/index.html)和[Linux 编辑器兼容说明](https://doc.stride3d.net/latest/en/manual/platforms/linux/install-the-editor-using-wine.html)。

## 适用场景

Stride 适合愿意以 C#/.NET 为主、希望将可视化场景和资源编辑与代码工程结合的个人开发者或小团队。它也适合需要自定义引擎代码、希望研究渲染/资产管线，或想将项目构建流程接入现有 .NET 工具链的团队。MIT 许可证便于检查和修改代码，但第三方组件和资源仍需各自审核许可。

如果团队强依赖成熟的非 Windows 编辑器体验、需要大型商业引擎的现成生态与插件市场、或需要对目标设备有广泛且稳定的发行保障，应先做小型垂直切片，验证编辑器、导入管线、构建与目标平台发布，再决定是否投入完整项目。

## 限制与风险

- Game Studio 的官方完整开发支持目前集中在 Windows。Linux/macOS 的运行时或命令行构建能力，不等于编辑器功能在这些系统上同等成熟。
- Android、iOS、macOS 等目标平台存在额外工具链、签名或平台特定要求，不能仅凭通用模板认定可直接发布。
- 资源构建只包含被引用或标记纳入的资产；动态加载的内容需要显式确认打包设置，避免运行时找不到资源。
- 运行引擎源码构建需要 Git LFS、.NET 工具链和 C++ 相关依赖；引擎贡献者应以仓库当前的 docs/build/README.md 为准，避免把引擎构建要求和普通游戏项目要求混为一谈。
- 本报告依据公开的官方文档与仓库说明整理，没有在本环境安装编辑器、构建示例或验证目标设备发布。

## 趋势判断

Stride 的持续维护、公开 CI 和明确的 CLI/模板入口，说明它不只是一个存档源码项目；C#/.NET 集成和自有资产编辑流程是其主要差异点。Stars 规模远小于主流大型商业引擎生态，且编辑器平台限制会影响团队采用成本。评估趋势时应同时观察版本发布、平台覆盖和社区维护，而不要只看累计 Stars。对想试用的开发者，先用模板完成一条“新建项目—导入资产—运行—发布目标平台”的最小流程，是成本最低的判断方式。

## 官方来源

- [GitHub 仓库与当前 CLI 示例](https://github.com/stride3d/stride)
- [Stride 官方文档](https://doc.stride3d.net/latest/en/manual/)
- [安装 Stride](https://doc.stride3d.net/latest/en/manual/install-and-update/install-stride.html)
- [Stride CLI](https://doc.stride3d.net/latest/en/manual/get-started/stride-cli.html)
- [创建项目](https://doc.stride3d.net/latest/en/manual/get-started/create-a-project.html)
- [Game Studio 与平台支持](https://doc.stride3d.net/latest/en/manual/platforms/index.html)
- [许可证](https://github.com/stride3d/stride/blob/master/LICENSE.md)
