# Unity 为 Windows 玩家构建加入 Zstandard 压缩

**原文时间：** 2026-12-21 13:56 UTC · **来源：** [Unity Target Platforms 官方论坛](https://discussions.unity.com/t/introducing-zstandard-compression-for-windows-players/1744522)

![Unity 7 Beta 的 Zstandard 路径把资源块压缩到更小的 Windows 玩家构建](assets/article-images/news-zstandard-windows.svg)

Unity 在 Unity 7 Beta 中为 Windows Standalone 玩家构建加入 Zstandard（Zstd）压缩。官方从 `7000.0.0b4` 起开放这一选项；发布帖同时提到可用于内容目录的 C# 构建流程，以及 Entities 项目的自动选择。Addressables 支持仍在开发中，官方说会在新年之后再公布进展。它面向发布包体与资源分发，不是一个新的渲染或运行时资产格式，也不代表其他平台已经支持。

## 可用范围要先核对

Unity 7000.0 的脚本 API 将 `BuildOptions.CompressWithZstd` 标为 Windows Standalone 玩家构建选项。切换前应确认实际构建目标是 Windows；已有 macOS、Linux 或主机平台构建不能假定会接受相同压缩类型。该功能处在 Beta 版本，团队还要把项目所用 Unity 小版本、构建配置和下游补丁工具写进兼容性记录。

发布帖还说，内容目录可通过 C# 选用 Zstd。Unity 的 API 提供 `BuildPipeline.SupportsCompression` 做目标支持检查，也提供 `BuildCompression.FromCompressionType` 把压缩类型转换成内容构建配置。示意的前置检查如下；`compression` 还需要传入项目现有的内容目录构建参数：

```csharp
var target = BuildTarget.StandaloneWindows64;
var type = CompressionType.Zstd;

if (!BuildPipeline.SupportsCompression(target, type))
    throw new NotSupportedException($"{type} is not supported for {target}");

var compression = BuildCompression.FromCompressionType(type);
```

若项目通过 Addressables、Entities 或自定义内容构建链发布数据，不要只看玩家 exe 的 Build Settings；分别确认包版本、构建目标、运行时读取路径和补丁分发器是否兼容。Unity 发布帖对内容目录的支持表述不能替代这些项目级验证。

## 官方性能数字是起点，不是预算承诺

Unity 报告称，其“典型项目”构建内容相较 LZ4 缩小 15%–30%，构建时间略有增加。相较 LZ4HC，Unity 将结果称为全面改善：构建明显更快、产物更小，运行时加载没有额外代价。公告没有给出足以代表任意游戏的外部可复现测试集，因此这些结果应视为厂商基准，而非上线后的保证。Unity 7000.0 的 `CompressionType.Zstd` 文档也说明它比 LZMA 生成更大的压缩文件，但可从归档中较快读取单个资产，并比 LZMA 占用更少内存；这不是“压得比所有算法都小”的通用结论。

压缩效果取决于资源类型、块大小、冷/热缓存、磁盘、CPU、引擎版本及加载方式。总包体更小也不必然意味着玩家首次启动更快：如果运行时解压、磁盘寻道、着色器编译或联网校验才是瓶颈，压缩算法的收益可能很有限。Microsoft 的 DirectStorage 1.4 提供 Zstd 的 CPU/GPU 解压路径；Unity 只说其压缩格式获 DirectStorage 原生支持，没有承诺启用 Unity 选项就自动接入那条 GPU 路径，因此应分别 profile。

## 在自家构建中做 A/B

使用同一提交、相同场景和相同构建配置分别产出 LZ4、LZ4HC 与 Zstd 版本。记录构建产物大小、完整构建耗时、冷启动到可交互时间、场景和资源加载的中位数与 P95、进程 CPU/内存、磁盘吞吐，以及增量补丁大小。测试机固定 Windows 版本、存储设备、图形驱动和电源策略，每种配置重复多次，并单列首轮冷缓存数据。

至少覆盖游戏启动、最大场景切换、常见资源流送和更新补丁这几类路径。若构建大小下降但加载 P95 或补丁膨胀，先定位是哪类 bundle/目录发生变化；不要只比较压缩率或一条微基准。对上线风险敏感的项目，可先在内部 Windows 测试构建启用并保留快速切回 LZ4 的构建配置。

**判断：** 对下载体积或玩家更新流量敏感的 Windows 项目，Zstd 值得进入 beta 兼容性测试；对多平台项目，或当前瓶颈在磁盘/网络以外的团队，应先测量再迁移。可核验的一手结论是 Unity 7 Beta 提供了 Windows 专用 Zstd 路径；具体收益仍由项目内容和目标机器决定。

**官方资料：**

- [Unity Zstandard Windows Player 公告](https://discussions.unity.com/t/introducing-zstandard-compression-for-windows-players/1744522)
- [BuildOptions.CompressWithZstd API](https://docs.unity.com/ja-jp/engine/7000.0/script-reference/unityeditor/buildoptions/compresswithzstd)
- [CompressionType.Zstd API](https://docs.unity.com/en-us/engine/7000.0/script-reference/unityengine/compressiontype/zstd)
- [BuildPipeline.SupportsCompression API](https://docs.unity.com/en-us/engine/7000.0/script-reference/unityeditor/buildpipeline/supportscompression)
- [BuildCompression.FromCompressionType API](https://docs.unity.com/en-us/engine/7000.0/script-reference/unityengine/buildcompression/fromcompressiontype)
- [Microsoft DirectStorage 1.4 对 Zstd 的支持](https://devblogs.microsoft.com/directx/directstorage-1-4-release-adds-support-for-zstandard/)
