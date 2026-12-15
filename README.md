# Gapp

**English** · [简体中文](README.zh-CN.md)

Gapp Free is a free, open-source Agent Skill for drawing and editing static UI icons in SVG. Where overlapping shapes would blend together, Gapp cuts a transparent gap into the rear shape so the background shows through and each part stays recognizable.

**Contents**

[Install Gapp](#install-gapp) · [Free features](#what-gapp-free-can-do) · [Icon gallery](#icon-comparisons) · [Pro motion demos](#gapp-pro-motion-demos) · [Example prompts](#example-prompts) · [Use in AI chat](#use-in-a-regular-ai-chat) · [License](#license)

## Gapp in WhiskyMac

I used Gapp while building [WhiskyMac](https://github.com/LShayc1owN/WhiskyMac), my local-first clipboard manager for macOS. Here’s how the citrus icons, four AI suggestion states, and WhiskyMac’s cocktail-glass symbol turned out.

### Icon comparisons

| WhiskyMac cocktail glass | Citrus symbols |
| :---: | :---: |
| [<img src="https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/whiskymac-weights.png" width="360" alt="Cocktail-glass icon in nine weights and four display sizes on light and dark backgrounds">][whiskymac-weights]<br>**Nine optical weights**<br>Light and dark · 16–32 pt | [<img src="https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/citrus-status.png" width="360" alt="Open lemon slice, paired leaves, and slice with leaves at four sizes and in a dark menu bar">][citrus-status]<br>**Small-size comparisons**<br>16–24 pt · Dark menu bar |
| [<img src="https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/whiskymac-layers.png" width="360" alt="Three color-coded groups for the glass and liquid, lemon, and aroma">][whiskymac-layers]<br>**Three editable layers**<br>Glass and liquid · Lemon · Aroma | [<img src="https://cdn.jsdelivr.net/gh/LShayc1owN/Gapp@main/examples/whiskymac/media/citrus-layers.png" width="360" alt="Color-coded layers for the rind, pulp segments, and leaves">][citrus-layers]<br>**Color-coded layers**<br>Rind · Pulp segments · Leaves |

- **Citrus** · [Whole lemon][lemon-fruit-svg] / [Lemon slice][lemon-slice-svg] / [Open slice][lemon-open-slice-svg] / [Citrus leaves][citrus-leaf-svg] / [Lemon with leaves][lemon-leaf-svg]
- **AI Suggestions** · [Empty][suggestion-empty-svg] / [Single category][suggestion-single-svg] / [Multiple categories][suggestion-multiple-svg] / [Loading][suggestion-loading-svg]
- **WhiskyMac** · [Cocktail glass][whiskymac-svg]

## Gapp Pro motion demos

Gapp Pro is the paid motion extension for Gapp Free. It adds progress-driven icons, loading loops, and state transitions to layered artwork. [Get Gapp Pro on Agensi](https://www.agensi.io/skills/gapp-pro)

| WhiskyMac AI Suggestions loader | Apple-style timer |
| :---: | :---: |
| ![Outer lobes orbit a fixed thought bubble and tail][loading-loop] | ![The timer arc and hand move in sync as the countdown goes from 100% to 0%][timer-loop] |
| The lobes orbit while the bubble and tail stay fixed. | The arc and hand track the same progress. The cutout follows the hand as it passes the top tick. |
| [Watch MP4][loading-video] | [Watch MP4][timer-video] |

## What Gapp Free can do

- **Draw and redraw icon sets.** Use rounded strokes for simple controls and solid silhouettes for objects or emphasized states. Match the set's visual weight, corners, and spacing while keeping states distinct.
- **Create weight variants.** Request individual weights or the full nine-weight range. Each weight gets its own editable SVG with consistent alignment and layer names.
- **Editable layers by default.** Every new or redrawn icon has named layers. A single-part icon gets one layer. You can also split an existing SVG while preserving its appearance or request separate files that stack on the same canvas.
- **Export SVG and PNG.** Gapp defaults to a static, editable SVG with a transparent canvas on a 24 × 24 grid. Monochrome artwork uses `currentColor` unless the brief or project specifies a color. Gapp can also export transparent PNGs on request when a renderer is available.
- **Choose a delivery standard.** Request portable SVG, Apple custom SF Symbols, or a spec from your design system. The SF Symbols option delivers a template SVG and an Xcode `.symbolset`. [SF Symbols workflow](skills/gapp/references/sf-symbols.md)
- **Review icons at display size.** Check light, dark, and colored backgrounds for disappearing gaps, merged details, clipping, and uneven weight. The default review sizes are 16, 20, and 24 px.

### Icon weights

Ultralight · Thin · Light · Regular · Medium · Semibold · Bold · Heavy · Black

New icons default to Regular when the brief and project leave the weight unspecified. For redraws, Gapp follows the source icon's weight unless you request a change. Find starting stroke widths and adjustments for heavier and lighter variants in the [weight guide](skills/gapp/references/gapp-prompt.md#weight-variants).

## Install Gapp

Gapp uses the [Agent Skills standard](https://agentskills.io/specification). Install Gapp Free from your project directory with Node.js and npm. Replace `claude-code` with the ID for your agent.

```sh
npx skills add LShayc1owN/Gapp --skill gapp -a claude-code
```

| Agent | Agent ID (`-a`) | Manual installation path in your project |
| --- | --- | --- |
| Codex | `codex` | `.agents/skills/gapp/` |
| Claude Code | `claude-code` | `.claude/skills/gapp/` |
| Cursor | `cursor` | `.agents/skills/gapp/` |
| GitHub Copilot | `github-copilot` | `.github/skills/gapp/` |
| Gemini CLI | `gemini-cli` | `.agents/skills/gapp/` |
| Google Antigravity | `antigravity` | `.agents/skills/gapp/` |
| OpenCode | `opencode` | `.opencode/skills/gapp/` |

For a manual install, copy the entire [`skills/gapp`](skills/gapp/) folder to the path shown. To use the installer for another Agent Skills client or install across projects with `-g`, see the [Skills CLI documentation](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

In your agent, ask for the `gapp` skill and include your brief or source SVG. You can also invoke it with `$gapp` in Codex or `/gapp` in Claude Code.

## Example prompts

**Draw an icon**

> Use the gapp skill to draw a whole lemon with two overlapping leaves. Match the leaf shapes in `CitrusLeaf.svg` and export an editable 24 × 24 SVG.

**Build a custom SF Symbol**

> Use the gapp skill to draw a lemon as an Apple custom SF Symbol. Deliver a variable template SVG and an Xcode Symbol Image Set with Ultralight, Regular, and Black masters.

**Draw several weights**

> Use the gapp skill to redraw `LemonLeaf.svg` in Regular, Semibold, and Black. Export a separate SVG per weight and keep the gaps between the leaves and the slice visible at 16 px.

**Separate layers**

> Use the gapp skill to export the glass, lemon slice, and aroma curves in `WhiskyMac.svg` as separate editable SVGs. Keep the original canvas and alignment so the files stack together.

**Review an icon set**

> Use the gapp skill to review all four AI Suggestions icons at 16 px on light and dark backgrounds. Check that each state stays distinct and flag any gaps that disappear.

## Use in a regular AI chat

Paste the [standalone Gapp prompt](skills/gapp/references/gapp-prompt.md) into the chat, then add your brief or existing icons.

## License

Gapp Free is licensed under [MIT](LICENSE). [WhiskyMac artwork credits](examples/whiskymac/NOTICE.md)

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
