---
repo: ihou/DiffCode
name: DiffCode
category: tools
source_url: https://github.com/ihou/DiffCode
docs_url: https://github.com/ihou/DiffCode#readme
language: Rust
stars: 294
forks: 37
license: GPL-3.0
last_pushed: 2026-12-17T09:28:45Z
quick_summary: 面向代码审查和精确提交的轻量原生 Git diff 客户端，支持本地、SSH 远程仓库和编码代理终端。
---

# DiffCode：把代码审查和精确提交单独做好

![DiffCode 的代码 diff 审查界面](assets/article-images/diffcode.png)

*图片：DiffCode 官方仓库截图（[查看原图](https://github.com/ihou/DiffCode/blob/main/docs/images/hero.png)）。*

## 项目定位

DiffCode 是一个面向 Git 工作树的原生桌面应用。它保留 IDE 中最常用的审查部分：并排或统一 diff、文件树、历史、分支图、终端和提交；不要求先建立语言服务器索引，也不把代码补全、构建系统和插件市场一起装进来。项目 README 将它定位为“没有 IDE 的 IDE 级 Git diff”，重点是看清楚改动并只提交确实审核过的内容。

截至 2026-12-17 的研究快照，仓库约有 294 Stars、37 Forks，最新 release 为当天发布的 v0.40.0。项目仍在快速迭代，Stars 只能说明关注度，不能代替在自己的仓库、平台和 Git 工作流中验证。

## 快速开始

### 下载安装版

macOS 14 Sonoma 或更高版本可以下载已签名和公证的安装包。Apple Silicon 使用默认包，Intel Mac 使用单独的 Intel 包：

    https://github.com/ihou/DiffCode/releases/latest/download/DiffCode.pkg
    https://github.com/ihou/DiffCode/releases/latest/download/DiffCode-Intel.pkg

安装后，可以把项目加入 DiffCode 的列表，也可以在仓库目录执行命令行入口。macOS 的 dif 用于把一个或多个仓库加入项目列表：

    sudo ln -sf /Applications/DiffCode.app/Contents/Resources/dif /usr/local/bin/dif
    cd ~/work/app
    dif
    dif ~/work/app ~/work/lib

Windows 10 1809（64 位）或 Windows 11 使用安装程序，系统没有管理员权限也可以按当前用户安装：

    https://github.com/ihou/DiffCode/releases/latest/download/DiffCode-Setup-x64.exe

Windows 还提供免安装 zip；需要先安装 Git for Windows。安装器可以把 DiffCode 加入 PATH，并提供文件夹右键菜单。

Linux 下载对应架构的压缩包。以 x86_64 为例：

    curl -LO https://github.com/ihou/DiffCode/releases/latest/download/DiffCode-linux-x86_64.tar.gz
    tar -xzf DiffCode-linux-x86_64.tar.gz
    DiffCode/install.sh

安装脚本只写入当前用户的 ~/.local/bin 和应用菜单，不需要 root。Linux 需要 GTK 3、glibc 2.35 或更高版本和 Git；Ubuntu 22.04、Debian 12、Fedora 36 及更新版本属于 README 描述的适用范围。Arm64 机器下载 DiffCode-linux-aarch64.tar.gz。

### 从源码构建

源码构建主要面向 macOS；仓库提供的构建脚本会生成应用并安装到 /Applications：

    git clone https://github.com/ihou/DiffCode.git
    cd DiffCode
    Scripts/build-app.sh --install

需要 Xcode 或 Command Line Tools、Swift 工具链和 Git。Windows/Linux 版本位于 windows/，README 要求 Rust 1.85 或更高版本；Linux 还需要 pkg-config 和 GTK 3 开发头文件。源码构建的 macOS 包是本机 ad hoc 签名，不会像发行版一样自动检查更新。

## 使用方式

### 1. 审核工作树和代理改动

打开一个仓库后，Changes 面板会列出新增、删除和修改文件。DiffCode 的刷新、diff 和搜索属于只读操作，不会创建 index.lock，因此可以和 IDE、终端或编码代理同时打开。并排视图用颜色、词级高亮和变更概览定位修改；F7/Shift-F7 在变更之间跳转，Option-Command-V 切换统一视图。

内置终端可以运行 Claude Code、Codex 或其他 CLI 代理。代理写文件时，DiffCode 会重新读取工作树并更新 diff；审查者可以直接修改工作树一侧、回滚某个 hunk，或只保留想提交的行。大文件 diff、忽略空白、文件内查找和多种语言语法高亮适合快速检查生成代码。

### 2. 只提交已审核的部分

默认提交模式允许勾选文件，再写提交消息并提交；也可以取消单个 hunk，或选择行后执行“Exclude Selected Lines from Commit”。剩余改动继续留在工作树。若团队习惯使用 Git index，可以在设置中把 Commit takes 切换为 Staging area：勾选文件、hunk 或选定行会执行对应的 git add/取消暂存，Commit 只使用当前 index。每一步都支持撤销。

提交前可以查看分支相对 upstream 的 ahead/behind 状态。应用提供 Pull、Push、Amend、Undo、Commit and Push，并照常运行 Git hooks。分支图支持 checkout、创建、合并、rebase、重命名、推送和删除；冲突界面提供 Keep HEAD、Take Incoming 和 Both。交互式 rebase 和 submodule 操作仍可在终端用原生 Git 完成。

### 3. 管理多个项目和远程仓库

可以拖入多个目录，或执行 dif ~/work/app ~/work/lib。一个父目录内的多个仓库会以项目组显示，能够统一查看和分别提交。Search Everywhere、Go to File 和 Find in Files 跨项目搜索，后者使用 git grep。

远程工作树可以通过 SSH 加入，例如 me@server:/srv/app。DiffCode 使用用户自己的 ssh、密钥、agent 和 ~/.ssh/config，在远端执行 Git；远程仓库同样支持查看 diff、文件树、历史、分支、提交、pull、push 和终端。远程编辑保存前会检查文件是否被其他进程修改，避免静默覆盖。

### 4. Markdown 和代理审查配合

Markdown 文件可以在源代码、渲染页面和分栏模式之间切换，支持任务清单、表格、代码块、TeX 数学公式和 Mermaid 图。代理修改 README 时，可以同时在 diff 中看源文件变化，再切到渲染页面检查阅读效果。Option-Command-T 可把当前文件路径和选中行范围输入终端，便于把精确上下文交给代理。

提交消息旁的按钮可以调用本机已有的命令行工具生成消息，例如 claude -p、codex exec -、gemini 或 llm；Review with … 可以在终端中让同一工具审查提交。DiffCode 本身不保存模型密钥，也不把代码发送到自己的服务。

## 架构与技术路线

项目把 Git 作为底层数据源，不运行常驻索引服务或语言服务器。README 描述的核心调用包括 git diff --no-index --diff-algorithm=histogram、git grep 和 git ls-files。macOS 客户端使用 Swift/AppKit，Windows 版本使用 Rust/Win32，Linux 通过 GTK 运行；发布包还包含终端组件。diff 内容会被分块栅格化后交给原生图层滚动，终端复用缓冲区并限制洪泛输出，官方报告的典型内存占用约为 30–50 MB，具体取决于仓库和使用场景。

这条路线的好处是启动快、与任意语言仓库兼容、不会为了看 diff 等待索引；代价是它不会提供 IDE 级代码补全、语义重构或语言诊断。它是 Git 审查界面和轻量编辑器，不是完整开发环境。

## 适用场景

- 审核 Claude Code、Codex 等代理生成的工作树，逐 hunk 选择真正要提交的内容。
- 在大型仓库中快速看差异、历史和分支，而不启动完整 IDE。
- 需要 SSH 审查远端服务器代码，且希望沿用自己的 Git 和 SSH 凭据。
- 用渲染 Markdown 检查 README、文档和生成内容的最终阅读效果。
- 对多个小仓库做日常提交、回滚和分支管理。

如果主要工作是代码补全、语言级重构、调试器和构建配置，DiffCode 需要和现有 IDE 配合；若团队流程依赖交互式 rebase、submodule 或复杂发布脚本，也应保留命令行 Git。

## 限制与风险

1. 发行版跨平台但平台细节不同：macOS 需要 14+，Windows 版本是 64 位，Linux 需要 GTK 3 和较新的 glibc。下载前要核对架构和系统版本。
2. Windows 安装程序没有代码签名，SmartScreen 可能显示警告；官方 release 提供 SHA256SUMS，应从 release 页面核对下载文件。
3. 内置终端运行登录 shell，使用者和代理拥有当前账户的权限。它不会自动沙箱化命令、Git hooks、SSH 连接或模型 CLI。
4. 远程仓库操作依赖自己的 SSH 配置和远端 Git 环境。网络、权限、文件锁和远端并发修改仍需按服务器规则处理。
5. 项目迭代很快，快捷键、发行包和默认设置可能改变。正式采用应固定 release 版本，在代表性仓库验证提交、回滚、冲突和远端操作。
6. GPL-3.0 适用于 DiffCode 代码；若分发修改版，需要阅读许可证和项目关于名称、图标及第三方组件的说明。

本次研究核对了官方 README 和 release 元数据，没有安装或执行 DiffCode。

## 趋势判断

DiffCode 的路线对应一个正在增长的需求：代码由代理和团队成员持续产生，开发者需要一个低成本的“变更审查层”来确认事实、拆分提交和追溯责任。它把代理终端放进 Git diff 旁边，并提供按 hunk 或按行提交，说明工具设计正在从“帮我写代码”延伸到“帮我控制写入仓库的边界”。后续评估应观察 Windows/Linux 的稳定性、远程仓库体验、与更多代理 CLI 的整合，以及在大仓库和冲突场景中的性能，而不是只看 Stars 增长。

## 官方来源

- [GitHub 仓库与 README](https://github.com/ihou/DiffCode)
- [最新 release 与校验文件](https://github.com/ihou/DiffCode/releases/latest)
- [用户指南（简体中文）](https://github.com/ihou/DiffCode/blob/main/docs/GUIDE.zh-CN.md)
- [Windows/Linux 移植说明](https://github.com/ihou/DiffCode/blob/main/windows/PORTING.md)
- [项目网站](https://ihou.github.io/DiffCode/)
- [GPL-3.0 许可证](https://github.com/ihou/DiffCode/blob/main/LICENSE)
