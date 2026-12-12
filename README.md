# Gapp

**gap + app** · 用透明分隔缝画出层次清楚的 UI 图标。

An Agent Skill for drawing UI icons with transparent gaps that keep overlapping shapes readable.

## 中文

Gapp 可以绘制、重绘、分图层和检查界面图标。它让简单操作沿用圆头线条，让物件和强调状态用清晰的剪影，并在遮挡处挖出透底的分隔缝。可编辑的 SVG 支持按部件分组，便于单独选中、改色或制作动效。

### 安装与使用

在需要使用 Gapp 的项目中运行以下命令。此方式需要 Node.js 和 npm。

```sh
npx skills add LShayc1owN/Gapp --skill gapp -a codex
```

也可以下载本仓库，将整个 `skills/gapp` 文件夹复制到项目的 `.agents/skills/`，或复制到用户目录的 `~/.agents/skills/` 供多个项目使用。在 Codex 输入 `$gapp` 即可调用。

> 用 $gapp 画一个下载图标，保留圆头线条，输出 24 × 24 的可编辑 SVG。

> 用 $gapp 把这个叠放钥匙的 SVG 拆成前钥匙和后钥匙两个可编辑图层，保留原有外观和透明分隔缝。

在普通 AI 聊天中，复制[通用提示词](skills/gapp/references/gapp-prompt.md)，再附上你的图标需求或现有稿件。

## English

Gapp draws, redraws, layers, and reviews interface icons. It uses rounded strokes for simple controls, solid silhouettes where they improve recognition, and transparent cutouts to separate overlapping shapes. Its editable SVGs can group components for independent selection, recoloring, or animation.

### Install and use

Run the command above from your project directory. It requires Node.js and npm. For manual installation, copy the entire `skills/gapp` folder to the project's `.agents/skills/` or to `~/.agents/skills/` for use across projects. Invoke it in Codex with `$gapp`.

> Use $gapp to draw a download icon with rounded strokes and deliver an editable 24 × 24 SVG.

> Use $gapp to split this overlapping-keys SVG into editable front-key and rear-key layers. Preserve its appearance and transparent gap.

In a regular AI chat, paste the [standalone Gapp prompt](skills/gapp/references/gapp-prompt.md) with your brief or source icons.

## License · 许可

[MIT](LICENSE)
