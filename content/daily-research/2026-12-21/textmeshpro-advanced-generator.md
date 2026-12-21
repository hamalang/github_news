# TextMesh Pro 高级文本生成器：改善双向排版，但还不是可直接替换的默认项

**原文时间：** 2026-12-21 19:51 UTC · **来源：** [Unity 官方公告](https://discussions.unity.com/t/advanced-text-generator-in-textmesh-pro/1744544)

![TextMesh Pro 高级文本生成器将 Unicode 字符整理为正确的复杂字形与双向文本](assets/article-images/news-textmeshpro-atg.svg)

Unity 6.7 把 Advanced Text Generator（ATG）带进 TextMesh Pro（TMP），将阿拉伯语、印地语、泰语等复杂文字塑形、从右到左与混合方向排版，以及彩色 emoji 序列接入原有 TMP 工作流。底层引擎用 HarfBuzz 做字形塑形、ICU 处理 Unicode、FreeType 渲染字体。它不是全新文本系统：Unity Editor 自 6.3 使用这套引擎，UI Toolkit 自 6.5 将它作为默认运行时文本引擎；这次主要是把它开放给 TMP。

## 适合先试用的内容

传统 TMP 的“从右到左”选项会反转字符顺序，却没有完整的双向文本重排。ATG 能在同一句阿拉伯语或希伯来语中正确处理拉丁字符与数字，并支持复杂脚本中多个码位组成的字形。它也可呈现肤色、家庭等彩色 emoji 序列，并自动应用字体提供的 OpenType 特性。

Unity 的 Unity 7.0 TMP 文档把 ATG 标为实验功能，明确表示尚未准备好用于生产。若只需局部多语言标签，可在单个 TMP 组件上启用；若项目文本普遍需要这些特性，才考虑项目设置中的全局开关。全局设置会覆盖组件开关，文档建议只给需要复杂塑形的对象启用，以限制潜在性能影响。

## 迁移前先盘点 TMP 功能缺口

ATG 不是旧生成器的全功能超集。官方功能表目前列出的主要差异包括：

- **ATG 新增：** 完整双向文本、复杂脚本塑形、彩色 emoji 序列和字体全部 OpenType 特性。
- **ATG 暂缺：** 静态字体资源、字体资产表格手工编辑、按组件选择 OpenType 特性、TMP 中的现代韩文断行、文字渐变与 Color Preset、Horizontal Scale、Geometry Center 对齐，以及 Truncate、Masking、Page、Linked 等溢出模式。
- **需要单独验证：** 某些 Override Tags、Horizontal/Vertical Mapping 和 Line Offset 功能尚未测试；Auto Size 只在最小与最大字号间调字号，不沿用旧生成器的宽度和行数缩放行为。

Rich Text 也有差异。官方表列出若干 ATG 不支持的标签，包括 `<gradient>`、`<link>`、`<material>`、`<page>`、`<scale>`、`<width>`、`<zwj>` 和 `<zwsp>`。TMP Input Field 组件仍在支持清单中，但 Input Field 的 Rich Text 功能不支持。若 UI 样式、聊天或表情串依赖这些能力，不能只用 Arabic demo 通过来判断迁移完成。

## 分阶段启用与验收

先把静态 Font Asset 迁移为动态字体资源。ATG 不支持静态资源；按项目打包约束配置动态字体子集和 fallback fonts，并核对字体许可证与缺字回退。然后只在需要的 TMP 组件启用 ATG，覆盖阿拉伯语夹英文、希伯来语夹数字、印地语合字、泰语组合符、家庭/肤色 emoji 和空字形回退。

除视觉截图外，检查每个字符串的逻辑顺序、光标与选择区、换行和截断、字体回退、富文本输入和自动字号。逐项审计项目使用的 TMP 标签、材质、渐变、输入框及溢出策略，再决定是否扩大范围。实验功能未来可能变化，升级 Unity 或 uGUI/TMP 包后应重跑这组验收，而不是沿用上次结果。

**判断：** 面向 RTL、混合方向文字或复杂脚本的 Unity 6.7 项目，ATG 解决了旧 TMP 的真实能力缺口，适合在动态字体和小范围组件上试用。它目前仍是实验功能，并且有明确的旧功能缺口；把它当作“一键修复所有国际化文本”的生产迁移方案还太早。

**官方资料：**

- [Unity Advanced Text Generator 公告](https://discussions.unity.com/t/advanced-text-generator-in-textmesh-pro/1744544)
- [Unity 7.0 Advanced Text Generator 手册](https://docs.unity3d.com/Packages/com.unity.ugui@7.0/manual/TextMeshPro/AdvancedTextGenerator.html)
- [TMP 文本生成器功能对照表](https://docs.unity3d.com/Packages/com.unity.ugui@7.0/manual/TextMeshPro/AdvancedTextGeneratorFeatures.html)
- [启用 ATG 的操作步骤](https://docs.unity3d.com/Packages/com.unity.ugui@7.0/manual/TextMeshPro/AdvancedTextGeneratorEnable.html)
- [静态 Font Asset 迁移指南](https://docs.unity3d.com/Packages/com.unity.ugui@7.0/manual/TextMeshPro/FontAssetsMigration.html)
