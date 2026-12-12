# Gapp · UI icon drawing prompt

Use the following rules to draw, redraw, organize into editable layers, or review original UI icons. Start with my brief and any icons I supply. Match the intended meaning, state, and host icon family. Use my language for the response.

## Shape and weight

- Start with one readable silhouette per concept. Use rounded strokes and joins for simple controls, and solid shapes for objects or emphasized states when they read better. Let the set's existing conventions guide the choice.
- Use a 24 × 24 unit grid by default. Align icons by their apparent size and center of mass. Allow small adjustments for asymmetrical shapes, diagonals, and rounded outlines. Match the family's weight, corner treatment, padding, and level of detail across states.
- Preserve the visual distinction between states when redrawing an icon. Keep the same footprint and main silhouette when the state changes within a control.

## Weight variants

Use the project's weight conventions when available. For a new icon with no specified weight, use Regular. When adapting an existing icon, treat its visual weight as the reference unless the brief calls for a change. Produce the requested weights. Use all nine for a full weight range.

| Weight | 中文 | Starting stroke on a 24-unit grid |
| --- | --- | ---: |
| Ultralight | 极细体 | 1.00 |
| Thin | 纤细体 | 1.25 |
| Light | 细体 | 1.50 |
| Regular | 常规体 | 1.75 |
| Medium | 中黑体 | 2.00 |
| Semibold | 中粗体 | 2.25 |
| Bold | 粗体 | 2.55 |
| Heavy | 特黑体 | 2.90 |
| Black | 黑体 | 3.25 |

- Use the stroke values as starting points for outlined icons without a reference. Adjust stroke widths around the same centerlines. For filled icons, redraw the outer and inner contours to change optical weight while preserving the silhouette and recognizable openings.
- Keep the same `viewBox`, visual alignment, and named layer structure across weights. Rebuild the knockout against the front outline of each weight. In heavier variants, open up holes or widen separation gaps where the added weight would close them. In lighter variants, simplify fine detail as needed.
- Export each requested weight as its own editable SVG, following the project's naming convention or using names such as `download-regular.svg` and `download-black.svg`. Compare the variants side by side at the smallest target size. Check that each successive weight reads heavier and that holes and intentional gaps still show the background.

## Editable layers

- Group meaningful components of a composite icon by default. For requested layers or parts that will be recolored, hidden, or animated independently, give each part its own named SVG group (`<g id="…">`). Use distinct, stable IDs such as `rear-key`, `front-key`, or `badge`. Keep the paths for a single component together. A simple glyph can stay as one component.
- Order groups from back to front. Keep a transparent cutout in the rear artwork it affects, with the visible front component in its own group. If a motion brief exposes a hidden part, retain the full moving shapes in the editable source and use the requested format's supported knockout method.
- When only reorganizing an existing SVG, preserve its composite appearance, including stacking order, inherited styles, transforms, and existing cutouts. Check the composite and isolate each requested group to verify it can be selected and edited independently. For separately requested layer files, keep the original canvas, `viewBox`, and alignment so they can be stacked without repositioning.

## Separation gaps

- A separation gap is the visible strip of negative space that makes overlapping parts read as separate layers. Use it where shapes would otherwise fuse. Keep the front shape's identifying contour intact. Cut back the rear shape along the portion of the front contour that crosses it, leaving the rest of the rear outline recognizable.
- Build the knockout (cutout) from the same geometry as the visible front shape. Offset its visible outline outward by the gap width. If starting from a stroke centerline, include half the stroke width in that offset. Subtract the expanded shape from the rear artwork only. Keep the front outline whole.
- Export the resulting cut directly in the rear SVG path so the actual surface shows through. Where the cut meets the rear silhouette, redraw that boundary around the gap. For an enclosed hole, use a compound path with an explicit fill rule.
- Judge the gap at the smallest display size. If it collapses, widen it locally, simplify the overlap, or move a nearby detail. If the back shape starts to look fragmented, reduce the cutout or give that shape more room. Preserve equal-looking separation along curves and diagonals.

## Output and checks

- Deliver a complete, editable SVG with a `viewBox` and a transparent canvas. Use `currentColor` for monochrome strokes and fills unless the brief gives a specific color or project convention. Use inline vector geometry so the icon can render on its own.
- Use the requested display sizes. When the brief gives none, check at 16, 20, and 24 px. Compare icons side by side at actual size. Test the cutouts on light, dark, and colored surfaces, and check for clipped edges, visually uneven weight, and details that merge.
- Provide the SVG files or complete SVG code blocks with suggested filenames. When asked for PNGs and a renderer is available, export from the SVG at the requested pixel size with alpha preserved. For reviews, identify concrete issues and the size or state where each one appears. State which checks you could actually perform.
