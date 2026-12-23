# Proposal

## Why

The ManimCE deck currently stops at presentation slide 12 (reference slides
14–16). This change completes the talk from reference slide 17 onward, using the
existing scenes as the construction standard: display numbering continues after
slide 12, chart phases mirror the results module, agenda and contribution lists
share reusable builders, the warp-level-culling diagram transforms in place from
presentation slide 9, section cuts are hidden by blank-card wipes, and reference
slide 34 is omitted.

## What Changes

- Add a `motivation` scene for reference slide 17: grouped Theoretical/Actual
  bars over Mip-NeRF 360, Tanks & Temples and Deep Blending, with values and
  series colors taken from the reference deck's embedded chart object, animated
  in the same phases as the results charts.
- Add `toc_what_did_we_do` to `toc.py`: a third agenda scene with the blue
  section arrow on “What did we do?”, display number 14, holding static and
  then wiping to the white hand-off page.
- Add a `contributions.py` module with a shared `build_contributions` builder
  and four scenes for reference slides 19, 28, 31 and 33 (display numbers 15,
  20, 23 and 25), progressively checking off warp-level culling, adjusted render
  batch size and shared-memory rearrangement with their improvement labels.
- Add a `warp.py` module for reference slides 20–26 as three slides and exactly
  two presenter-controlled `next_slide` boundaries: the completed presentation
  slide-9 diagram draws in, transforms into the full warp-level-culling
  pipeline with Stage 1.5 inserted and common elements preserved, runs an
  automatic spotlight sequence instead of reference slides 22–25, and finally
  reveals the “Rejected from sub-tile!” resolution on display slide 18.
- Add `flops.py` for reference slide 27 (display slide 19): grouped Faster-GS
  and Ours GFLOP bars over the same three datasets, using the existing results
  chart animation phases.
- Add `batch.py` for reference slides 29–30 (display slides 21–22): the same
  three-dataset line chart over batch sizes 32–256, followed by one presenter
  transition that transforms to the zoomed 14–16% y-axis.
- Add `shared_memory.py` for reference slide 32 (display slide 24): the six
  optimized shared-memory structure stacks before and after, with the blue
  transformation arrow; exclude the two off-slide presenter-note sentences.
- Add `acknowledgements.py` for reference slide 35 (display slide 26): names,
  funding line, two source-extracted QR assets and the blank source/contact and
  conference lines reproduced without inventing destinations.
- Extend `reference_colors.py` with reference-extracted colors needed by the
  new scenes, including Faster-GS steel blue `#2a6099` and the shared-memory
  stack colors; scene modules continue to contain no hex literals.
- Extend `throughput.py` with the same closing full-frame paper blank-card wipe
  used by earlier modules so the hard cut into `motivation` is hidden.
- Add isolated incremental build tasks for every new scene and update the
  default present and offline HTML tasks with the complete deck order. Drop
  reference slide 34 (“Training works…”) from the deck.

## Capabilities

### New Capabilities

- `motivation-presentation` — the theoretical-versus-actual blend-kernel chart
  and its results-style animation.
- `contributions-presentation` — the reusable three-item optimization and
  contribution checklist with progressive check marks and gains.
- `warp-presentation` — the three-slide warp-level-culling diagram,
  transformation, automatic spotlight sequence and rejection resolution.
- `flops-presentation` — the grouped blend-kernel FLOP comparison.
- `batch-presentation` — the batch-size improvement line chart and its zoomed
  second slide.
- `shared-memory-presentation` — the optimized shared-memory structure stacks.
- `acknowledgements-presentation` — the closing acknowledgements and QR assets.

### Modified Capabilities

- `toc-presentation` — adds the third agenda return with the arrow on item 3.
- `throughput-presentation` — adds its closing blank-card transition.
- `reference-palette` — adds only the reference-extracted colors required by
  the new scenes.
