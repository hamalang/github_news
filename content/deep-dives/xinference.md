---
repo: xorbitsai/inference
name: Xinference
category: ai
source_url: https://github.com/xorbitsai/inference
docs_url: https://inference.readthedocs.io/en/latest/
language: Python
stars: 9725
forks: 933
license: Apache-2.0
last_pushed: 2026-12-17T08:42:07Z
quick_summary: 在本机到多机集群部署多类开源模型，并用 Web UI、CLI、Python SDK 或兼容 OpenAI 的 API 统一调用。
---

# Xinference（Xorbits Inference）

![Xinference 的模型服务控制台](assets/article-images/xinference.png)

*图片：Xinference 官方仓库截图（[查看原图](https://github.com/xorbitsai/inference/blob/main/assets/screenshot.png)）。*

**一句话判断：** Xinference 是一个自托管的模型推理与服务平台。它把模型目录、模型启动、硬件/推理引擎选择、API 服务和运行管理放到同一个控制面，适合希望在自己的机器或集群里统一运行多种模型的团队。

> 本分析基于项目 README、官方文档入口和 GitHub 仓库元数据。仓库元数据快照时间为 2026-12-17；没有在本机安装 Xinference，也没有复测 README 中的性能数据。

## 项目做什么

项目提供从单机到分布式集群的模型部署。README 列出 400 多个内置模型，覆盖语言、视觉、文本嵌入、重排、图像、音频、视频，以及仍标为 experimental 的决策、3D 和世界生成模型。用户也可以注册自定义模型，包括传统机器学习模型。模型可通过 Web 管理界面、命令行、Python SDK，以及 OpenAI 兼容 API 进行部署或调用。

它主要解决三类运维问题：统一托管不同模型、根据模型/硬件选择推理后端，以及给上层应用提供相对稳定的 API。它不会替用户提供 GPU、模型权重、第三方模型许可或模型供应商的 API 密钥。

## 关键能力

- **多模型和任务类型：** 内置模型目录覆盖文本生成、视觉、embedding、rerank、图像和音视频等类型；用户可以注册自有模型。
- **可选推理后端：** 对支持的模型可选择 vLLM、SGLang、TensorRT-LLM、Transformers、llama.cpp 或 MLX。硬件支持取决于具体模型与引擎，可包括 CPU、GPU 和 Apple Silicon。
- **从单机扩展到集群：** 可添加 Worker 和副本；特定引擎支持跨 Worker 承载大模型，部分组合支持 prefill/decode 分离。每一种分布式能力都受引擎、模型和硬件组合限制。
- **面向应用的 API：** OpenAI 兼容端点和 Anthropic 兼容端点；README 说明在受支持的模型上提供 streaming、tool calling。也可用 Web UI、CLI 或 Python SDK 管理和调用。
- **部署管理：** Web UI 用于挑选模型、按硬件推荐配置、部署模型并进行交互；项目也提供性能测试 UI。README 还描述了帐户/API Key 管理、运行指标、日志、审计和 OpenTelemetry 导出。
- **扩展方式：** 可以通过 Docker、Kubernetes 运行；支持模型注册和与 LangChain、LlamaIndex、Dify 等框架/产品集成。

## 快速上手：本机服务与 API 调用

以下是官方 README 当前给出的 pip 路径。实际安装环境需要匹配所选模型与推理后端；首次启动模型时，Xinference 会下载权重并安装需要的引擎依赖。

1. 安装并启动服务：

   ~~~bash
   pip install xinference
   xinference-local --host 127.0.0.1
   ~~~

2. 打开 http://127.0.0.1:9997。首次运行时，从服务日志读取 setup token，创建管理员账户并登录。

3. 在 **Launch Model** 搜索模型（README 示例为 **qwen3.5**），根据硬件推荐配置，检查后部署。首次部署会下载模型。

4. 在 **API Key Management** 创建 API key，再调用聊天 API：

   ~~~bash
   export XINFERENCE_API_KEY="<your-api-key>"
   curl --fail-with-body http://127.0.0.1:9997/v1/chat/completions \
     -H "Authorization: Bearer $XINFERENCE_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{
       "model": "qwen3.5",
       "messages": [{"role": "user", "content": "Translate this sentence into Spanish: The model is ready."}],
       "enable_thinking": false,
       "max_tokens": 96
     }'
   ~~~

   示例中的 qwen3.5 是 README 的示例 Model UID；以实例 **Running Models** 页面显示的 UID 为准。API key 应作为秘密保存，勿提交到代码库。

## 其他使用路径

| 目标 | 官方入口 | 适用说明 |
| --- | --- | --- |
| 通过浏览器启动和试用模型 | [Quick start](https://github.com/xorbitsai/inference#quick-start) | 适合首次试跑、管理实例、交互测试及创建 API key。 |
| 接入已有 OpenAI 客户端 | [Client API](https://inference.readthedocs.io/en/latest/user_guide/client_api.html) | 把 base URL 指向 Xinference 的 /v1 服务端点，使用模型 UID 和 Xinference API key。具体客户端参数见文档。 |
| 用 Python SDK | [Client API](https://inference.readthedocs.io/en/latest/user_guide/client_api.html) | 通过官方 SDK 部署/调用；README 将 Python SDK 列为管理与调用方式。 |
| 用 CLI 管理 | [Installation](https://inference.readthedocs.io/en/latest/getting_started/installation.html) · [CLI reference](https://inference.readthedocs.io/en/latest/) | 适合终端中启动服务和管理模型。完整参数以当前版本的 CLI 文档为准。 |
| Docker / Docker Compose | [Docker installation](https://inference.readthedocs.io/en/latest/getting_started/using_docker_image.html) · [Installation](https://inference.readthedocs.io/en/latest/getting_started/installation.html) | 适合容器化运行；README 说明 v5.0 的 Docker Compose AI Assistant 示例会同时启动 Xagent，并预先启动一个专用小模型。 |
| Kubernetes | [Kubernetes guide](https://inference.readthedocs.io/en/latest/getting_started/using_kubernetes.html) | 面向编排部署；集群资源、GPU 调度和引擎能力需按官方安装指南配置。 |
| 注册自定义模型 | [Custom models](https://inference.readthedocs.io/en/latest/models/custom.html) | 让平台服务内置目录之外的模型，包括 Flexible 类型的传统 ML 模型。 |
| 接入 LangChain / LlamaIndex 等 | [LangChain integration](https://reference.langchain.com/python/langchain-community/llms/xinference/Xinference) · [LlamaIndex integration](https://developers.llamaindex.ai/python/framework/integrations/llm/xinference_local_deployment/) | 在已有应用链路中复用本地部署。还可按官方列出的集成指南连接 Dify、FastGPT 等。 |

## 架构与运行方式

从公开说明看，Xinference 的关键组成是一个控制服务和承载推理任务的 Worker。服务通过 Web UI、CLI、SDK/API 接收部署与推理请求；Worker 加载模型并通过所选后端执行推理。单机适合开发与轻量服务，多 Worker/多副本用于扩展容量；大模型跨节点、异构引擎副本、prefill/decode 分离则需要匹配的后端与硬件。对具体生产部署，应以分布式推理、后端和模型文档中的支持矩阵为准。

开源版与商业版功能边界需要留意：README 将 active/standby 高可用、集中角色与页面/API 权限、SSO、自动扩缩容、部分批处理 API 和微调任务列为 Enterprise 能力；社区版不应被假定拥有这些商业能力。开源版也列有基础帐户与 API key 管理、手动副本扩缩、指标/日志/审计及 OpenTelemetry 导出。

## 适合的场景

- 开发团队希望在本地、机房或云主机部署开源模型，并由多个应用共享一个 OpenAI 风格接口。
- 平台团队需要通过 UI 管理多个模型和推理后端，降低模型服务入口的碎片化。
- 需要在 CPU、GPU 或 Apple Silicon 等不同环境间试用模型，且愿意核对每个模型/引擎组合的兼容性。
- 研究或内部应用需要部署 embeddings、reranking、视觉、语音等文本生成之外的模型服务。
- 需要先单机验证，再评估是否升级为多 Worker 部署。

## 优势

1. **模型范围宽：** 同一平台覆盖多种任务类型，减少为了每一种模型分别维护服务栈的需要。
2. **接入门槛较低：** Quick start 给出完整的本机 UI 与一次 API 调用路径；OpenAI 兼容端点可降低应用迁移成本。
3. **后端选择灵活：** 可以针对支持的模型在多个推理引擎间选择，并支持本机到分布式部署。
4. **项目成熟度证据较强：** 截至本报告元数据时间，GitHub 显示约 9,725 stars、933 forks；README 列有版本发布、PyPI/Docker 发布、CI 和多语言文档。Star 数反映关注度，不能单独证明生产可靠性。

## 限制与注意事项

- **资源开销由模型决定：** 模型权重、显存/内存和引擎依赖可能很大。小机器可运行的模型与生产并发能力并不相同。部署前需核实硬件、量化格式、模型 license 和后端支持。
- **首次运行需要下载：** 模型权重通常不随 pip 包提供；网络、磁盘和模型仓库权限会影响首轮部署。私有/受限权重可能需要外部凭据。
- **兼容性不是全覆盖：** 任务类型、硬件与推理引擎的组合会限制特性；tool calling、分布式运行、异构副本和 P/D 分离需按文档逐项确认。
- **实验功能需谨慎：** README 明确将决策、3D、世界生成等部分类型标为 experimental。
- **对外暴露要加固：** 示例监听地址 127.0.0.1 只供本机访问。部署到网络前，配置合适的监听、认证、TLS、网络隔离、API key 轮换及日志处理。不要把服务 token 或 key 放进前端代码。
- **自托管需要运维：** 用户负责更新、模型供应链、硬件调度、监控和可用性；开源版不包含 README 列明的部分 Enterprise 运维/治理功能。

## 趋势判断

Xinference 所处方向是“开源模型数量快速增加后，将模型部署、推理后端和统一 API 做成平台”。本次 GitHub 检索时，仓库 README 宣称支持 400 多个内置模型，且近期持续添加新模型；仓库当天有代码更新。适合关注自托管推理、异构硬件和多模态服务的工程团队。是否能成为生产平台，要通过目标模型的准确性、吞吐量、延迟、可观测性、安全性与版本升级测试来验证；README 的兼容性矩阵和性能示例不能代替目标环境基准测试。

## 来源

- [GitHub repository and README](https://github.com/xorbitsai/inference)
- [Official documentation](https://inference.readthedocs.io/en/latest/)
- [Installation](https://inference.readthedocs.io/en/latest/getting_started/installation.html)
- [Backends and hardware](https://inference.readthedocs.io/en/latest/user_guide/backends.html)
- [Distributed inference](https://inference.readthedocs.io/en/latest/user_guide/distributed_inference.html)
- [Client API](https://inference.readthedocs.io/en/latest/user_guide/client_api.html)
- [Built-in model catalog](https://inference.readthedocs.io/en/latest/models/builtin/index.html)
- [Custom models](https://inference.readthedocs.io/en/latest/models/custom.html)
