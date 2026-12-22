# Proposal

## Why

The presentation needs to explain how the blend kernel's memory and computation stages relate to its theoretical throughput limit. Reference slides 14–16 currently split the explanation across three pages, while the Manim deck needs a compact, continuous animation that carries the equation and annotations into the Stage 1 and Stage 2 explanation.

## What Changes

- Add presentation slides 11 and 12, built from reference slides 14–16, as a new `throughput` module after the blend module.
- On slide 11, draw in “Peak theoretical throughput,” then the Typst-generated duration equation, then the counting/profiling and spec-sheet arrows and labels from reference slide 15. Use a centered, enlarged layout rather than the reference slide's compressed layout.
- Advance to slide 12 with `next_slide` (no automatic advancement). Move the equation upward while transforming the slide 11 labels and arrows into the Stage 1 and Stage 2 captions and arrows; fade in the thread-block/shared-memory block, GPU DRAM, connecting arrow, and rendered square.
- Hide the handoff from the preceding blend module with a blank-card wipe and automatic advance, following the existing deck pattern.
- Use rounded corners for the selection, enlarged, inscribed, and right-hand square outlines on presentation slides 9/10 and for slide 12's rendered square. Leave the rejection overlay rectangular.
- Use Manim's default font throughout the presentation: remove font selection
  from the reference presentation (throughput text uses the default, and the
  Typst equation source carries no font pin). The other modules already set
  no font.
- Restrict the 16 x 16 box ovals on slides 9/10 to blue and green (no yellow)
  and render them beneath the funnel/right-hand connector lines.

## Capabilities

### New Capabilities
- `throughput-presentation`: owns the two throughput slides, their sequenced animations and presenter-controlled transformation, Typst equation rendering, and automatic module handoff.

### Modified Capabilities
- `blend-presentation`: changes the square-outline corner treatment on presentation slides 9/10 and adds its outgoing blank-card handoff to the throughput module.

## Impact
Adds `src/wlceb3dgs_hpg2026_manim/throughput.py`, reuse of the existing blend-diagram helpers and repository-local image assets, and new throughput show entries in `Taskfile.yml`. Uses the existing Typst dependency and shared reference palette; no new package manager or presentation framework is introduced.
