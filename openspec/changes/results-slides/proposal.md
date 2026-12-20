# Proposal

## Why

The reference deck ("HPG Talk") puts its performance evidence on slides 5-6:
the FPS comparison across two GPUs, and the bit-identical-output proof that
backs the talk's core claim ("we made rendering faster *without changing the
output*"). The rebuilt deck currently ends at the agenda, so these evidence
slides are the next module to recreate.

## What Changes

- New manim-slides module `src/wlceb3dgs_hpg2026_manim/results.py` (scene
  class `results`) recreating reference slides 5-6 as one two-slide sequence:
  - Slide 5, "Faster rendering FPS": two bar charts built from manim
    primitives (not images), sourcing their values from the metrics extracted
    from `SCEB3DGS paper metrics.ods`, "Teaser" sheet, kept as module
    constants with a provenance comment. Animated in three sequential phases
    within the single slide - axes in, then bars growing up from the x-axis,
    then the arrow and percentage labels drawn in - with both charts animated
    together at each phase.
  - Slide 6, "Bit-identical output!": a static slide. The bicycle render
    photo is copied into the repo `assets/` (cropped to the slide's framing);
    title, split line, PSNR label boxes and slide number are all manim
    primitives.
  - A wipe transition between the two slides, matching the intro module's
    existing transition.
- Bar and annotation colors come from the applied Karma Light HC theme
  (primary blue for the baseline bars, secondary green for the Ours bar,
  arrow and percentages) instead of hardcoded hex values.
- New Taskfile task `results-build` rendering the module incrementally,
  mirroring `toc-build`. The default task now presents intro, toc and
  results in order and accepts a 1-based slide number to start playback at.
- A closing transition for the agenda: after slide 4's arrow the presenter
  advances to a white page that auto-advances into the results module,
  where slide 5's title draws in first.

## Capabilities

### New Capabilities

- `results-presentation`: the content, animation sequencing, data
  provenance, theme-derived colors, and incremental build behavior of the
  two results slides.

### Modified Capabilities

- `toc-presentation`: the agenda ends with a presenter-controlled boundary
  and a white-page slide that auto-advances into the results module; the
  default playback task now includes results and accepts a start slide.

## Impact

- New `src/wlceb3dgs_hpg2026_manim/results.py` and one new image asset in
  `assets/`.
- `Taskfile.yml` gains a `results-build` task; new `media/results/` render
  output and `slides/results.json` manifest.
- No dependency changes; the agenda module gains the closing transition
  and the default playback task gains the results module and a
  start-slide option.