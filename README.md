# Gapp

**English** · [简体中文](README.zh-CN.md)

Gapp is an Agent Skill for drawing editable SVG icons for user interfaces. Where overlapping shapes would blend together, Gapp cuts a transparent gap into the rear shape so the background shows through and each part stays recognizable.

## Gapp in WhiskyMac

I used Gapp while building [WhiskyMac](https://github.com/LShayc1owN/WhiskyMac), my local-first clipboard manager for macOS. Here’s how the citrus icons, four AI suggestion states, and WhiskyMac’s cocktail-glass symbol turned out.

![WhiskyMac’s five citrus icons, four AI suggestion states, and cocktail-glass symbol](https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@ee1a56194068f96bdd5e31efb0dbf0f81c375d38/examples/whiskymac/preview.png)

- **Citrus** · [Whole lemon](examples/whiskymac/citrus/LemonFruit.svg) / [Lemon slice](examples/whiskymac/citrus/LemonSlice.svg) / [Open slice](examples/whiskymac/citrus/LemonOpenSlice.svg) / [Citrus leaves](examples/whiskymac/citrus/CitrusLeaf.svg) / [Lemon with leaves](examples/whiskymac/citrus/LemonLeaf.svg)
- **AI Suggestions** · [Empty](examples/whiskymac/ai-suggestions/AISuggestionEmpty.svg) / [Single category](examples/whiskymac/ai-suggestions/AISuggestionSingle.svg) / [Multiple categories](examples/whiskymac/ai-suggestions/AISuggestionMultiple.svg) / [Loading](examples/whiskymac/ai-suggestions/AISuggestionLoading.svg)
- **WhiskyMac** · [Cocktail glass](examples/whiskymac/WhiskyMac.svg)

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

> Use $gapp to draw a whole lemon with two overlapping leaves. Match the leaf shapes in `CitrusLeaf.svg` and export an editable 24 × 24 SVG.

**Draw several weights**

> Use $gapp to redraw `LemonLeaf.svg` in Regular, Semibold, and Black. Export a separate SVG per weight and keep the gaps between the leaves and the slice visible at 16 px.

**Separate layers**

> Use $gapp to export the glass, lemon slice, and aroma curves in `WhiskyMac.svg` as separate editable SVGs. Keep the original canvas and alignment so the files stack together.

**Review an icon set**

> Use $gapp to review all four AI Suggestions icons at 16 px on light and dark backgrounds. Check that each state stays distinct and flag any gaps that disappear.

## Use in a regular AI chat

Paste the [standalone Gapp prompt](skills/gapp/references/gapp-prompt.md) into the chat, then add your brief or existing icons.

## License

Gapp is licensed under [MIT](LICENSE). [WhiskyMac artwork credits](examples/whiskymac/NOTICE.md)
