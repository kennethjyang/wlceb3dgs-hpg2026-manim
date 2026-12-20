# Proposal

## Why

The direct hard cut from opening slide 2 to a fully formed agenda slide is visually jarring. A black transitional slide will soften the palette change while preserving the deliberate hard cut into the agenda.

## What Changes

- Add a black transitional slide after opening slide 2, using a wipe to clear the opening content and reveal black.
- Preserve the hard cut from that transition into the first agenda slide.
- Start the first agenda slide on black and draw in its title and three agenda items after the cut, rather than showing them fully formed.
- Keep slide 4's existing number transform and arrow draw-in unchanged.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `intro-presentation`: add the black transitional slide and wipe after the second opening slide.
- `toc-presentation`: change the first agenda slide entrance from fully formed at the hard cut to post-cut drawing of its title and agenda items.

## Impact

- `src/wlceb3dgs_hpg2026_manim/intro.py`: add the final black transition slide.
- `src/wlceb3dgs_hpg2026_manim/toc.py`: change the first agenda slide entrance sequencing.
- No dependency or build-task changes; the existing `intro` to `toc` playback order remains.
