# Gapp

[English](README.md) · **简体中文**

Gapp 是一个用于绘制可编辑 SVG 界面图标的 Agent Skill。当形状重叠、难以分辨时，Gapp 会在后方形状上挖出透明分隔缝，让背景透出来，也让各个部件保持清晰。

## 我用 Gapp 给 WhiskyMac 画了什么

在做 [WhiskyMac](https://github.com/LShayc1owN/WhiskyMac) 这款本地优先的 macOS 剪贴板管理器时，我用 Gapp 画了柑橘系列、AI 建议的四种状态，还有 WhiskyMac 的酒杯图标。画出来是这个效果。

![WhiskyMac 的五款柑橘图标、四款 AI 建议状态图标和酒杯图标](https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@ee1a56194068f96bdd5e31efb0dbf0f81c375d38/examples/whiskymac/preview.png)

- **柑橘系列** · [整颗柠檬](examples/whiskymac/citrus/LemonFruit.svg) / [柠檬切片](examples/whiskymac/citrus/LemonSlice.svg) / [开口柠檬切片](examples/whiskymac/citrus/LemonOpenSlice.svg) / [柑橘叶](examples/whiskymac/citrus/CitrusLeaf.svg) / [带叶柠檬切片](examples/whiskymac/citrus/LemonLeaf.svg)
- **AI 建议** · [无建议](examples/whiskymac/ai-suggestions/AISuggestionEmpty.svg) / [单类建议](examples/whiskymac/ai-suggestions/AISuggestionSingle.svg) / [多类建议](examples/whiskymac/ai-suggestions/AISuggestionMultiple.svg) / [加载中](examples/whiskymac/ai-suggestions/AISuggestionLoading.svg)
- **WhiskyMac** · [酒杯图标](examples/whiskymac/WhiskyMac.svg)

## Gapp 能做什么

- **绘制和重绘图标集**。简单控件用圆头线条，物件或强调状态可用实心剪影。沿用图标集的视觉粗细、圆角和留白，保持各个状态清晰可辨。
- **制作多字重变体**。可指定其中几档，也可生成完整九档。每档输出独立的可编辑 SVG，并保持对齐和图层命名一致。
- **拆分可编辑图层**。将部件放入命名分组，方便单独选中、改色或制作动效。可保留原有外观拆分现有 SVG，也可将各层导出为独立文件，按同一画布直接叠放。
- **导出 SVG 和 PNG**。默认交付可编辑的 SVG，使用透明画布和 24 × 24 网格。需求和项目都未指定颜色时，单色图标使用 `currentColor`。有可用渲染器时，也可按需导出透明背景的 PNG。
- **按实际显示尺寸检查图标**。在浅色、深色和彩色背景下检查分隔缝消失、细节粘连、边缘裁切和视觉粗细不均等问题。默认检查 16、20 和 24 px。

### 图标字重

极细体 · 纤细体 · 细体 · 常规体 · 中黑体 · 中粗体 · 粗体 · 特黑体 · 黑体

需求和项目都未指定字重时，新图标默认使用常规体。重绘时沿用原图标的字重，除非另有要求。各档字重的起始线宽和分隔缝调整方法见[字重指南](skills/gapp/references/gapp-prompt.md#weight-variants)。

## 在 Codex 中使用

在项目目录运行以下命令，需要 Node.js 和 npm。

```sh
npx skills add LShayc1owN/Gapp --skill gapp -a codex
```

手动安装时，将整个 [`skills/gapp`](skills/gapp/) 文件夹复制到项目的 `.agents/skills/` 目录。如果希望在多个项目中使用，可以复制到用户目录的 `~/.agents/skills/`。

在 Codex 中输入 `$gapp`，再附上图标需求或现有 SVG。

## 提示词示例

**绘制图标**

> 用 $gapp 画一整颗带两片叠放叶子的柠檬，叶形参考 `CitrusLeaf.svg`，输出为 24 × 24 的可编辑 SVG。

**绘制多种字重**

> 用 $gapp 把 `LemonLeaf.svg` 重绘成常规体、中粗体和黑体三个独立 SVG，让叶片和柠檬切片之间的透明分隔缝在 16 px 下依然可见。

**拆分图层**

> 用 $gapp 把 `WhiskyMac.svg` 里的酒杯、柠檬切片和香气曲线分别导出为可编辑的 SVG。保留原画布和对齐，让三个文件能直接叠在一起。

**检查图标集**

> 用 $gapp 在浅色和深色背景上检查四个 AI 建议图标在 16 px 下的效果，确认各状态能区分，并指出消失的分隔缝。

## 在普通 AI 聊天中使用

将 [Gapp 通用提示词](skills/gapp/references/gapp-prompt.md) 粘贴到聊天中，再附上你的图标需求或现有稿件。

## 许可证

Gapp 采用 [MIT 许可证](LICENSE)。[WhiskyMac 图标版权说明](examples/whiskymac/NOTICE.md)
