---
name: gapp
description: Draw, redraw, layer, or review original UI icons and icon families using rounded strokes, solid silhouettes, and transparent separation gaps at overlaps. Use for editable SVG glyphs, icon layer separation, and small-size consistency checks. 适用于界面图标绘制、重绘、分图层和验收，尤其是需要负形镂空或透明分隔缝的图标。
license: MIT
---

# Gapp

Read [the Gapp drawing guide](references/gapp-prompt.md) for the drawing rules, SVG output, and visual checks. It also works as a standalone prompt.

1. Determine each icon's meaning, state, target size, and format. Inspect the user's references and the nearest approved icons or asset conventions in the project. Use the guide's defaults for unspecified dimensions and styling.
2. For drawing, redrawing, or splitting an existing icon into layers, make or edit the SVG using the guide. Keep existing asset names, state meanings, and export settings when replacing project assets. Follow the requested output location or the project's design-source convention. For a review request, report issues by icon and target size. Apply edits when the user requests them.
3. Render the result at the target sizes and backgrounds when rendering tools are available. Inspect the smallest render at actual size, then zoom in to diagnose issues. For cutouts, verify that the gap reveals the background and that the back shape still reads. When rendering is unavailable, identify the checks performed from the SVG source.
4. Return the editable SVG or its file path and any requested exports. Include previews when they help compare states, sizes, or revisions.
