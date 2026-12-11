# Gapp

**gap + app** · 用透明分隔缝画出层次清楚的 UI 图标。

An Agent Skill for drawing UI icons with transparent gaps that keep overlapping shapes readable.

## 中文

Gapp 可以绘制、重绘和检查界面图标。它让简单操作沿用圆头线条，让物件和强调状态用清晰的剪影，并在遮挡处挖出透底的分隔缝。默认输出可编辑的 SVG。

### 安装与使用

在需要使用 Gapp 的项目中运行以下命令。此方式需要 Node.js 和 npm。

```sh
npx skills add LShayc1owN/Gapp --skill gapp -a codex
```

也可以下载本仓库，将整个 `skills/gapp` 文件夹复制到项目的 `.agents/skills/`，或复制到用户目录的 `~/.agents/skills/` 供多个项目使用。在 Codex 输入 `$gapp` 即可调用。

> 用 $gapp 画一个下载图标，保留圆头线条，输出 24 × 24 的可编辑 SVG。

> 用 $gapp 重绘这组图标。保留原来的用途与选中状态，让叠放的两把钥匙在 16 px 下也能看出前后关系。

在普通 AI 聊天中，复制[通用提示词](skills/gapp/references/gapp-prompt.md)，再附上你的图标需求或现有稿件。

## English

Gapp draws, redraws, and reviews interface icons. It uses rounded strokes for simple controls, solid silhouettes where they improve recognition, and transparent cutouts to separate overlapping shapes. The default output is editable SVG.

### Install and use

Run the command above from your project directory. It requires Node.js and npm. For manual installation, copy the entire `skills/gapp` folder to the project's `.agents/skills/` or to `~/.agents/skills/` for use across projects. Invoke it in Codex with `$gapp`.

> Use $gapp to draw a download icon with rounded strokes and deliver an editable 24 × 24 SVG.

> Use $gapp to redraw this icon set. Keep the original meanings and selected states, and make two overlapping keys read as separate shapes at 16 px.

In a regular AI chat, paste the [standalone Gapp prompt](skills/gapp/references/gapp-prompt.md) with your brief or source icons.

## License · 许可

[MIT](LICENSE)
