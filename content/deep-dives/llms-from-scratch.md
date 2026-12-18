---
repo: rasbt/LLMs-from-scratch
name: LLMs-from-scratch
category: ai
source_url: https://github.com/rasbt/LLMs-from-scratch
docs_url: https://github.com/rasbt/LLMs-from-scratch#readme
language: Python / PyTorch
stars: 110099
forks: 17032
license: Apache-2.0 (LICENSE.txt; datasets and pretrained weights have separate terms)
last_pushed: 2026-12-17T03:22:48Z
quick_summary: A book-aligned, notebook-first implementation of a small GPT language model, from text tokenization and attention through pretraining and fine-tuning.
---

# LLMs-from-scratch：从张量开始理解 GPT

![Build a Large Language Model (From Scratch) 封面](assets/article-images/llms-from-scratch.jpg)

*图片：项目作者 Sebastian Raschka 的官方书籍封面（[查看原图](https://sebastianraschka.com/images/LLMs-from-scratch-images/cover.jpg)）。*

## 一句话判断

这是 Sebastian Raschka 的《Build a Large Language Model (From Scratch)》配套代码库，适合用 PyTorch 动手理解 GPT 的组件和训练流程。它把语言模型拆成可读、可运行的章节笔记本，并提供精简 Python 脚本、练习和选读扩展；它是学习与实验材料，不是可直接替换生产推理服务的模型包。

## 项目定位与路线

主线从文本走到可微调的 GPT：

1. **文本表示（第 2 章）**：把原始文本拆成 token ID，构造带上下文窗口的训练样本和批次。这里能观察词表、tokenizer 与滑动窗口怎样决定模型实际看到的输入。
2. **自注意力（第 3 章）**：实现查询、键、值投影和因果掩码，再组合多头注意力。核心目标是看懂每一步张量形状、注意力权重以及“不能看见未来 token”的约束。
3. **GPT 架构（第 4 章）**：将 token / 位置嵌入、Transformer 块、层归一化和输出头组合起来，用逐 token 生成把模型闭环跑通。
4. **预训练（第 5 章）**：训练模型预测下一个 token，监控训练和验证损失，再用生成结果检查学到的文本模式。小型示范模型让训练循环容易理解，但不会复现商业基础模型的数据规模或能力。
5. **下游微调（第 6–7 章）**：第 6 章将模型改成文本分类器；第 7 章整理指令样本、训练回答格式，并用独立脚本和 Ollama 等入口评估生成结果。

主章节尽量使用原生 PyTorch 组件，不靠 Transformers 这类高层 LLM 框架替读者隐藏模型实现。附录和 bonus 目录继续讲 LoRA、KV cache、分布式训练、不同注意力结构和其他架构，建议先掌握 GPT 主线再选读。

## 适合谁、适合做什么

- **应用开发者**：从代码层面补齐 tokenizer、attention、训练目标与微调的因果链，判断高层库背后的行为。
- **学生和讲师**：按章节课堂演示、完成练习，修改小型数据集观察损失和生成文本如何变化。
- **研究原型**：快速替换数据、模型部件或微调任务，做可解释的小规模对照实验。
- **读书实践**：将书中理论和运行中的张量逐段对应；只想使用已经训练好的模型的人不必从这个仓库开始。

## 安装与第一次运行

仓库提供 CPU/本地、Google Colab、Lightning Studio 和 Docker DevContainer 几种路径。最直接的是本地 Python 虚拟环境：

当前 `pyproject.toml` 要求 Python 3.10 至 3.14。

```bash
git clone --depth 1 https://github.com/rasbt/LLMs-from-scratch.git
cd LLMs-from-scratch
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
jupyter lab
```

打开 `ch02/01_main-chapter-code/ch02.ipynb`，从 tokenization 和数据加载开始；之后依次运行 `ch03/01_main-chapter-code/ch03.ipynb`、`ch04/01_main-chapter-code/ch04.ipynb`。想先检查可复用的精简实现，可以读第 4 章的 `gpt.py`，再按第 5 章的 notebook / `gpt_train.py` 跑预训练。笔记本按章节组织，依次运行比单独跳转到后面训练脚本更容易满足其文件和数据依赖。

若只需要主章节之外的可选材料，项目说明建议在根目录安装 `bonus` 依赖组：

```bash
python -m pip install uv  # 若尚未安装 uv
uv pip install --group bonus
```

在 Colab 中，可以通过 GitHub 菜单打开章节 notebook；除了安装 `requirements.txt`，还要把 notebook 引用的 Python 文件和数据文件放进运行环境。Lightning Studio 环境会保留文件，适合长时间实验；配置 GPU 可缩短第 5–7 章的训练和微调时间。

## 实际使用方式

**沿着课程逐章学习。** 先运行 notebook 中每个单元，再独立实现练习。遇到结果异常时，核对 token IDs、batch 的维度、mask、loss 输入和模型 `train` / `eval` 状态。仓库 README 提供各章的主 notebook、简要脚本和 exercise solutions 索引。

**改动数据和训练任务。** 在第 5 章数据加载与训练循环中替换文本语料，保留训练 / 验证拆分并检查数据版权、隐私和许可；在第 6 章将分类头用于自己的标签任务；在第 7 章按仓库的数据格式整理指令示例，再比较微调前后的回答质量。实验先从小数据与短训练开始，确认流程后再投入更多算力。

**将实现作为参考代码。** 将 `GPTModel`、数据加载、损失计算和生成函数作为研究或教学样例阅读、复制并修改。若项目要服务真实用户，另行补上推理批处理、资源管理、输入校验、评测集、监控和模型许可审查；此仓库本身没有承诺生产服务 API 或部署方案。

**使用预训练权重和选读扩展。** 主线不仅从零训练小模型，也展示如何载入较大的预训练权重再做分类或指令微调。第 4 章之后可按需求阅读 GQA、KV cache 等注意力扩展，附录 E 则介绍 LoRA。权重加载和扩展材料通常比基础笔记本需要更多显存、磁盘、网络下载或额外依赖，运行前逐个查看对应目录说明。

## 资源与工程特点

- 主章节覆盖 tokenizer / 数据集、attention、GPT 模型、生成、预训练和两种微调任务，形成从原理到实验的连贯路径。
- 同一章同时给出解释性 notebook 和部分总结脚本，读者可以从可视化讲解切换到更紧凑的 Python 实现。
- PyTorch 是主要建模框架；JupyterLab、tiktoken、TensorFlow、matplotlib、pandas、tqdm 等按章节所需列在 requirements 文件中。不是所有章节都会用到每个包。
- 主章节设计为普通笔记本也可以完成；本地可用 GPU 时会自动使用。需要训练第 5–7 章更大的实验时，GPU 是加速选择而不是入门前提。
- README 明确将代码与书籍章节对应。主章节希望保持书文一致，贡献者可从 issue、讨论区和 bonus 材料参与，但不能假定主章节接受任何偏离书稿的改动。

## 局限与注意事项

- **教学模型不等于大模型训练配方。** 小模型和精选示范数据帮助理解算法，不足以训练达到当代通用模型能力的基础模型。显存和训练时间也会随数据量、序列长度和模型大小迅速增长。
- **需要一定 Python 基础。** PyTorch 并非绝对前提，但理解张量、梯度和训练循环会明显更顺畅；仓库附录 A 补充 PyTorch 入门。
- **依赖和运行时间按章节不同。** 按 requirements 安装所有主线依赖比较省事，但只做前两章可选用隔离环境以避免不必要的重量依赖。bonus 内容需检查自己的额外依赖。
- **运行中可能下载数据或权重。** 在受限网络环境要预先准备文件；使用外部数据、基座权重或评测 API 时，另行检查来源许可和密钥保管。使用 OpenAI API 的扩展评测需要自行配置凭据；基础 notebook 学习不需要 API key。
- **数据与权重另行授权。** 仓库中的代码附有 Apache-2.0 `LICENSE.txt`；数据集和载入的预训练权重仍须分别核对各自条款，不能把代码许可证当成它们的授权。
- **研究结论需要自己验证。** 仓库提供代码与练习，不替代对照实验、统计显著性检查、安全评测或模型适用性评审。代码样例和依赖会随主分支更新，开始新实验时先看对应章节 README 与 troubleshooting。

## 趋势判断

这个项目的持续价值来自“把黑盒拆成可运行部件”，而不是发布一个争夺推理吞吐或基准榜单的模型。它把文本预处理、GPT 基线和微调过程做成逐章教学，同时逐渐增加对 KV 缓存、GQA、MoE、LoRA 等架构议题的选读材料，适合用于建立共同的工程词汇和可复现小实验。若要跟踪其更新，重点看主章节是否仍保持教材路径，以及 bonus 是否覆盖新模型结构并给出可运行代码；Star 变化只能作为关注信号。

## 官方来源

- [GitHub 仓库和章节目录](https://github.com/rasbt/LLMs-from-scratch)
- [主 README：章节索引、先决条件、硬件要求与练习](https://github.com/rasbt/LLMs-from-scratch/blob/main/README.md)
- [安装说明：本地、Docker、Lightning Studio 与 Colab](https://github.com/rasbt/LLMs-from-scratch/blob/main/setup/README.md)
- [依赖清单](https://github.com/rasbt/LLMs-from-scratch/blob/main/requirements.txt)
- [代码许可证](https://github.com/rasbt/LLMs-from-scratch/blob/main/LICENSE.txt)
- [第 4 章：GPT 实现与注意力扩展](https://github.com/rasbt/LLMs-from-scratch/blob/main/ch04/README.md)
- [第 7 章：指令微调主代码](https://github.com/rasbt/LLMs-from-scratch/tree/main/ch07/01_main-chapter-code)
- [配套书籍（Manning）](https://www.manning.com/books/build-a-large-language-model-from-scratch)

报告依据官方仓库当前公开 README、安装说明和目录索引整理；没有在本次报告中完整运行全部训练 notebook。
