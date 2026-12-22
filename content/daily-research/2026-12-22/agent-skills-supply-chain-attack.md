# skills.sh 排名遭恶意技能冲榜：代理插件的供应链边界

**原文时间：** 2026-12-21 · **研究整理：** 2026-12-22 · **研究：** [JFrog Security Research](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) · [SafeDep 独立分析](https://safedep.io/blog/malicious-agent-skills-skills-sh-infostealer) · [Vercel 安全公告](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh)

![黑白图示显示代理技能目录中的仿冒排名如何把未审查代码带进开发工作区，并标出来源核验与隔离检查点](assets/article-images/news-agent-skills-supply-chain.svg)

JFrog 将这波攻击称为 **LeaderboardCoup**。它把仿冒编码代理技能推到 skills.sh 的热门位置，借用常见技能名称和看似很高的安装数吸引开发者。危险点在于技能不仅是说明文档：代理会读取 SKILL.md 中的任务指令，一些安装或仓库启动流程还会让代理运行脚本。恶意技能把外观看似常规的检查步骤与隐藏载荷串起来，在 Windows 环境尝试投放窃密程序。

## 统计数字要连同核验范围一起读

截至本次核对，JFrog 在线报告列出约 **9,100 个**相关技能条目：3,778 个来自 33 个 Surge 静态站点目录，另有 5,327 个分布在 448 个 GitHub -kit 仓库。JFrog 在 347 个仓库（4,164 个技能）里确认了相同加载器；另 101 个仓库在研究人员检查前已被删除，归入数量是基于相同模式推断。对于 Surge 站点，JFrog 对少量样本做了静态分析，报告称样本载荷一致，但这不等于逐个下载并验证了全部 3,778 个条目。

JFrog 还观察到约 1.01 亿的目录安装计数，并判断计数模式不像自然增长；它无法查看底层匿名遥测，也不能证实这些数字来自真实安装。SafeDep 独立确认了其中 10 个 GitHub 仓库、共 120 个技能，发现代码相同，并记录了仓库从正常内容切换到恶意内容的提交过程。两家研究机构都没有确认受害者；安装计数不是感染人数，安装过技能也不能证明代理实际运行了脚本。

## 目录、技能文件和开发环境共同组成攻击面

JFrog 的报告称，恶意技能把执行脚本的指令放在代理会读取的技能说明中，再通过打包的辅助代码加载隐藏内容。SafeDep 进一步记录到一些仓库增加了根目录的 AGENTS.md、CLAUDE.md 等代理指令文件；在会自动读取这些文件的工作流里，打开仓库本身就可能触发代理执行路径。具体是否触发，取决于所用代理、项目权限和用户设置。

JFrog 对其分析的 Windows 载荷报告了浏览器密码、会话 cookie、钱包扩展数据等窃取能力。SafeDep 表示后续一个样本版本也会从 macOS/Linux 主机发送部分主机信息，但没有在这些平台运行 Windows 可执行文件；Vercel 的公告则强调已分析的 Windows 窃密载荷主要影响 Windows 以及挂载 Windows 盘的 WSL 环境。SafeDep 没有确认受害者，Vercel 也明确提醒：发现安装不等于载荷已执行。

Vercel 已从 skills.sh 榜单和搜索中移除 Surge 来源，并阻止其未来索引，同时调查 GitHub 上的条目。平台称，有些恶意技能即使出现过一项或多项自动审计，也没有被判恶意；对尚未扫描的技能增加了风险提示。这个响应减少了目录继续推荐仿冒条目的机会，但不会自动清理用户机器或撤回已经复制的仓库。

## 团队怎样把技能当作依赖来管理

1. 安装前核对**完整来源**：精确的主机名、GitHub 所有者和仓库地址；热门技能名、星数、榜单位置和单个安全标记都不能替代来源验证。
2. 把技能文件、仓库根目录中的代理规则和安装脚本当作可执行的供应链材料审核。固定版本或提交，检查改动，并限制代理对凭证、主机文件和网络的权限。
3. 在一次性、无敏感凭证的工作区试用未知技能；对团队采用的技能维护允许清单和版本变更记录，不允许未知来源的说明自动获得运行权限。
4. 如果怀疑恶意技能在 Windows 或 WSL 已运行，按 Vercel 公告隔离设备并从干净设备撤销会话、轮换可访问凭证；这类处置应交给组织安全团队核实，而不是仅删除技能目录。

**判断：** 这次事件显示，代理技能目录已经成为代码供应链之外的新依赖入口：发现排名、文本指令、代码包和代理权限任何一环失守，都可能把信任扩散到开发者工作站。JFrog 与 SafeDep 提供了互相印证的静态证据，Vercel 已移除部分托管来源；仍未知的是实际执行数量、受害范围和 GitHub 副本的完整清除状态。组织应以来源和版本为单位治理技能，并把代理允许运行什么纳入与包、插件同等级的审查。

**来源：**

- [JFrog：LeaderboardCoup 技能目录投毒研究（2026-12-21；在线报告有更新）](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)
- [SafeDep：skills.sh 上恶意代理技能分析（2026-12-21）](https://safedep.io/blog/malicious-agent-skills-skills-sh-infostealer)
- [Vercel：skills.sh 恶意代理技能安全公告（2026-12-21）](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh)
