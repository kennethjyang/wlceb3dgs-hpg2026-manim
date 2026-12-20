# Design

## Context

See proposal.md for motivation. Every existing module boundary hides its cut
with one idiom: the departing scene wipes to a full-frame blank card in the
incoming scene's background color, marks `next_slide(auto_next=True)`, and the
player's hard cut lands on an identical blank (intro.py:91-106, toc.py:149-164).
The results→pipeline boundary is the sole exception: `results` ends at a bare
`wait()` on slide 6 (results.py:272-273) and `pipeline` hard-cuts in with
static chrome (pipeline.py:150).

Two existing pieces cover the new slide's content for free:
`apply_inverted_theme` (toc.py:46-61) puts the scene on the inverted black
palette, and `build_agenda(n, fg, arrow_target=k)` (toc.py:92-127) builds the
agenda card with a block arrow beside item k — reference slide 7 is exactly
`build_agenda(7, fg, arrow_target=1)`.

Constraint from manim-slides: boundary segments without any animation are
dropped, which is why the static title slide holds with `wait()` (intro.py:86-89).

## Goals / Non-Goals

**Goals:**

- Reproduce reference slide 7 as its own manim-slides scene in the `toc`
  module, positioned between the results and pipeline presentations.
- Hide both new module cuts with the established blank-card idiom.

**Non-Goals:**

- No entrance animation on the recap slide and no other results/pipeline
  animation changes; `pipeline.py` is untouched.
- No restructure of the manifest or flow beyond the one inserted scene.

## Decisions

1. **New `Slide` subclass `toc_how_did_we_know` inside `toc.py`.** The scene
   reuses the inverted-theme and agenda builders (DRY) and the name records
   which agenda item it highlights. A separate scene is required because the
   present order is per-scene and the recap must render after results.
   Alternatives: folding it into the `toc` scene (impossible: `toc` renders
   before results); a new module (duplicates theme/agenda helpers or forces
   imports across modules).
2. **Fade-in entrance, then hold.** The hard cut from the black card lands
   on a frame 0 of the same pure black, then the agenda text fades in
   instead of popping (user decision, superseding the original static hold).
   The fade also makes the segment a real slide; a bare `wait()` afterwards
   holds the formed slide for the presenter.
3. **Blank-card colors from the theme palettes, not hexes.** results wipes to
   black = `palette["Foreground Color"]`, from the palette results already
   loads (results.py:187-190) — the same black the inverted agenda sits on.
   The new scene wipes to white = the foreground color `apply_inverted_theme`
   returns, same as toc's white page. Both rectangles are slightly oversized
   to hide the frame-edge rasterization seam (intro's D1 note).
4. **`auto_next=True` on both closing wipes**, so each hard cut happens while
   the screen is blank, matching intro and toc.
5. **Slide number bottom-right**, per AGENTS.md §2.3 and the toc spec,
   diverging from reference slide 7's bottom-left placement. `build_agenda`
   already places numbers there, so no new parameter.
6. **Taskfile wiring**: a `toc_how_did_we_know-build` task mirroring
   `toc-build` (sources, generates, status check, render command), added to
   `default` deps; present order becomes `intro toc results
   toc_how_did_we_know pipeline`. The `START` slide-jump flag is removed from
   `default`: manim-slides' `--sasn` indexes slides within the current scene,
   so it never opened a slide past the intro (user decision).
7. **Pipeline chrome fades in after the white-page cut** (user decision):
   the pipeline slide's title, caption and number were static chrome that
   popped on the hard cut; they now fade in from the matching white before
   the block draw-ins. The pipeline-slide change's unarchived "Build
   animation" requirement is amended to match, since the capability is not
   in the main specs yet.

## Risks / Trade-offs

- [Static segment dropped by manim-slides, slide missing from the deck] →
  moot: the segment now opens with a fade animation, so it is a real slide
  by construction; verify the manifest still lists two entries after render.
- [results' black card and the new scene's black background disagree, making
  the cut visible again] → both derive from the same theme palette; verify by
  comparing the black card's last frame with the new scene's first frame.
- [Inserted scene shifts slide indices] → moot: the `START` flag is removed
  from `default`, so nothing addresses slides by position.
- [pipeline's first frame still pops its static chrome on white] →
  resolved by the chrome fade-in (decision 7); the cut lands on matching
  white either way.

## Migration Plan

Presentation project; no data migration. Rollback is a revert of the commit
followed by rebuilding the touched scenes (`task toc-build results-build`).