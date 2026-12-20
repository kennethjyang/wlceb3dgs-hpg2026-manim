# Design

## Context

See proposal.md - Why. Constraints that shape the approach:

- The manim-slides player hard-cuts between shows (the manifest's `rev_file`
  is only used when navigating backwards), so a wipe only exists within one
  scene, via `Slide.wipe(current, future)`. The deck hides each show boundary
  behind the blank-card idiom: the final segment of a show wipes its content
  out to a full-frame blank card whose color matches the next show's
  background and auto-advances (`auto_next`), making the hard cut invisible.
  The intro's black slide and the agenda-recap change's closing black/white
  cards all follow this pattern.
- The deck order at integration time is intro, toc, results,
  `toc_how_did_we_know` (recap, reference slide 7), pipeline (reference
  slide 8), then blend. The pipeline show currently ends on its static
  content slide with no closing segment.
- The Karma Light HC theme palette provides amber `#9C6800`, blue
  `#2F5E9E`, red `#C01650`, foreground `#000000`, background `#FFFFFF`.
- The bicycle photo is the repo-local `assets/bicycle.png`.

## Goals / Non-Goals

**Goals:**

- One auto-playing slide 9 that builds the blend-kernel diagram in the user
  specified step order, entered by a blank-card handoff that hides the
  pipeline-to-blend cut.
- Slide 10 as the rejection overlay from reference slide 13, reached with
  one presenter click.
- Incremental build integration mirroring the existing modules.

**Non-Goals:**

- Recreating reference slides 7-8 (agenda recap, pipeline) - owned by other
  changes; this change only adds the pipeline show's closing blank-card
  segment.
- Key-press step control; autoplay was chosen by the user.
- Any behavior change to the results slides.

## Decisions

### D1: Blank-card handoff replaces the rebuild

The blend scene's first frame is a blank white frame; the pipeline show
gains a closing segment that wipes its content out to a full-frame white
blank card (theme background color, slightly oversized so the frame-edge
rasterization seam stays hidden) and auto-advances, so the player's hard cut
lands on a matching blank frame and is invisible. Slide 9 then fades in its
opening content (title + faded-edge crop) - a fade from blank keeps the cut
from landing jarringly on mid-animation content - and plays its steps. The
blank card is white because the idiom matches the receiving slide's
background (the recap change used black only for the dark agenda card). The
previous plan - rebuild results' final bit-identical slide as the wipe source
via a shared builder - is dropped: pipeline, not results, now precedes
blend, and the rebuild added cross-module coupling for no visible benefit.

### D2: Autoplay pacing

All slide 9 steps are consecutive `self.play()` calls in a single segment -
one video, no key presses between steps. Slide 10 follows a single
`next_slide()` click; because manim-slides segments share scene state, slide
10 opens on slide 9's final state with no cut, and its overlay simply draws
in.

### D3: Baked crop assets

A throwaway PIL script produces two committed PNGs: the faded-edge tile crop
(left panel, alpha gradient at the edges) and the region crop (right-hand
square, same region as the selection square). manim's `ImageMobject` has no
edge fade, and gradient overlay mobjects would mean custom shaders or a stack
of rectangles - baking the alpha is simpler and static.

### D4: Theme color mapping

Amber (`Ansi 3`) for the selection square, funnel lines and inscribed square;
blue (`Ansi 4`) translucent for the ovals and solid for the cylinder fills;
foreground black for cylinder outlines; red (`Ansi 1`) for the overlay box
and arrows; background color (white) for cylinder labels, mirroring the
results module's on-image text.

### D5: Oval sub-groups

The ovals are built as two named sub-groups: those overlapping the inscribed
smaller square and the three that do not. Slide 10's arrows target the second
group directly instead of hit-testing ovals at animation time.

### D6: Module and task integration

`src/wlceb3dgs_hpg2026_manim/blend.py` with scene class `blend`. Taskfile
gains `blend-build` mirroring `results-build` (sources: blend.py and the two
crop assets; generates: `slides/blend.json`, `media/blend/...`), added to the
default task's deps and present order last, after pipeline. The pipeline
show's closing blank-card segment is a small edit to `pipeline.py` (owned
here as the blend entry contract) once `feat/pipeline-slide` merges.

## Risks / Trade-offs

- The handoff is only invisible while the pipeline card and slide 9's first
  frame stay both blank and both white; a future change to either side's
  opening frame must preserve the match.
- The pipeline.py edit and the updated present order depend on
  `feat/pipeline-slide` (and the agenda-recap change) merging first.
- Autoplay removes presenter control of step pacing; per-step `run_time`
  tuning is the adjustment knob.
- Crop regions are chosen by eye against the reference deck; the rendered
  comparison is the acceptance check.