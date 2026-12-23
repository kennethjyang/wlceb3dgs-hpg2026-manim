# Design

## Context

The deck uses independent `manim-slides` shows with isolated incremental builds.
Existing light-module cuts are hidden by wiping to a full-frame paper card and
auto-advancing; dark agenda cuts use a black card. `blend.py` already supplies
the diagram primitives reused by `throughput.py`, and `results.py` establishes
the title → axes/labels → baseline-grown bars → annotations animation order.
Reference chart data is stored in the ODP's embedded objects, not in the metrics
spreadsheet. Display numbering continues after slide 12 rather than copying
reference page numbers, matching the existing 9/13 → 9/10 and 14–16 → 11/12
compression.

## Goals / Non-Goals

**Goals:**

- Continue the deck from reference slide 17 with display slides 13–26.
- Reuse the established palette, diagram primitives, chart phases and handoff
  pattern without refactoring the existing scenes beyond the throughput close.
- Preserve object identity for the warp pipeline and batch-axis transformations.
- Keep every new show independently buildable and presentable in deck order.

**Non-Goals:**

- Recreating reference slides 10–12, 22–25 as separate slides, or reference 34.
- Changing existing scene numbering, palette values or presentation behavior.
- Adding dependencies, a theme plugin, scene-local hex colors or unit tests.
- Inventing QR destinations or filling the reference's blank contact fields.
- Carrying off-slide ODP presenter notes into rendered slides.

## Decisions

### D1: One reusable builder per recurring visual family
`motivation.py` and `flops.py` will share a grouped-bar builder parameterized by
datasets, series labels, values, ticks and colors. It will expose the same
axes/labels/bars/annotations split used by `results.py`; the existing single-
chart results builder remains unchanged. `flops.py` imports that builder rather
than duplicating it. `batch.py` gets a separate line-chart builder because line
symbols and continuous polylines are not a bar-chart special case.

Alternatives: generalizing `results.build_bar_chart` would change an existing
module's data model and risk its established behavior; duplicating grouped-bar
code would drift. The new shared builder is limited to the two new grouped charts.

### D2: ODP chart objects are the data source
Chart constants will be transcribed from `Object 4` (motivation), `Object 7`
(FLOPs), and `Object 6` (batch; `Object 10` contains the same values). Comments
will name those objects. The embedded chart styles confirm series mapping:
motivation Theoretical navy `#004586` then Actual orange `#ff420e`; FLOPs
Faster-GS steel blue `#2a6099` then Ours green `#00a933`; batch lines navy,
orange and yellow in dataset order. Values remain rounded as published where the
reference rounds them; the motivation and FLOP constants retain enough precision
to make their ratios unambiguous.

Alternatives: reading the ODS would mix sources and omit these chart-specific
ranges; computing values from other metrics would obscure provenance. Keeping
constants in their owning scene follows `results.py` and avoids runtime ODP
parsing or a new asset-generation pipeline.

### D3: Palette extension stays reference-traceable
`reference_colors.py` gains role-named constants for Faster-GS steel blue
`#2a6099`, shared-memory green `#127622`, and the slide-26 rejection green. The
stack blue will be checked against the ODP's inherited/master-page style during
implementation; if it matches an existing role, reuse it rather than adding a
duplicate. Scene modules contain no hex literals.

Alternatives: using existing navy/orange for every new chart would lose the
reference series distinction; extracting colors at render time would add an ODP
dependency and make palette provenance less clear. Explicit palette entries keep
the project's single-source-of-truth rule.

### D4: Reusable checklist scenes share one builder
`contributions.py` will define a builder taking display number, title and a
per-item `(checked, gain)` state. Four scene classes select the confirmed states:
15 unchecked, 20 warp checked, 23 warp+batch checked, 25 all checked. Each scene
has its own show/build outputs. Check marks use a green text `✓`, not an emoji,
to avoid font fallback. Base rows are created once per frame and check/gain
content is added beside the applicable row.

Alternatives: four independently copied lists would duplicate labels and layout;
one scene with internal slide boundaries would prevent the other chart modules
from sitting between checklist appearances. Separate shows with a shared builder
match the existing `toc.py` pattern.

### D5: The third agenda return mirrors the existing agenda-return show
Add `toc_what_did_we_do` to `toc.py` using the existing agenda builder with
number 14 and arrow target item 3. It starts fully formed on the matching black
card, holds for the presenter, then wipes to the white page and auto-advances.
Its own task and media directory follow `toc_how_did_we_know`.

Alternatives: drawing the agenda in again would contradict the confirmed static
return behavior; putting it in a new module would duplicate the agenda builder.

### D6: Warp module uses one scene, three slides and exactly two clicks
`warp.py` builds display slide 16 automatically from the same low-level primitives
and assets as `blend.py`, without refactoring `blend.py`'s scene. On the first
presenter click, the same diagram mobjects transform to display slide 17: title
and number transform, common cylinders/captions move, new sub-tile and Stage 1.5
elements draw in, and Stage 2 text changes to “using hit splats”. On the second
click, display slide 18 adds the green rejection box and two arrows while keeping
the completed pipeline visible.

The automatic spotlight sequence between those clicks will use white mask
rectangles over non-focused regions, matching the ODP's reference slides 22–25,
then remove the masks. It will not use opacity fades or extra slide boundaries.
The masks must sit above diagram content but below the focused captions/number
so those remain readable.

Alternatives: separate shows would lose the requested in-place morph; dimming by
opacity would not reproduce the reference's white masks; rebuilding the whole
diagram at slide 17 would make common elements jump. Reusing blend's helpers
without refactoring its scene is the smallest safe reuse boundary.

### D7: Batch zoom transforms data coordinates, not slide content
`batch.py` keeps one immutable dataset table. Display slide 21 builds the 0–18
chart with the reference line colors and square/diamond/down-arrow markers. The
first and only click rebuilds axes, tick labels and line points at a 14–16 scale
and uses `ReplacementTransform` between corresponding groups. The title, legend
and dataset identity remain stable while the displayed number changes to 22.

Alternatives: two unrelated scenes would require a cut and lose the visual zoom;
scaling a completed chart as a group would distort text and markers. Transforming
geometry at the new scale preserves line shape and label readability.

### D8: Shared-memory diagram is native vector geometry
`shared_memory.py` will construct the cells as rounded rectangles and labels as
Manim text. The ODP confirms green `#127622` on the added bounding-box/padding
cells and a dashed final padding cell; the red 96-bit label remains rejection
red. The two ODP sentences are `presentation:class="notes"` below the slide and
will not be rendered. The build draws left stacks, then the arrow and right
stacks without an internal slide boundary.

Alternatives: embedding a screenshot would prevent palette-consistent vector
animation; including the notes would add content absent from the reference
slide. Native geometry and notes exclusion match the deck's existing approach.

### D9: Acknowledgements reproduce assets without adding content
Extract the two existing ODP QR PNGs into `assets/` with descriptive names.
Place the larger source QR and smaller HPG-logo QR at the reference positions,
reproduce the two blank labels verbatim, and display slide number 26 in the
project's bottom-right position. The final scene ends on a held slide rather
than a blank-card transition.

Alternatives: generating QRs from guessed URLs would invent destinations; using
screenshots would duplicate text and reduce consistency. The source PNGs are the
only faithful asset choice.

### D10: Blank-card wipes hide every new inter-module cut
`throughput.py` gains a closing paper-card wipe and auto-advance so `motivation`
can begin from the same blank frame. `motivation` closes to black for the dark
agenda return; the agenda return closes to white for the first checklist. Every
other new light module closes to a full-frame paper card and auto-advances into
the next light show. Internal transformations remain presenter-controlled rather
than being replaced by wipes.

Alternatives: relying on hard cuts would expose scene-boundary jumps; wiping
inside the warp or batch transformations would violate their continuous-motion
requirements. The established blank-card pattern is the consistent boundary
mechanism.

### D11: Taskfile integration preserves parallel build isolation
Each new scene gets its own `*-build` task, `--media_dir`, manifest and
per-slide output directory. `toc.py` contributes two independent tasks for its
new and existing scenes; the four `contributions.py` scenes likewise share only
read-only source. Add all tasks to the `default` and `html` dependency lists and
append shows in this exact order:

`intro toc results toc_how_did_we_know pipeline blend throughput motivation
toc_what_did_we_do three_optimizations warp flops contributions_warp batch
contributions_batch shared_memory contributions_all acknowledgements`

Alternatives: one combined contributions render would make presenter boundaries
and incremental rebuilds harder to isolate; sharing media directories would make
parallel task execution unsafe. Per-scene outputs preserve the current Taskfile
invariant.

## Risks / Trade-offs

- White spotlight masks can cover captions or arrows → Group masks by reference
  region and inspect every intermediate frame, keeping focused labels and slide
  numbers above the masks.
- Transforming multi-line captions can create transient overlap → Inspect the
  midpoint of the slide 16→17 transition and adjust only target positions.
- The batch zoom changes several axis and line geometries at once → Replace
  corresponding groups together and inspect both completed slides and the
  transition midpoint.
- New palette colors can drift from the reference → Use the confirmed ODP chart
  and shape values and resolve any inherited stack color before rendering.
- QR assets may be low resolution → Use the embedded PNGs at their native or
  modest display sizes and inspect the final rendered slide.
- Task order mistakes can present scenes out of sequence → Verify the exact show
  order in both task command lists and render each new show independently before
  the full deck build.

## Migration Plan

1. Extend the shared palette and add source-extracted QR assets.
2. Add the motivation, contributions, warp, FLOP, batch, shared-memory and
   acknowledgements scenes; add the third agenda return and the throughput close.
3. Add isolated build tasks and update both deck-order command lists.
4. Run Ruff, formatting and Pyrefly; render each changed/new show, inspect the
   warp spotlight/transform frames and batch zoom, then build the complete deck
   and inspect automatic handoffs. Roll back by removing the new shows from task
   order and reverting only the throughput close and palette/asset additions.
