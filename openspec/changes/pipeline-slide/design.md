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
  `BLUE_B`=lighter(0.1), `BLUE_C`=base, `BLUE_D`/`BLUE_E`=darker(0.1/0.2), and
  the yellow family (`#9C6800`, Ansi 11) becomes the `GOLD_A`–`GOLD_E` ladder.
  Named palette entries (`Background Color`, `Foreground Color`) come from
  `convert_colors_to_manim_colors(load_iterm2_theme(...))`.
- AGENTS.md section 2.3: slide numbers go bottom-right; use theme colors
  instead of reference-presentation colors.

## Goals / Non-Goals

**Goals:**

- Reproduce reference slide 8's layout minus the arrow: centered title,
  cost-proportional four-block pipeline bar with no outer frame, the
  "Render pipeline runtime" caption beneath the bar, slide number `8`.
- Animate: four blocks draw in sequentially left to right with a fast
  border-then-fill draw-in; the build itself is the horizontal progress
  indicator.
- Derive every color from the applied theme, with the Blend block as the gold
  accent that marks the bottleneck.
- Wire the show into the Taskfile like the existing shows.

**Non-Goals:**

- Reference slides 5–7 and 9+ (later changes).
- Any wipe/curtain reveal mechanism or cross-element animation sync.
- The block arrow and its draw-in (removed by revision; the caption replaces
  it).
- Transitions between shows; dependency or theme changes.

## Decisions

### D1 — Fast sequential `DrawBorderThenFill` per block, no arrow

Each block (`Rectangle` + its label as one `VGroup`) plays
`DrawBorderThenFill` with a shortened `run_time` (1 s — between the default
draw-in and the 0.5 s over-correction) in its own `self.play`, in
left-to-right order; the sequential build doubles as the horizontal progress
indicator, so the reference arrow is removed and its label becomes a static
caption below the bar. Rejected: the full-width block arrow drawn after the
blocks (dropped by revision — the blocks already show the progress); a stepped
curtain wipe (user dropped it); `FadeIn` per block (not a draw-in).

### D2 — Theme-ladder color mapping

Reference tones map onto the theme ladder, one rung each:

| Element                | Theme source                                   |
| ---------------------- | ---------------------------------------------- |
| block stroke           | `BLUE_E` (darker 0.2), thicker stroke width     |
| block fill             | `BLUE_A` (lighter 0.2)                          |
| Blend block fill       | `GOLD_A` (gold accent, lighter 0.2 of Ansi 11)  |
| Blend block stroke     | `GOLD_E` (darker 0.2 of Ansi 11)                |
| block labels           | palette `Background Color`                      |
| title, caption, number | palette `Foreground Color`                      |

The first revision's arrow used `BLUE_A` at partial fill opacity to read lighter
than the blocks; the arrow is gone, so the opacity trick is gone too. Note
`m.WHITE` is overridden to the theme's Ansi 7 (`#2E2C30`, near-black) by
`apply_theme`, so block labels must use the palette's `Background Color`, not
`m.WHITE`. Slide number goes bottom-right per AGENTS.md 2.3 even though the
reference shows it bottom-left; the project rule wins.

### D3 — Geometry from the reference proportions

No outer frame: the blocks themselves define the bar. Four `VGroup(Rectangle,
Text)` arranged `RIGHT` edge-to-edge (~13 units wide) with widths proportional
to the reference (~36% / 10% / 14% / 40%) and thicker strokes; labels centered.
The bar and the caption are grouped closer together and placed slightly
below the slide's vertical center; the caption replaces the arrow that used
to span beneath the bar.
Exact bar proportions are confirmed visually against the rendered frame.

### D4 — New show `pipeline`, Taskfile parity

New module `src/wlceb3dgs_hpg2026_manim/pipeline.py` with scene class
`pipeline` extending `manim_slides.Slide`, themed with `apply_theme` + palette
lookup (pattern from `toc.py`). New `pipeline-build` task mirroring
`intro-build`/`toc-build` (sources, generates, manifest status check,
`manim-slides render ... -q h --media_dir media/pipeline`); `default` present
order becomes `intro toc pipeline`.

## Risks / Trade-offs

- [Blend accent tone] `GOLD_A` may read brown/muddy at render time → move one
  rung (`GOLD_B`/`GOLD_C`) during visual verification if the accent reads
  wrong.
- [Theme white trap] `m.WHITE` is near-black in this theme → use palette
  `Background Color` for block labels; verified by render.
- [Reference proportions] block widths eyeballed from the PDF image → compare
  rendered frame against the reference render and correct if off.
- [Seam regression] removing the frame leaves adjacent strokes as the only
  dividers; verify boundaries still read as single dark lines after the stroke
  width increase.