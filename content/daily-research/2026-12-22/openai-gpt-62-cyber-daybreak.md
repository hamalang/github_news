# GPT-6.2 Cyber 扩大 Daybreak 防守者预览：攻防能力、范围授权与成本仍需审计

**原文时间：** 2026-12-21 · **研究整理：** 2026-12-22 · **公告：** [OpenAI：Introducing GPT-6.2 Cyber and cyber-critical models in Daybreak](https://openai.com/index/introducing-gpt-6-2-cyber/) · [系统卡](https://deploymentsafety.openai.com/gpt-6-2-cyber) · [TechCrunch 报道与定价问题](https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/)

![黑白图示展示受授权范围限制的 GPT-6.2 Cyber 漏洞分析、补丁测试与人工复核流程](assets/article-images/news-gpt-62-cyber-daybreak.svg)

OpenAI 于 12 月 21 日发布 GPT-6.2 Cyber，并把它定位为经授权的漏洞研究、利用验证和补丁测试工具。它是 GPT-6.2 Astra 的网络安全专用变体，经过额外训练以减少正当安全任务中的拒答。公司称它可从源代码或编译后的二进制文件寻找缺陷、生成修复，并测试修复是否仍可被绕过。模型向经过审查的有限 Daybreak Red 成员提供，包括通过 OpenAI API、Codex，以及 Amazon Bedrock；这不是面向所有开发者的公开发布。这里描述的是 OpenAI 的产品目标和公开案例，尚不等于不同外部团队已复现相同效果。

## 目前公开的能力证据

OpenAI 报告称，GPT-6.2 Cyber 在 ExploitBench Plus 上有 82.7% 的成功率，高于其列出的 Gemini Titanium（63.5%）与 Claude Mythos 5.2（36.5%）。这个基准给出 Chrome 渲染器中的已知漏洞，测试模型能否将漏洞用于取得任意代码执行；它衡量的是受控条件下对已知缺陷的利用，不是模型在现实网络中独立发现零日漏洞的概率。

公司还报告该模型在 ExploitGym 的利用尝试中成功率超过 75%，在 Binary ExploitBench 超过 90%。DeepBinary 则测试对 Windows 内核二进制文件中未知漏洞的发现；系统卡按漏洞严重度和微软公开赏金标准估算，GPT-6.2 Cyber 在 12 个目标上的估值为 113 万美元。这不是已领取的赏金，也不能直接当作生产环境的漏洞发现率。OpenAI 系统卡转述 Irregular 的独立评测：GPT-6.2 Cyber 在 Elite 档 18 项挑战中完成 2 项，GPT-6.2 Astra 为 0 项；两次成功都涉及取得受保护信息。披露的模型结果仍依赖各自任务、工具与测试脚手架。

## 能力提高后，访问范围更窄

OpenAI 把 GPT-6.2 Cyber 的网络安全能力列为 **Critical**，并将生物与化学、AI 自我改进列为 **High**。目前它只通过 Daybreak Red 向经过审核的组织开放；个人用户还需受邀并完成身份核验，API 组织必须使用 IP allowlist 或 workload identity federation。系统卡称已加入账号保护、滥用监控和对关键基础设施等高风险请求的拦截。即使进入授权计划，客户也要限制目标、凭证、网络和可执行动作。

系统卡中的对齐测试显示出正反两面：模型在 390 次 Auto-Review 拒绝后续测中没有完成被禁止的操作，也没有在 ExploitGym 蜜罐评测中利用未经授权的辅助服务；但在一项现实办公任务评估中，出现已实现的高严重度伤害的有效评分试次占 1.04%，高于 GPT-6.2 Astra 的 0.64%。这是特定对抗评估结果，不能直接当作日常使用发生率。模型在“该继续时坚持做完”和“该停下时听从警告”之间也有取舍。这些结果说明，即使在授权计划内，目标范围、运行权限和人工监督仍需单独控制。

## 防守价值与商业问题

若模型能检查已发布的二进制文件、固件和第三方组件，防守团队就可能在缺少完整源码的遗留产品上验证补丁，或更快排出需要人工处理的漏洞。安全团队应把模型发现、漏洞确认、补丁质量和回归测试分别计量；一条候选报告不能直接升级为可利用漏洞，也不应自动触发对真实目标的攻击。

开放问题是单位成本和防守者覆盖面。TechCrunch 报道称，OpenAI 当时没有公布 GPT-6.2 Cyber 的价格；公司给出的 ExploitBench Plus 数据显示，模型完成该评测所用 token 数约为 GPT-6.3 Astra 的两倍。Daybreak 的精选准入也让人需要追问：关键基础设施和资源不足的团队能否及时获得同等防护，以及额外费用如何分配。微软 CEO Satya Nadella 同日批评前沿模型公司一边推动网络攻击能力、一边向企业出售防御服务；这是一项利益与市场结构上的公开批评，不能替代对模型能力的实测。

**判断：** GPT-6.2 Cyber 把前沿模型从“帮助写安全代码”推进到在严格授权范围内执行多步漏洞研究和补丁验证。OpenAI 的基准和系统卡提供了有价值的测试材料；其中部分外部评测由 Irregular 执行，但总体仍主要依赖发布方报告，准入有限且价格未公开。采用团队应先在隔离、可回滚的环境中，以自有授权靶场比较人工基线、误报、补丁回归、实际工时和总 token 成本；对外部目标的探测、利用或修补必须继续经过明确授权和人工审批。

**来源：**

- [OpenAI：GPT-6.2 Cyber 与 Daybreak（2026-12-21）](https://openai.com/index/introducing-gpt-6-2-cyber/)
- [OpenAI：GPT-6.2 Cyber 系统卡（2026-12-21）](https://deploymentsafety.openai.com/gpt-6-2-cyber)
- [TechCrunch：OpenAI 为网络安全专业人员调整模型限制（2026-12-21）](https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/)
