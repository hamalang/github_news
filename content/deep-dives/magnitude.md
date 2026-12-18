---
repo: magnitudedev/magnitude
name: Magnitude
category: agents
source_url: https://github.com/magnitudedev/magnitude
docs_url: https://docs.magnitude.dev/
language: Rust
research_checked: 2026-12-17
quick_summary: 本地开源推理引擎，把模型权重分布在 GPU 显存、系统内存与 SSD，并提供桌面端、CLI、Docker 与兼容 API。
---

# Magnitude：面向本地硬件的模型推理引擎

![Magnitude 的本地模型与代理生态图](assets/article-images/magnitude.png)

*图片：Magnitude 官方仓库生态图（[查看原图](https://github.com/magnitudedev/magnitude/blob/main/assets/readme/ecosystem-light.png)）。*

## 项目定位

Magnitude 当前是本地模型推理工具，不是浏览器自动化 Agent。桌面应用负责发现模型、下载、连接编码 Agent；无桌面环境可用 CLI 或 Docker 运行服务。项目 README 列出的系统包括 macOS、Windows、Linux，硬件覆盖 Apple Silicon、NVIDIA、AMD、Intel GPU 和 CPU。许可证为 Apache-2.0。本文按官方仓库和文档于 2026-12-17 核对。

## 快速开始

桌面用户从官方仓库的下载入口选择系统安装包，启动后到 Discover 选择机器推荐的模型并下载，再到 Connections 连接 Pi、OpenCode、Hermes、Codex 等 Agent。先从推荐模型开始，确认本机的内存与速度表现后再尝试更大的量化版本。

Linux 或 macOS 服务器可安装 CLI：

    curl -fsSL https://magnitude.dev/install.sh | sh
    magnitude serve
    magnitude models recommend --limit 5
    magnitude models pull MODEL_ID
    magnitude models show MODEL_ID

模型管理命令应使用推荐列表返回的准确模型 ID。首次拉取会下载模型文件；首次推理还可能包含模型加载和设备初始化时间，后续请求通常复用已加载模型与缓存。Windows 可按官方 CLI 文档使用 PowerShell 安装方式。

## 使用方式

1. **桌面应用**：浏览推荐模型，检查运行所需资源，下载模型并从 Connections 为支持的编码 Agent 配置本地服务。
2. **CLI 服务**：运行 magnitude serve 后，可在同机浏览器访问 http://127.0.0.1:10100，或用 status 检查服务。
3. **HTTP API**：OpenAI 兼容地址为 http://127.0.0.1:10100/inference/v1，Anthropic 兼容地址为 http://127.0.0.1:10100/inference/anthropic。先 GET /inference/v1/models，再在请求中使用返回的准确模型 ID；本机调用不需要 API key。
4. **容器和远程调用**：官方 Docker 镜像提供服务和 CLI。持久卷保存模型与设置；外部设备访问前必须配置网络访问密钥。Docker Desktop 在 Mac 上不能把 GPU 交给容器，模型看到的内存也受容器虚拟机资源上限影响。

## 架构与技术路线

官方仓库将推理实现拆为 Rust 引擎与 Seismic 执行层：引擎负责模型架构识别、请求生命周期、生成、调度和状态；Seismic 负责数值程序、编译、资源绑定及 CPU、Metal、CUDA、Vulkan 等设备后端。服务层提供 HTTP 接口、模型目录、设备评估和工作进程生命周期。仓库中也包含模型转换、兼容性评估和硬件基准工具。

对于稀疏 MoE，官方说明其把共享层和常用专家尽量放在显存、较常用专家放入 RAM，其余权重保存在 NVMe SSD，并预测和预读即将使用的专家。下载模型时会针对当前芯片调优内核；项目还使用 speculative decoding drafter 和共享前缀缓存来改善生成及多会话吞吐。这些机制不代表所有模型和设备都有相同速度。

## 适用场景

- 在个人电脑或工作站运行开源模型，减少向第三方 API 发送提示词和文件的需要。
- 给本机编码 Agent 提供统一的模型端点，或在有合适 GPU 的服务器上部署本地推理服务。
- 以同一 API 接口更换支持的模型，并比较不同硬件、量化与并发配置。

## 限制与风险

- “支持 GGUF”受模型架构族和项目当前兼容清单约束；不应假设任意 Hugging Face 仓库都能直接运行。用 CLI 的 models families 或官方模型页核对支持范围。
- SSD/RAM 分层让某些稀疏大模型可以超出显存容量运行，但仍要有足够内存容纳活跃专家及 KV 状态；从 SSD 读取的部分可能明显降低生成速度，NVMe 带宽和模型量化都会影响结果。
- 支持 CPU 不等于 CPU 推理速度适合交互。首个请求可能较慢，具体表现需按自己的模型、上下文长度、内存限制和并发负载测量。
- 项目官网给出的速度是特定模型、量化、提示长度和 speculative decoding 条件下的项目方基准，不宜直接外推到其他机器。
- 本机 API 默认无需密钥；启用网络访问或在容器中发布端口时，应设置强密钥、限制可达网络并妥善保管持久卷中的配置。
- 项目称提示词、文件和模型留在本机；若开启远程 API，数据会经你所配置的网络访问服务传输，需按实际拓扑评估隐私边界。

## 趋势判断

Magnitude 的差异点不是提供更多 Agent 工作流，而是针对本机芯片优化推理，再通过兼容 API 接入 Agent。官方仓库将 Rust 与设备编译执行层分离，并把稀疏专家的内存分层作为重点，这条路线回应了“在消费级机器本地运行更大模型”的需求。评估热度时，可结合近期 Stars 变化、提交活动、支持模型族和实测性能；仓库受欢迎度与独立性能证据应分开看。

## 官方来源

- [GitHub 仓库与安装入口](https://github.com/magnitudedev/magnitude)
- [CLI-only 安装与服务文档](https://docs.magnitude.dev/installation/cli-only)
- [Docker 部署文档](https://docs.magnitude.dev/installation/docker)
- [API 接口说明](https://github.com/magnitudedev/magnitude/blob/main/docs/api/overview.mdx)
- [模型、硬件和隐私 FAQ](https://github.com/magnitudedev/magnitude/blob/main/docs/faq.mdx)
- [推理引擎架构说明](https://github.com/magnitudedev/magnitude/blob/main/inference/docs/overview.md)
- [Apache-2.0 许可证](https://github.com/magnitudedev/magnitude/blob/main/LICENSE)

