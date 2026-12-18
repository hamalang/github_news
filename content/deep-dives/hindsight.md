---
repo: hindsightai/hindsight
name: Hindsight
category: ai
source_url: https://github.com/hindsightai/hindsight
docs_url: https://hindsight.ai/oss
language: Python
stars: 74269
forks: 9186
license: MIT
last_pushed: 2026-12-17T09:41:09Z
quick_summary: 面向 AI agent 的长期记忆系统，提供 retain、recall、reflect 三种操作，并支持独立服务、嵌入式 Python、SDK、LLM 包装器、MCP 与多种 agent 集成。
---

# Hindsight：让 Agent 从长期记忆中学习

![Hindsight 长期记忆系统概览](assets/article-images/hindsight.webp)

*图片：Hindsight 官方仓库概览图（[查看原图](https://github.com/hindsightai/hindsight/blob/main/hindsight-docs/static/img/hindsight-overview.webp)）。*

> 数据快照：GitHub 仓库 API，2026-12-17。功能、安装方式和集成情况以项目 README 与官方文档为准；星标数和推送时间会继续变化。

## 项目解决什么问题

Hindsight 是一个为 AI agent 提供长期记忆的开源系统。它想解决的不是单纯“把聊天记录存起来”，而是把对话和 agent 经历整理成可检索、可累积修订的记忆，让后续会话能获取相关背景。项目把能力分成三类操作：<code>retain</code> 写入记忆，<code>recall</code> 按问题检索，<code>reflect</code> 对已有记忆做较深入的综合回答。

它将每个用户、agent 或项目的记忆放在独立的 **bank** 中。文档描述的记忆类型包括世界事实、经历、观察结果以及 mental models（对 bank 中信息的持续归纳）。观察结果保留证据并可随着新信息被修订；mental models / pages 则可被后台刷新，用作稳定的项目或用户背景。

## 当前信号

截至 2026-12-17 的仓库快照：约 74,269 stars、9,186 forks，主语言 Python，MIT 许可，最近一次推送为 2026-12-17。README 还列出发行工作流、PyPI/npm 客户端、文档站、集成目录、cookbook、benchmark 页面和 Slack 社区。这些迹象表明项目不只是一份概念验证；但星标、下载徽章和 README 中的企业使用/性能描述本身不能替代独立的安全审查、实际负载测试或维护承诺评估。

## 核心能力与工作方式

### 三种记忆操作

- **Retain**：提交对话或事件文本。服务端使用配置的 LLM 抽取事实、实体、关系和时间信息，并规范化后写入记忆索引。可以附加上下文、时间戳和元数据。
- **Recall**：面向检索的问题。README 描述其并行组合语义向量、关键词 BM25、实体/时间/因果关系和时间范围检索，再融合排序并按 token 预算裁剪。
- **Reflect**：对 bank 中的资料进行更综合的推理，适合“我应了解这个用户/项目的什么？”或“项目现在有哪些风险？”等需要归纳的问题。

项目文档称这些过程还会维护 observations，并可刷新 mental models 与 pages。需要区分项目的设计说明与实际效果：不同模型、数据量和召回预算会改变质量、延迟及成本，应该以目标数据集做验证。

### 主要接入方式

1. **独立服务 + SDK/REST/CLI**：将服务部署在本地、容器或 Kubernetes 上，由 Python、Node.js、Go、CLI 或 REST 客户端显式调用 retain、recall、reflect。
2. **Python 嵌入模式**：安装 hindsight-all，在 Python 进程中以 HindsightServer 管理本地服务生命周期，不需要单独部署 API 服务。
3. **LLM 客户端包装器**：hindsight-litellm 可包装 OpenAI / Anthropic 客户端，在模型请求前 recall、之后 retain；适合想少改现有调用代码的场景。需要显式控制记忆时，官方建议直接用 SDK 或 REST API。
4. **Agent、IDE 与框架集成**：官方集成目录包含编码 agent、agent 框架及低代码工具；另有 coding-agents 安装器，用于把项目记忆接入多种 CLI 编码 agent。具体可用功能应以对应集成页为准。
5. **MCP**：服务内建按 bank 区分的 MCP endpoint，可把记忆操作提供给支持 MCP 的客户端。
6. **托管云**：README 将 Hindsight Cloud 列为免自建服务的选项；需要账户/凭证和付费计划条件，以官方价格页为准。

## 快速上手

### 方式 A：Docker 自带存储（官方推荐）

前提：Docker 可用，并为所选 LLM provider 配置凭证。下面使用 OpenAI 环境变量示例；不要把真实 API key 写入仓库或 shell 历史记录。

~~~bash
export OPENAI_API_KEY='你的密钥'
docker run -it --pull always --name hindsight --restart unless-stopped \
  -p 8888:8888 -p 9999:9999 \
  -e HINDSIGHT_API_LLM_API_KEY=$OPENAI_API_KEY \
  -v hindsight-data:/home/hindsight/.pg0 \
  images.hindsight.ai/hindsight:latest
~~~

README 给出的本地 API 地址为 <code>http://localhost:8888</code>，UI 地址为 <code>http://localhost:9999</code>。数据卷用于保留本地数据。项目也支持连接外部 PostgreSQL；该部署方式需要按照仓库的 <code>docker/docker-compose</code> 配置提供数据库密码，并参阅 storage 文档。

### 方式 B：Python 客户端

启动服务后，安装客户端并显式使用三种操作：

~~~bash
pip install hindsight-client -U
~~~

~~~python
from hindsight_client import Hindsight

client = Hindsight(base_url="http://localhost:8888")
client.retain(
    bank_id="my-bank",
    content="Alice works at Google as a software engineer",
)
memories = client.recall(bank_id="my-bank", query="What does Alice do?")
answer = client.reflect(bank_id="my-bank", query="Tell me about Alice")
~~~

给每个用户/项目分配符合隔离策略的 bank_id。线上系统还要为服务端配置身份验证、访问控制、数据保留与删除策略；仅使用不同 bank 名称不能替代业务层的授权设计。

### 方式 C：Python 嵌入模式

适合希望从 Python 应用中管理本地服务生命周期的原型或单机工具。

~~~bash
pip install hindsight-all -U
~~~

~~~python
import os
from hindsight import HindsightServer, HindsightClient

with HindsightServer(
    llm_provider="openai",
    llm_model="项目支持的模型名",
    llm_api_key=os.environ["OPENAI_API_KEY"],
) as server:
    client = HindsightClient(base_url=server.url)
    client.retain(bank_id="my-bank", content="Alice works at Google")
    result = client.recall(bank_id="my-bank", query="Where does Alice work?")
~~~

模型名和 provider 参数应按官方模型文档配置；上面的环境变量应由密钥管理器注入。Intel macOS 用户须按安装指南选择 hindsight-all-slim。

### 方式 D：包装现有 OpenAI 调用

~~~bash
pip install hindsight-litellm
~~~

~~~python
from openai import OpenAI
from hindsight_litellm import wrap_openai

client = wrap_openai(
    OpenAI(),
    bank_id="user-123",
    hindsight_api_url="http://localhost:8888",
)
response = client.chat.completions.create(
    model="你的模型名",
    messages=[{"role": "user", "content": "What do you know about me?"}],
)
~~~

README 说明包装器默认可连接 Hindsight Cloud，也可通过 hindsight_api_url 指向自托管实例；逐调用配置可覆盖 bank、recall budget 等选项。上线前要检查包装器是否符合应用的数据边界、重试逻辑和延迟预算。

### 方式 E：编码 Agent 与 MCP

仓库 README 给出以下编码 agent 安装命令：

~~~bash
npx @vectorize-io/hindsight-coding-agents install all
# 或只接入一个受支持的 agent
npx @vectorize-io/hindsight-coding-agents install claude-code
~~~

该集成文档称会按仓库使用独立 bank，并从 Git 历史与过往 session 形成项目记忆。应先审查其读取的数据、生成的配置和 agent 启动钩子，再在敏感或大型仓库中启用。MCP 客户端可使用 <code>http://localhost:8888/mcp/{bank_id}/</code>，具体鉴权与客户端配置见 MCP 文档。

## 典型使用场景

- 个性化聊天：按用户 bank 保存偏好和重要事实，再在后续会话 recall。
- 长周期工作 agent：积累任务历史和已验证信息，避免每次从零开始。
- 编码助手：记住仓库架构、开发约定和当前工作，并在 session 开始时提供上下文。
- 项目、销售或客服 agent：用 reflect 从跨会话历史中归纳风险、用户反馈或尚未解决的问题。
- 现有 LLM 应用：通过客户端包装器快速试验自动 recall/retain，或使用 SDK/REST 明确控制边界。

官方 README 也提醒，简单 n8n 流程可能用不上完整长期记忆系统；如果仅需聊天历史或小型语义检索，部署独立服务的复杂度可能过高。

## 架构与运维特点

README 描述的默认存储组合是 PostgreSQL + pgvector，也提供名为 pg0 的嵌入式数据库选项，并提及 Oracle AI Database 企业部署。配置可以按全局、tenant、bank 层级设置。文档还列出 Prometheus 指标、管理 CLI、webhook 事件和扩展点。整体是一个需要管理模型 provider、持久化存储、访问隔离、后台记忆整理和客户端集成的服务，而不是只在提示词里拼接一段历史。

## 优点与适配判断

- 操作边界清晰：retain / recall / reflect 能分别接入应用的写入、查找和综合推理流程。
- 集成入口多：SDK、REST、CLI、MCP、包装器、编码 agent 和框架适配，便于逐步接入。
- 提供自托管路径，也提供嵌入式和托管方案；对模型 provider 的选择较广，README 还列出完全本地 provider。
- 记忆带有证据与来源概念，且 mental models/pages 有增量更新机制，适合需要跨会话积累上下文的任务。

更适合：有明确跨会话学习需求、可承担服务运维、能评估记忆质量和数据安全的 agent 团队。较不适合：一次性问答、纯短上下文任务、对外部模型调用或持久保存用户输入有严格限制但尚未建立策略的应用。

## 局限与上线前检查

- **模型成本和延迟**：retain 的抽取、recall 的重排和 reflect 的推理可能触发模型调用；应按 provider、模型、token 预算和请求量实测成本与延迟。
- **数据治理**：bank 隔离是应用数据设计的一部分。须确认租户授权、删除/导出、日志、备份、保留期限、PII 处理和存储位置。README 所列 Memory Defense 是可选能力，不能假设默认已完成脱敏。
- **记忆质量**：错误、过时或冲突信息可能被长期保留。需要制定纠错、来源核验、过期与删除策略，并用真实任务测 recall/reflect 结果。
- **安全边界**：读取 agent 的历史或 Git 数据会扩大数据暴露面；模型输出也可能将记忆中的不可信文本当作指令。应做权限最小化和提示注入测试。
- **部署复杂度**：生产运行需考虑数据库备份、迁移、容量、模型可用性、认证、监控和升级。项目提供相应文档，但部署者仍须完成自己的运维验证。
- **基准声明**：README 报告 LongMemEval 结果并链接持续更新的 benchmark 页面，也提及合作方复现；这不保证特定模型、数据分布或工作负载下的效果。阅读基准页面时要核对评测时间、基线、模型和成本/延迟。

## 趋势判断

Hindsight 所处的方向是“Agent 运行时记忆”从简单历史检索扩展到结构化写入、多路召回、反思、项目记忆和生态集成。其公开的 SDK/文档/部署形态较完整，显示该类别正由原型阶段走向应用基础设施；与此同时，服务端与模型调用增加了运维、成本和治理要求。观察它时，建议跟踪版本发布、集成覆盖、benchmark 方法和 self-host 默认安全设置，而不只看 stars。

## 官方资料

- [GitHub 仓库与 README](https://github.com/hindsightai/hindsight)
- [官方文档](https://hindsight.ai/oss)
- [安装指南](https://hindsight.ai/oss/developer/installation) · [模型配置](https://hindsight.ai/oss/developer/models) · [存储](https://hindsight.ai/oss/developer/storage)
- [Python SDK](https://hindsight.ai/oss/sdks/python) · [Node SDK](https://hindsight.ai/oss/sdks/nodejs) · [Go SDK](https://hindsight.ai/oss/sdks/go) · [CLI](https://hindsight.ai/oss/sdks/cli) · [REST API](https://hindsight.ai/oss/api-reference)
- [Agent 集成目录](https://hindsight.ai/oss/integrations) · [MCP 服务](https://hindsight.ai/oss/developer/mcp-server) · [Cookbook](https://hindsight.ai/oss/cookbook)
- [LongMemEval 论文](https://arxiv.org/abs/2512.12818) · [持续更新的 benchmark](https://benchmarks.hindsight.ai/)

