---
repo: HKUDS/Game-Anything
name: Game-Anything
category: games
source_url: https://github.com/HKUDS/Game-Anything
docs_url: https://github.com/HKUDS/Game-Anything#readme
language: JavaScript
stars: 8135
forks: 779
license: MIT
last_pushed: 2026-12-17T09:56:27Z
quick_summary: An agent-assisted game-making harness and community hub for turning learning goals into playable browser games, with an optional API for training agents on declared game rules.
---

# Game-Anything：把学习目标做成可玩的游戏

![Game-Anything 的游戏制作工作流](assets/article-images/game-anything.webp)

*图片：Game-Anything 官方仓库工作流图（[查看原图](https://github.com/HKUDS/Game-Anything/blob/main/assets/readme/workflow.webp)）。*

## 项目定位

Game-Anything 是一套围绕 AI 编程助手构建浏览器游戏的工具链，并提供 GameHub 社区目录。它把“学一个概念”变成可以反复做决策、观察结果、复盘和修改的游戏。仓库还包含面向 AI 玩家使用的游戏环境接口；这是可选的训练和评估路径，不是普通浏览器玩家必须配置的部分。

它更接近“游戏制作流程、项目脚手架、命令行检查工具和示例游戏”的组合，而不是一个独立的大型通用游戏引擎。上游 README 将流程概括为 Learn → Build → Play → Reflect → Improve：把领域规则写进胜负条件与反馈，再通过试玩修订规则和呈现。仓库提供 2D、3D 和已验证引擎模板；需要导出到浏览器的 Godot、Unity 项目，或不依赖引擎编辑器的 Three.js 3D 项目，可以从不同的制作入口开始。

## 快速开始

快速路径需要 Node.js 20.10 或更高版本，以及 npm。新建一个工作目录后运行：

    npx --yes game-anything@latest init

再用 Codex、Claude Code、Gemini CLI 等支持的编程助手打开这个目录，按提示描述想教的内容和游戏目标。安装完成后，可先检查环境：

    npx --no-install ga doctor --require-browser

首次安装会获取 CLI 依赖、Chromium、必要时的 Python 3.12、音频工具、Gymnasium 和 FFmpeg。安装脚本会尽量复用现有 uv，并在支持的平台校验下载的 uv；下载中断时可以重新运行安装命令。若只想试一个已有模板，可以这样建立并打开示例：

    npx --no-install ga init first-game \
      --id first-game --title "First Game" \
      --template room-management
    npx --no-install ga serve first-game

命令会打印本地预览地址。先完成一局，再根据反馈修改；要检查游戏能否启动、输入与重玩流程是否正常，可运行：

    npx --no-install ga verify first-game

如需从源码开发，使用 Node.js 20.10+：

    git clone https://github.com/HKUDS/Game-Anything.git game-anything
    cd game-anything
    npm install
    node harness/cli/ga.mjs --help

从源码运行时，用 node harness/cli/ga.mjs 代替已安装工作区里的 ga 命令。Windows 用户应通过 Git Bash 或 WSL 运行安装脚本。

## 使用方式

### 两种制作模式与日常工作流

- Native：提供学习目标和一句话创意，助手从空项目决定玩法规则、游戏引擎、控制方式、美术和声音。适合探索方案、快速形成原型。开始后可用 start 记录简报，再用 next 继续交给助手实现；mode 参数可以明确指定 Native。
- Guided：先审阅玩法设计、风格和首个可玩场景，之后再让助手制作；可以选现有模板与风格包。适合教育目标或交互流程已经明确、希望在实现前把关的人。
- ga init：从模板创建目录，指定游戏 ID、标题、模板和外观；可保留模板的控制、重开和基本结构，再替换知识规则与叙事。ga styles --serve 可交互预览风格。
- ga serve、ga checkpoint、ga verify：启动本地预览；分别审阅风格稿或前两分钟试玩；检查启动、输入、重玩、新手理解、知识规则和可选环境接口。验证结果和证据保存在项目目录中。
- ga pack、ga publish：生成商店封面、可选玩法片段，并按发布要求登记已验证的游戏。公开目录的发布条件包含语言覆盖与验收证据；通过自动检查不等于完成教学效果评估。
- GameHub：浏览社区游戏、反复试玩、提交项目 PR；游戏被接收后可以加入目录。游戏 mod 是另一条路径，用于为已有游戏增加一条真实规则，部分下载在有人实玩前会明确标记为未经测试。

README 建议制作过程先澄清核心动作和学习规则，再审阅风格稿、试玩首个可玩切片、结合人类反馈修订，最后验证并发布。对严肃教学内容，尤其应由领域专家检查胜负规则是否准确，因为工具检查的是声明的设计与可复现性，不会替代专业的课程审查或真实学习效果研究。

## AI Agent 训练与评估

每个游戏是否能作为训练环境，取决于它有没有声明游戏环境契约。契约通常写在 ga.json 中，包含观察、动作、难度以及训练与留出测试任务的种子划分；同一套模拟逻辑用于浏览器游玩和无头训练。reset 开始一个带种子的任务，step 执行动作并返回观察、奖励与回合结束信息。为游戏设计并实现契约之后，使用 ga env 启动 JSON Lines 或本地 HTTP 接口，用 ga arena 对固定任务和留出任务运行策略，用 ga window 查看策略胜率约为 20%–80% 的难度范围。

Agent API 提供 JavaScript 和 Python 客户端，仓库还带有随机、贪心、Q-learning 和 PPO 基线。Python 路径要求 Python 3.10+；安装脚本会准备训练依赖。仓库示例报告了在未见任务上训练曲线优于随机策略，但这些结果属于特定示例、策略与训练预算，不能直接推成其它游戏、学习者或部署环境的表现保证。仅供人玩的游戏无需提供 Agent API；新增环境时应分别检查动作合法性、奖励定义、随机种子、终止条件和训练/留出拆分，避免策略只记住训练关卡。

## 架构和扩展点

仓库主要分为 harness、gamehub、games、integrations、eval 和 scripts。Harness 存放 CLI、制作手册、模板/风格包、运行时和 Agent API；GameHub 负责游戏目录与提交流程；games 收录示例；eval 放可复现实验。除了内置浏览器游戏流程，也能从可信的 Godot、Unity 模板构建浏览器版项目，或选择编辑器无关的 Three.js 3D 起点。集成支持把制作技能装入多种 coding-agent 工作区，但“能读取工作区技能”“能自动审核”“能作为模型主机”是不同支持级别，部署前应查看当前兼容表。

## 适用场景

- 教师、设计师或开发者想将一个有明确规则的概念转化成可试玩的浏览器小品，并通过真实试玩改进交互。
- 想用现成模板、风格包和生成式编码助手快速验证玩法，而不必先搭完整客户端、发布系统和关卡框架。
- 研究者希望让 AI 策略在和人类相同的规则下训练或比较，并为新游戏定义观察、合法动作、奖励和留出任务。
- 社区贡献者希望通过 PR 提交新游戏，使用统一的目录、检查证据与发布工作流维护共享作品集。

## 限制与风险

- 初次安装涉及 Chromium、Python、音频依赖与 FFmpeg，下载量和平台差异高于轻量 CLI；无图形或离线环境可能需要单独准备浏览器与媒体依赖。
- 安装命令使用 npm 的 latest 标签，适合快速试用；需要稳定复现时应固定 npm 版本或锁定源码提交，并保留依赖锁文件。
- Agent 对某个宿主的支持分为模型宿主、自动评审与工作区技能集成，表格中的能力并非每个助手都具备。视觉检查、游戏生成服务或外部模型可能另需相应供应商的配置和密钥。
- 生成结果仍需人工试玩。自动化检查可以覆盖启动、控制、可访问性和规则证据，但无法证明某种玩法适合所有学习者，也不能保证第三方模型生成的解释、素材或领域规则准确。
- 执行安装器、AI 编程助手、自动化浏览器或生成脚本时，应在可审查的工作目录中操作；第三方 API 凭据按供应商建议管理，不放进源码和游戏资源包。
- 公开发布有语言、游戏体验与验收证据要求，不能把本地成功构建等同于已被 GameHub 接收。

## 趋势判断

截至 2026-12-17，上游 README 将项目称为 Agent-native gaming and learning 平台，并展示了可直接游玩的社区游戏、面向编程助手的制作流程，以及可选的 Agent 训练环境。其值得观察的方向是把“生成一个游戏”扩展成从设计、试玩、验证到训练评估的完整回路：游戏不只作为内容载体，也可以是学习者和策略 Agent 共享的可交互任务。

这种定位带来产品边界上的取舍：用浏览器游戏和编码 Agent 降低创作门槛，同时依赖本机多语言工具链、模型服务和人工试玩来保证产物质量。后续观察可关注环境契约是否被更多游戏采用、留出任务上的基线与评估是否有可复现证据、以及新手试玩反馈是否持续进入修订。仓库近期发布和贡献活动说明工具链仍在快速演进；兼容性和命令应以当前 README、CLI 帮助和发行说明复核。

## 官方来源

- [项目仓库与 README](https://github.com/HKUDS/Game-Anything)
- [快速开始、创建模式与 CLI 参考](https://github.com/HKUDS/Game-Anything#quick-start)
- [Agent 训练与环境契约](https://github.com/HKUDS/Game-Anything#agent-training)
- [仓库 Harness 与 API 源码](https://github.com/HKUDS/Game-Anything/tree/main/harness)
- [游戏示例](https://github.com/HKUDS/Game-Anything/tree/main/games)
- [变更记录](https://github.com/HKUDS/Game-Anything/blob/main/CHANGELOG.md)
- [GameHub 与项目入口](https://agx.cool/)
