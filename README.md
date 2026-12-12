# Gapp

**English** · [简体中文](README.zh-CN.md)

Gapp is an Agent Skill for drawing editable SVG icons for user interfaces. Where overlapping shapes would blend together, Gapp cuts a transparent gap into the rear shape so the background shows through and each part stays recognizable.

## What Gapp can do

- **Draw and redraw icon sets.** Use rounded strokes for simple controls and solid silhouettes for objects or emphasized states. Match the set's visual weight, corners, and spacing while keeping states distinct.
- **Create weight variants.** Request individual weights or the full nine-weight range. Each weight gets its own editable SVG with consistent alignment and layer names.
- **Separate editable layers.** Group components by name so you can select, recolor, or animate them independently. Split an existing SVG while preserving its appearance, or request separate layer files that stack on the same canvas.
- **Export SVG and PNG.** SVG is the editable source, with a transparent canvas and a 24 × 24 grid by default. Monochrome artwork uses `currentColor` unless the brief or project specifies a color. Gapp can also export transparent PNGs on request when a renderer is available.
- **Review icons at display size.** Check light, dark, and colored backgrounds for disappearing gaps, merged details, clipping, and uneven weight. The default review sizes are 16, 20, and 24 px.

### Icon weights

Ultralight · Thin · Light · Regular · Medium · Semibold · Bold · Heavy · Black

New icons default to Regular when the brief and project leave the weight unspecified. For redraws, Gapp follows the source icon's weight unless you request a change. Find starting stroke widths and adjustments for heavier and lighter variants in the [weight guide](skills/gapp/references/gapp-prompt.md#weight-variants).

## Get started in Codex

From your project directory, run the following command. It requires Node.js and npm.

```sh
npx skills add LShayc1owN/Gapp --skill gapp -a codex
```

To install manually, copy the entire [`skills/gapp`](skills/gapp/) folder into your project's `.agents/skills/` directory. To use it across projects, copy it into `~/.agents/skills/`.

Use `$gapp` in Codex with your icon brief or existing SVG.

## Example prompts

**Draw an icon**

> Use $gapp to draw a download icon with rounded strokes and export it as an editable 24 × 24 SVG.

**Draw several weights**

> Use $gapp to draw a document-with-badge icon in Regular, Semibold, and Black. Export a separate SVG per weight and keep the transparent gap visible at 16 px.

**Separate layers**

> Use $gapp to split this overlapping-keys SVG into editable front and rear key layers. Preserve the original appearance and transparent gap.

**Review an icon set**

> Use $gapp to review these icons at 16 px on light and dark backgrounds. Flag any gaps that disappear or details that merge.

## Use in a regular AI chat

Paste the [standalone Gapp prompt](skills/gapp/references/gapp-prompt.md) into the chat, then add your brief or existing icons.

## License

[MIT](LICENSE)
