---
repo: mattpocock/skills
name: skills
category: tools
source_url: https://github.com/mattpocock/skills
docs_url: https://skills.sh/mattpocock/skills
language: Shell
stars: 350176
forks: 29698
license: MIT
last_pushed: 2026-12-17T10:25:10Z
quick_summary: 面向编码代理的可组合工程实践 Skills，覆盖需求澄清、测试驱动开发、调试、架构、实现和代码审查。
---

# Matt Pocock 的 Skills：把工程方法写成可复用的代理工作流

![Matt Pocock Skills 的工程工作流图](assets/article-images/skills.png)

*图片：Skills 官方仓库 README 配图（[查看原图](https://github.com/mattpocock/skills)）。*

## 项目定位

mattpocock/skills 是 Matt Pocock 日常使用的一组 coding-agent Skills。它不是模型，也不是托管代码的服务，而是一批放在仓库中的 Markdown 指令文件：每个 Skill 描述一个工程流程、检查清单或决策方法，代理在任务合适时读取并执行。项目强调“小、可改、可组合”，希望把需求对齐、反馈循环和代码审查重新放回代理开发的日常流程。

仓库按 Engineering、Productivity、Misc 和进行中的实验内容组织。Engineering 包含 grill-with-docs、tdd、diagnosing-bugs、code-review、implement、implement-spec、to-spec、to-tickets、triage、setup-matt-pocock-skills 等；Productivity 包含 grill-me、handoff、teach、writing-for-agents 等。它们可以配合任何模型工作，效果取决于宿主是否支持 Skills、项目文档是否准确，以及人是否审阅代理产生的代码和决策。

## 快速开始

### 1. 选择一个宿主安装

官方 README 建议每个代理宿主只选择一种安装方式，避免同一套 Skill 被复制两次。

Claude Code：

    claude plugin install mattpocock-skills@claude-plugins-official

Claude 插件默认自动更新。Codex：

    codex plugin marketplace add mattpocock/skills
    codex plugin add mattpocock-skills@mattpocock

Codex 会在启动时更新。GitHub Copilot CLI：

    copilot plugin marketplace add mattpocock/skills
    copilot plugin install mattpocock-skills@mattpocock

Copilot 可以在 ~/.copilot/settings.json 中登记自动更新的 marketplace：

    {
      "extraKnownMarketplaces": {
        "mattpocock": {
          "source": { "source": "github", "repo": "mattpocock/skills" },
          "autoUpdate": true
        }
      }
    }

在 VS Code 中运行 Chat: Install Plugin From Source，输入 https://github.com/mattpocock/skills；README 说明 VS Code 会每天更新。

其它宿主可以通过 skills.sh 的通用安装器选择目标代理：

    npx skills@latest add mattpocock/skills -a <agent>

agent 可以是 cursor、opencode、devin、windsurf、amp、pi 等；省略 -a 时由安装器列出选项。Gemini CLI 可以按目录手动安装：

    gemini skills install https://github.com/mattpocock/skills.git --path skills/engineering
    gemini skills install https://github.com/mattpocock/skills.git --path skills/productivity

### 2. 为每个仓库做一次配置

安装后，在目标仓库中运行：

    /setup-matt-pocock-skills

这个 Skill 会检查远程仓库、AGENTS.md 或 CLAUDE.md、领域文档、ADR 和本地 issue 约定，然后询问 issue tracker、triage 标签和领域文档位置。它会生成 docs/agents/issue-tracker.md、docs/agents/domain.md；如果安装了 triage，还会生成 docs/agents/triage-labels.md，并在已有的 AGENTS.md 或 CLAUDE.md 中添加 Agent skills 说明。它是一次性的仓库配置步骤，不是每次任务都要重复运行的命令。

如果使用 GitHub tracker，配置会记录通过 gh 访问 Issues 的方式；如果使用本地 Markdown，则把工作项放在 .scratch/<feature>/。该步骤会询问项目事实和偏好，因此不要把它当成无提示的初始化脚本运行。

### 3. 更新和固定版本

插件宿主按照各自规则自动更新；通用安装器可运行：

    npx skills@latest update

若仓库需要可复现的 Skills，可固定安装器版本并指定完整 commit SHA：

    npx skills@1.10.1 add https://github.com/mattpocock/skills/tree/<full-sha>/skills/engineering/domain-modeling --copy

skills-lock.json 会记录来源 commit。团队可以把它纳入代码审查，避免上游更新后悄悄改变工作流程。要获得新增 Skill，再运行 add；要修改本地副本，skills.sh 的设计就是让项目内文件可编辑。

## 使用方式

### 1. 需求不清楚时先对齐语言

gril-me 用于一般需求澄清；grill-with-docs 面向工程任务，会在访谈中建立项目术语、GLOSSARY.md 和 ADR。它们属于 user-invoked Skills，只有用户明确输入命令才会启动。这样可以让代理先问清目标、边界和验收条件，再开始写代码。

ask-matt 可以作为入口路由，询问当前问题适合哪个 user-invoked Skill。新功能通常可以按以下顺序开始：

    /grill-with-docs
    /to-spec
    /to-tickets

确认目标和术语后，to-spec 把对话整理成规格，to-tickets 拆成带阻塞关系的 tracer-bullet tickets。Issue tracker 已配置时，规格和 tickets 可以写入 GitHub 或其他记录位置；否则先运行 setup Skill。

### 2. 从规格到反馈循环

implement 负责按规格或 tickets 推进实现，并在约定 seam 上驱动 tdd，最后用 code-review 收尾。implement-spec 适合整个 spec，可以把没有阻塞关系的 tickets 分配给并行实现代理。典型流程是：

    /grill-with-docs
    /to-spec
    /to-tickets
    /implement
    /code-review

tdd 强调 red-green-refactor，但把测试放在公开接口和事先同意的 seam 上，避免测试内部实现。它要求先写失败测试，再做通过测试所需的最小实现；重构放在 review 阶段。复杂故障可以使用 diagnosing-bugs，先复现和最小化问题，再提出假设、增加观测、修复并补回归测试。

### 3. 审查设计和交付质量

improve-codebase-architecture 会扫描代码库，产生包含架构改进候选项的 HTML 报告，再通过 grilling 选择方向。domain-modeling 会在开发过程中检查术语、边界和 ADR，使代码、测试和文档使用同一套领域语言。pr 提供面向审阅者的 PR 描述结构，包括问题、结果、验证证据和风险。

code-review 把审查分成 Standards 和 Spec 两条轴：一条检查仓库标准与常见设计气味，另一条核对原始规格是否完整实现。它要求先固定 review 起点、定位 spec 和标准来源，再分别运行两个审查代理，避免“代码看起来整洁”掩盖需求没有完成。

### 4. 组合和编写自己的 Skill

每个 Skill 通常是一个目录中的 SKILL.md，文件前面用 YAML frontmatter 声明 name 和 description，正文描述触发条件、步骤、边界和输出。disable-model-invocation: true 的 Skill 只能由用户显式调用，适合需要确认、发布或写入外部系统的流程；未设置这一项的 model-invoked Skill 可以由用户调用，也可以在任务匹配时由代理自动读取。

项目区分编排型与纪律型技能。grill-me、to-spec、implement 负责推动流程；tdd、codebase-design、domain-modeling 负责在实现时提供方法。一个 user-invoked Skill 可以调用 model-invoked Skill，但不应再调用另一个 user-invoked Skill，否则容易出现嵌套流程和重复询问。团队可以复制一个目录，改写 description、触发规则和本地约束，再通过真实任务验证它是否缩短了反馈回路。

## 架构与工程理念

仓库的核心抽象不是 API，而是可读的工作协议。Skill 文件由代理读取，项目文档则提供 issue tracker、领域词汇、ADR 和测试 seam。两者组合后，代理可以在不同模型和宿主间保持相似的工作顺序。Skills 不会替代 Git、测试框架、Issue tracker 或代码审查工具；它把这些工具的调用前提、决策点和检查标准写得更明确。

README 把常见失败归纳为四类：代理没有理解需求、代理表达过于冗长、代码没有可靠反馈、代理加速了架构腐化。对应的修复是先 grilling、建立共享词汇、使用 TDD 和诊断反馈循环，以及用 domain modeling、to-spec 和架构改进技能持续检查设计。这条路线把“更长的提示词”换成可检查的项目文件和小步骤工作流。

## 适用场景

- 需要让多个代理会话使用同一套需求澄清、术语和测试习惯的团队。
- 使用 Codex、Claude Code 或 Copilot 进行长期项目开发，希望把工程流程写成仓库内可审阅的文件。
- 新功能边界复杂，适合先 grilling、建 glossary/ADR、写 spec，再分解 tickets。
- 代理生成代码速度很快，但测试、调试和 review 反馈不足的项目。
- 想把个人工作方法提炼为可复制的 Skill，并按 commit 固定到不同仓库。

如果任务只是一次性修改一个简单文件，完整的 grilling、spec 和 tickets 链路可能增加成本；可以直接调用一个小的 model-invoked Skill，或只参考相应 SKILL.md。团队还要确认宿主确实支持插件和自动更新，不能假定所有兼容 Markdown 的代理都会解释相同 frontmatter。

## 限制与风险

1. Skill 是指导文本，不是强制执行的类型系统。代理可能跳过步骤、误读本地约束或在没有足够证据时声称完成；关键代码、迁移和外部发布仍需人工 review。
2. 自动更新会改变提示、流程和输出。生产仓库应使用 skills-lock.json 或固定 commit，并在更新后审查 diff。
3. 不要在同一个宿主同时安装插件和 skills.sh 复制版，否则同一个 Skill 可能被加载两次，造成重复指令或版本冲突。
4. setup-matt-pocock-skills 会修改项目文档，并可能创建 issue tracker 配置；运行前应检查现有 AGENTS.md、CLAUDE.md、GLOSSARY 和 ADR，避免覆盖团队约定。
5. Skills 可能引导代理访问 GitHub Issues、写入文件、执行测试或调用命令行工具。权限、密钥、沙箱和网络边界仍由宿主和项目自己的配置决定。
6. 项目包含进行中的 Skills；目录名称和推荐流程会随作者实践变化。使用时应查看当前 README 和目标 SKILL.md，不要只依赖旧的博客或截图。

本次研究依据官方仓库 README、Skill 文件和 skills.sh 入口整理，没有在本项目中安装或执行这些 Skills。

## 趋势判断

这类项目代表 coding agent 从聊天提示走向仓库内工程协议的趋势。可组合的 Markdown Skill 让团队能把需求对齐、测试、架构和 review 的经验版本化，并让多个模型共享同一套工作词汇。它的价值不只在自动完成更多代码，而在于把代理的决策过程拆成可检查步骤。后续应观察宿主对标准 Skill 格式和锁文件的支持、技能更新是否保持向后兼容，以及团队能否用缺陷率和交付周期证明这些流程优于一条超长 system prompt。Stars 很高说明传播范围，但不能单独证明每个 Skill 在不同代码库都有效。

## 官方来源

- [GitHub 仓库与完整 README](https://github.com/mattpocock/skills)
- [skills.sh 项目页面](https://skills.sh/mattpocock/skills)
- [安装器与更新说明（README）](https://github.com/mattpocock/skills#installation-30-second-setup)
- [setup-matt-pocock-skills](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md)
- [TDD Skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md)
- [代码审查 Skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md)
- [GitHub 项目许可证](https://github.com/mattpocock/skills/blob/main/LICENSE)
