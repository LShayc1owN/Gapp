# Gapp

[English](README.md) · **简体中文**

Gapp Free 是一个免费开源的 Agent Skill，用于绘制和编辑静态 SVG 界面图标。当形状重叠、难以分辨时，Gapp 会在后方形状上挖出透明分隔缝，让背景透出来，也让各个部件保持清晰。

**目录**

[安装 Gapp](#安装-gapp) · [免费版功能](#gapp-free-能做什么) · [图标对比](#图标对比) · [Pro 动效示例](#gapp-pro-动效示例) · [提示词示例](#提示词示例) · [在 AI 聊天中使用](#在普通-ai-聊天中使用) · [许可证](#许可证)

## 我用 Gapp 给 WhiskyMac 画了什么

在做 [WhiskyMac](https://github.com/LShayc1owN/WhiskyMac) 这款本地优先的 macOS 剪贴板管理器时，我用 Gapp 画了柑橘系列、AI 建议的四种状态，还有 WhiskyMac 的酒杯图标。画出来是这个效果。

### 图标对比

| WhiskyMac 酒杯 | 柑橘系列 |
| :---: | :---: |
| [<img src="https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/whiskymac-weights.png" width="360" alt="酒杯图标在浅色和深色背景上的九档字重和四种显示尺寸">][whiskymac-weights]<br>**九档字重**<br>浅色与深色 · 16–32 pt | [<img src="https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/citrus-status.png" width="360" alt="开口柠檬切片、成对叶片和带叶切片的四种尺寸及深色菜单栏效果">][citrus-status]<br>**小尺寸对比**<br>16–24 pt · 深色菜单栏 |
| [<img src="https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/whiskymac-layers.png" width="360" alt="用不同颜色标出的酒杯与酒液、柠檬和香气三个分组">][whiskymac-layers]<br>**三个可编辑图层**<br>酒杯与酒液 · 柠檬 · 香气 | [<img src="https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/citrus-layers.png" width="360" alt="用不同颜色标出的果皮、果肉和叶片图层">][citrus-layers]<br>**图层颜色对照**<br>果皮 · 果肉 · 叶片 |

- **柑橘系列** · [整颗柠檬][lemon-fruit-svg] / [柠檬切片][lemon-slice-svg] / [开口柠檬切片][lemon-open-slice-svg] / [柑橘叶][citrus-leaf-svg] / [带叶柠檬切片][lemon-leaf-svg]
- **AI 建议** · [无建议][suggestion-empty-svg] / [单类建议][suggestion-single-svg] / [多类建议][suggestion-multiple-svg] / [加载中][suggestion-loading-svg]
- **WhiskyMac** · [酒杯图标][whiskymac-svg]

## Gapp Pro 动效示例

Gapp Pro 是 Gapp Free 的付费动效扩展，可为分层图标添加进度联动、加载循环和状态转场。 [在 Agensi 购买 Gapp Pro](https://www.agensi.io/skills/gapp-pro)

| WhiskyMac AI 建议加载动画 | 仿 Apple 风格的计时器 |
| :---: | :---: |
| ![外缘的小圆瓣绕气泡转动，气泡主体和尾部保持原位][loading-loop] | ![计时器从 100% 倒数到 0%，圆弧和指针同步变化][timer-loop] |
| 小圆瓣绕气泡转动，主体和尾部保持原位。 | 圆弧和指针共用一个进度值。指针经过顶部刻度时，透明镂空随它移动。 |
| [播放 MP4][loading-video] | [播放 MP4][timer-video] |

## Gapp Free 能做什么

- **绘制和重绘图标集**。简单控件用圆头线条，物件或强调状态可用实心剪影。沿用图标集的视觉粗细、圆角和留白，保持各个状态清晰可辨。
- **制作多字重变体**。可指定其中几档，也可生成完整九档。每档输出独立的可编辑 SVG，并保持对齐和图层命名一致。
- **默认分层制作**。新绘或重绘的图标都有命名图层，单部件图标也保留一层。可保留原有外观拆分现有 SVG，也可将各层导出为独立文件，按同一画布直接叠放。
- **导出 SVG 和 PNG**。默认交付可编辑的静态 SVG，使用透明画布和 24 × 24 网格。需求和项目都未指定颜色时，单色图标使用 `currentColor`。有可用渲染器时，也可按需导出透明背景的 PNG。
- **选择交付规范**。可选通用 SVG、Apple 自定义 SF Symbols，或按你提供的设计系统规范制作。选择 SF Symbols 时，交付符号模板 SVG 和 Xcode `.symbolset`。 [SF Symbols 制作指南](skills/gapp/references/sf-symbols.md)
- **按实际显示尺寸检查图标**。在浅色、深色和彩色背景下检查分隔缝消失、细节粘连、边缘裁切和视觉粗细不均等问题。默认检查 16、20 和 24 px。

### 图标字重

极细体 · 纤细体 · 细体 · 常规体 · 中黑体 · 中粗体 · 粗体 · 特黑体 · 黑体

需求和项目都未指定字重时，新图标默认使用常规体。重绘时沿用原图标的字重，除非另有要求。各档字重的起始线宽和分隔缝调整方法见[字重指南](skills/gapp/references/gapp-prompt.md#weight-variants)。

## 安装 Gapp

Gapp 遵循 [Agent Skills 规范](https://agentskills.io/specification)。在项目目录运行以下命令安装 Gapp Free，需要 Node.js 和 npm。将 `claude-code` 换成你所用 Agent 的 ID。

```sh
npx skills add LShayc1owN/Gapp --skill gapp -a claude-code
```

| Agent | Agent ID（`-a`） | 项目内手动安装路径 |
| --- | --- | --- |
| Codex | `codex` | `.agents/skills/gapp/` |
| Claude Code | `claude-code` | `.claude/skills/gapp/` |
| Cursor | `cursor` | `.agents/skills/gapp/` |
| GitHub Copilot | `github-copilot` | `.github/skills/gapp/` |
| Gemini CLI | `gemini-cli` | `.agents/skills/gapp/` |
| Google Antigravity | `antigravity` | `.agents/skills/gapp/` |
| OpenCode | `opencode` | `.opencode/skills/gapp/` |

手动安装时，将整个 [`skills/gapp`](skills/gapp/) 文件夹复制到表中的对应路径。其他支持 Agent Skills 的客户端及添加 `-g` 进行全局安装的方式见 [Skills CLI 文档](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)。

在对话中说「用 gapp 技能」，再附上图标需求或现有 SVG。Codex 也可以用 `$gapp`，Claude Code 可以用 `/gapp`。

## 提示词示例

**绘制图标**

> 用 gapp 技能画一整颗带两片叠放叶子的柠檬，叶形参考 `CitrusLeaf.svg`，输出为 24 × 24 的可编辑 SVG。

**制作自定义 SF Symbol**

> 用 gapp 技能按 Apple SF Symbols 规范画一颗柠檬，提供极细、常规和黑体三个插值母版，交付可变模板 SVG 和 Xcode Symbol Image Set。

**绘制多种字重**

> 用 gapp 技能把 `LemonLeaf.svg` 重绘成常规体、中粗体和黑体三个独立 SVG，让叶片和柠檬切片之间的透明分隔缝在 16 px 下依然可见。

**拆分图层**

> 用 gapp 技能把 `WhiskyMac.svg` 里的酒杯、柠檬切片和香气曲线分别导出为可编辑的 SVG。保留原画布和对齐，让三个文件能直接叠在一起。

**检查图标集**

> 用 gapp 技能在浅色和深色背景上检查四个 AI 建议图标在 16 px 下的效果，确认各状态能区分，并指出消失的分隔缝。

## 在普通 AI 聊天中使用

将 [Gapp 通用提示词](skills/gapp/references/gapp-prompt.md) 粘贴到聊天中，再附上你的图标需求或现有稿件。

## 许可证

Gapp Free 采用 [MIT 许可证](LICENSE)。[WhiskyMac 图标版权说明](examples/whiskymac/NOTICE.md)

[whiskymac-weights]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/whiskymac-weights.png
[whiskymac-layers]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/whiskymac-layers.png
[citrus-status]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/citrus-status.png
[citrus-layers]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/citrus-layers.png
[loading-loop]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/ai-suggestions-loading.gif
[loading-video]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/ai-suggestions-loading.mp4
[timer-loop]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/timer/timer.gif
[timer-video]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/timer/timer.mp4
[lemon-fruit-svg]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/citrus/LemonFruit.svg
[lemon-slice-svg]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/citrus/LemonSlice.svg
[lemon-open-slice-svg]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/citrus/LemonOpenSlice.svg
[citrus-leaf-svg]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/citrus/CitrusLeaf.svg
[lemon-leaf-svg]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/citrus/LemonLeaf.svg
[suggestion-empty-svg]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/ai-suggestions/AISuggestionEmpty.svg
[suggestion-single-svg]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/ai-suggestions/AISuggestionSingle.svg
[suggestion-multiple-svg]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/ai-suggestions/AISuggestionMultiple.svg
[suggestion-loading-svg]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/ai-suggestions/AISuggestionLoading.svg
[whiskymac-svg]: https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/WhiskyMac.svg
