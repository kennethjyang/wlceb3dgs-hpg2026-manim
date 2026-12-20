# Proposal

## Why

The deck rebuild covers slides one show at a time; slides 1–7 of the reference deck
(`HPG Talk.pdf`) are done (`intro`, `toc`). Reference slide 8, "Blend stage takes a
while", is the first slide of the "what we did" section and makes the core claim of
the talk: the Blend stage dominates the render pipeline runtime, shown by a
width-proportional four-stage pipeline bar (Preprocess / Sort / Distribute / Blend)
whose sequential build-in is the progress indicator, captioned "Render
pipeline runtime" beneath the bar.

## What Changes

- Add a new manim-slides show `pipeline` (scene `pipeline`) in
  `src/wlceb3dgs_hpg2026_manim/pipeline.py` that builds reference slide 8:
  centered title, a four-block pipeline bar with proportionally sized blocks
  and no outer frame, the "Render pipeline runtime" caption beneath the bar,
  and the slide number `8` in the bottom-right corner.
- Animate the slide: the four blocks draw in sequentially from left to right
  with a fast `DrawBorderThenFill` draw-in; the build itself is the horizontal
  progress indicator. The caption is static.
- Use theme colors only (no reference-presentation hexes): strokes from the
  theme's dark blue rung (thicker), fills from lighter rungs, the Blend block
  in the theme's gold accent rung, labels from the theme's
  foreground/background palette entries, per AGENTS.md section 2.3.
- Add a `pipeline-build` Taskfile task mirroring the existing per-show build
  tasks and append the new show to the `default` present order
  (`intro toc pipeline`).

## Capabilities

### New Capabilities

- `pipeline-presentation`: content, theming, layout, and build-animation
  behavior of the pipeline-runtime slide show, starting with reference slide 8.

### Modified Capabilities

- None. The `intro-presentation` and `toc-presentation` specs are unchanged.

## Impact

- New scene module `src/wlceb3dgs_hpg2026_manim/pipeline.py`.
- `Taskfile.yml`: new `pipeline-build` task; `default` present order extended.
- No dependency changes; `manim`, `manim-slides`, and `manim-themes` already
  provide everything needed.