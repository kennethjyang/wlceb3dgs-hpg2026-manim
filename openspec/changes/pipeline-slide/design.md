# Design

## Context

The deck is rebuilt one show at a time: `intro` (reference slides 1–2) and `toc`
(3–4) exist, each with its own scene module, spec capability, and Taskfile build
task; `manim-slides present` plays the shows in order. Reference slide 8 is the
first slide of the next show.

Tooling constraints verified against the installed stack (manim 0.22.1,
manim-slides 5.7.x, manim-themes):

- ManimCE 0.22.1 has no `WipeIn`/`WipeOut` and no per-mobject clip API, so a
  true horizontal wipe reveal would have to be hand-rolled; the user chose plain
  sequential draw-ins instead.
- manim-slides' `Wipe` is `FadeIn`/`FadeOut` with a shift — a slide-in, not a
  reveal.
- `DrawBorderThenFill` is the established entrance treatment for block arrows
  (`toc.py:146`).
- `apply_theme` overrides manim's color constants; the Karma Light HC theme's
  single blue (`#2F5E9E`, Ansi 4) becomes a ladder: `BLUE_A`=lighter(0.2),
  `BLUE_B`=lighter(0.1), `BLUE_C`=base, `BLUE_D`/`BLUE_E`=darker(0.1/0.2).
  Named palette entries (`Background Color`, `Foreground Color`) come from
  `convert_colors_to_manim_colors(load_iterm2_theme(...))`.
- AGENTS.md section 2.3: slide numbers go bottom-right; use theme colors
  instead of reference-presentation colors.

## Goals / Non-Goals

**Goals:**

- Reproduce reference slide 8's layout: centered title, framed four-block
  pipeline bar with cost-proportional widths, full-width block arrow labeled
  "Render pipeline runtime", slide number `8`.
- Animate: four blocks draw in sequentially left to right, then the arrow draws
  in afterwards.
- Derive every color from the applied theme.
- Wire the show into the Taskfile like the existing shows.

**Non-Goals:**

- Reference slides 5–7 and 9+ (later changes).
- Any wipe/curtain reveal mechanism or cross-element animation sync.
- Transitions between shows; dependency or theme changes.

## Decisions

### D1 — Sequential `DrawBorderThenFill` per block, arrow last

Each block (`Rectangle` + its white label as one `VGroup`) plays
`DrawBorderThenFill` in its own `self.play`, in left-to-right order; after the
fourth completes, one `self.play` draws the arrow (Polygon + label) with the
same animation. This matches the user's requested sequence and the existing
agenda-arrow treatment. Rejected: a stepped curtain wipe whose edge reveals
blocks and arrow together (user dropped it); `FadeIn` per block (not a draw-in).

### D2 — Theme-ladder color mapping

Reference tones map onto the theme ladder, one rung each:

| Element            | Reference | Theme source                  |
| ------------------ | --------- | ----------------------------- |
| frame/block/arrow stroke | `#3465A4` | `BLUE_E` (darker 0.2) |
| block fill         | `#729FCF` | `BLUE_A` (lighter 0.2)   |
| arrow fill         | `#B4C7DC` | `BLUE_A` at `fill_opacity=0.5` |
| block labels       | white     | palette `Background Color`  |
| title, arrow label, number | black | palette `Foreground Color` |

The theme has no rung lighter than `BLUE_A`, so the arrow's lighter tone is
`BLUE_A` at partial fill opacity over the white background. Note `m.WHITE` is
overridden to the theme's Ansi 7 (`#2E2C30`, near-black) by `apply_theme`, so
block labels must use the palette's `Background Color`, not `m.WHITE`.
Slide number goes bottom-right per AGENTS.md 2.3 even though the reference
shows it bottom-left; the project rule wins.

### D3 — Geometry from the reference proportions

Outer frame: stroke-only rectangle spanning ~13 units wide. Blocks: four
`VGroup(Rectangle, Text)` arranged `RIGHT` edge-to-edge with widths proportional
to the reference (~36% / 10% / 14% / 40%), labels centered. Arrow: PowerPoint-
style block-arrow `Polygon` (same silhouette construction as `toc.block_arrow`,
mirrored to point right), spanning the full frame width below the pipeline,
label centered in the shaft. Exact frame proportions are confirmed visually
against the rendered frame.

### D4 — New show `pipeline`, Taskfile parity

New module `src/wlceb3dgs_hpg2026_manim/pipeline.py` with scene class
`pipeline` extending `manim_slides.Slide`, themed with `apply_theme` + palette
lookup (pattern from `toc.py`). New `pipeline-build` task mirroring
`intro-build`/`toc-build` (sources, generates, manifest status check,
`manim-slides render ... -q h --media_dir media/pipeline`); `default` present
order becomes `intro toc pipeline`.

## Risks / Trade-offs

- [Arrow fill tone] `BLUE_A` at 0.5 opacity may not read clearly lighter than
  the block fill at render time → adjust opacity or one ladder rung during
  visual verification.
- [Theme white trap] `m.WHITE` is near-black in this theme → use palette
  `Background Color` for block labels; verified by render.
- [Reference proportions] block widths eyeballed from the PDF image → compare
  rendered frame against the reference render and correct if off.