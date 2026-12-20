# Design

## Context

See proposal.md - Why. The repo's two existing modules fix the conventions
this change must follow: one manim-slides `Slide` subclass per module file,
class name lowercase matching the file (`intro`, `toc`); `apply_theme` with
"Karma Light HC" for light slides (intro) or the inverted palette for dark
slides (toc); `self.next_slide()` boundaries; `self.wipe(..., direction=LEFT)`
transitions; one go-task per module with `sources`/`generates`/`status` for
incremental renders (Taskfile.yml). The reference charts and photo exist only
in the sibling assets folder, which AGENTS.md treats as a development
reference, not a runtime dependency.

## Goals / Non-Goals

**Goals:**

- Faithful recreation of reference slides 5-6, including the specified
  animation choreography on slide 5.
- Data traceable to `SCEB3DGS paper metrics.ods` ("Teaser" sheet).
- Module integrates with the existing build pipeline (Taskfile task,
  `slides/` manifest, `media/` outputs).

**Non-Goals:**

- Wiring the module into the default `present` task (unchanged until the
  user asks).
- Recreating any other reference slide.
- Any runtime dependency on the sibling assets folder.
- Exact reference-hex fidelity for chart colors (theme wins, per decision).

## Decisions

### D1: Chart data as extracted constants

Values are extracted once from the Teaser sheet and stored as module
constants with a provenance comment; the +19%/+32% labels are computed from
the same constants (`round((ours/faster - 1) * 100)`).

Alternatives considered: a CSV copied into the repo (adds a file and a
parser for ten static numbers), and runtime ODS parsing (would make renders
depend on an out-of-repo absolute path that breaks on any other machine).
Constants were chosen explicitly by the user.

### D2: Theme colors instead of reference hex

After `apply_theme`, manim's named color constants resolve to the theme
palette: Ansi 4 `#2F5E9E` (blue) and Ansi 2 `#1A6E1C` (green). Baseline bars
use the theme's primary blue; the Ours bar, arrows and percentage labels use
the theme's secondary green. On-image text (PSNR labels, split line) uses
the theme's background color, because `apply_theme` maps manim's WHITE to a
dark grey in this light theme - the same inversion `toc` relies on for its
dark slides. Tradeoff: the reference's vivid `#004586`/`#00A933` are not
used; deck consistency wins.

### D3: One slide, three synchronized phases

A helper builds each chart as a `VGroup` split into `(axes, bars,
annotation)` sub-groups. The scene plays three animations, each targeting
both charts' sub-groups together: axes first, then bars growing up from the
x-axis (baseline-anchored growth so heights read correctly), then the arrow
and percentage text drawn in. No `next_slide()` inside the slide.

### D4: Static slide 6 with a repo-local photo asset

The bicycle PNG embedded in `HPG Talk.odp` (clean, no overlays) is copied
into `assets/` and cropped once to the slide's framing - the same pattern as
the logo assets. Title, split line, label boxes and numbers are manim
primitives. The static slide holds with `self.wait()` after the wipe,
mirroring intro's pattern for boundary slides whose first animation is the
transition (manim-slides drops slides with no animations).

### D5: Transition and numbering

`LEFT` wipe, same as intro. Slide numbers 5/6 bottom-right, `font_size=28`,
`buff=0.35`, matching the existing modules rather than the reference's
bottom-left placement.

### D6: Module and task naming

`src/wlceb3dgs_hpg2026_manim/results.py`, class `results`. Taskfile task
`results-build` mirrors `toc-build` (`media/results`, `slides/results.json`).
`present` covers intro and toc here; deck-wide playback is updated in D7.

### D7: Slide 4 to 5 choreography

The arrow draw ends slide 4; a presenter-controlled boundary follows, then
a white-page slide (the theme's background color) pushes the agenda off and
auto-advances via `next_slide(auto_next=True)` into the results module,
whose first slide draws its title before the chart phases. The default
playback task therefore presents `intro toc results` and takes a 1-based
slide number (`START`), passed to manim-slides as `--sasn N-1`.

### D8: Per-bar bar growth

Phase 2 gives every bar its own baseline-anchored `GrowFromEdge`, so bars
keep full width while growing; the bar group is never scaled as a unit.
Both charts still play their ten animations in one synchronized play.

## Risks / Trade-offs

- Theme green (`#1A6E1C`) is much darker than the reference's `#00A933`
  -> accepted; user chose theme colors over figure fidelity.
- Constants can drift from the spreadsheet if paper numbers change -> the
  talk is frozen; the provenance comment makes re-extraction one step.
- manim-slides drops slide boundaries with no animations -> the wipe is the
  first animation of slide 6, followed by a hold, per D4.
- Crop framing eyeballed from the reference render -> visual check after
  render; crop box is a one-constant tweak.

## Open Questions

None that would change the specs, approach, or task breakdown. Crop framing
and phase timings are visual-check iterations, not design unknowns.