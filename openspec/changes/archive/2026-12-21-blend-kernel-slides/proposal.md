# Proposal

## Why

The reference deck ("HPG Talk") builds "Faster-GS's blend kernel" (reference
slides 9-13) across five slides, hiding not-yet-revealed elements under grey
cover cards. The rebuilt deck reaches the pipeline runtime slide (reference
slide 8), and the blend-kernel explanation is the heart of the "What did we
do?" agenda section. Recreating it as one slide whose steps play in sequence
drops the cover-card scaffolding entirely, and the rejection overlay
(reference slide 13) becomes its own follow-up slide.

## What Changes

- New module `src/wlceb3dgs_hpg2026_manim/blend.py` (scene class `blend`)
  with two slides:
  - Slide 9: a single auto-playing video that builds the kernel diagram in
    sequence: it opens on the blank frame handed off from the pipeline show
    - the title and the cropped, faded-edge bicycle photo fade in together;
    then an orange square drawn around the selected image section; then
    funnel lines pushing right to the enlarged 16x16 square with its caption
    above and the overlapping translucent splat ovals; then the blue,
    black-outlined memory cylinders (thread block shared memory and GPU DRAM)
    with the Stage 1 caption; then the Stage 2 caption, the inscribed smaller
    square inside the 16x16 square, the line expanding right through the
    shared-memory cylinder, and the right-hand square holding the cropped
    image of the same region covered by the first square.
  - Slide 10: the red overlay box reading "Processed, but **no contribution**
    to pixel, so rejected." with red arrows pointing at the three ovals that
    do not touch the inscribed smaller square (reference slide 13 content),
    reached with one presenter `next_slide` click.
- Cross-show handoff via blank card: the manim-slides player hard-cuts
  between shows, so the pipeline show gains a closing segment that wipes its
  content out to a full-frame white blank card (the theme background color,
  matching the established blank-card idiom) on the `next_slide` click and
  auto-advances; the hard cut then lands on slide 9's blank first frame -
  invisible - and slide 9's opening content fades in and the build autoplays
  with no key press. This replaces the earlier plan to rebuild the results
  module's final bit-identical slide as the wipe source: no shared-builder
  extraction, and `results.py` stays untouched.
- Two new repo-local image assets cropped from `assets/bicycle.png`: the
  faded-edge crop for slide 9's left panel and the region crop for the
  right-hand square; the edge fade is baked into the PNGs' alpha channel.
- Theme-derived colors from Karma Light HC: amber for the selection square
  and funnel lines, blue for the ovals and cylinders, red for the overlay box
  and arrows. No hardcoded reference hex values.
- New Taskfile task `blend-build` rendering the module incrementally; the
  default task presents the shows in deck order with blend last, after
  pipeline (requires `feat/pipeline-slide` and the agenda-recap change
  merged first).

## Capabilities

### New Capabilities

- `blend-presentation`: the content, sequential step order, blank-card
  handoff from the pipeline module, theme-derived colors, slide numbering
  and incremental build behavior of the two blend-kernel slides.

### Modified Capabilities

- `pipeline-presentation`: gains the closing blank-card segment that hands
  off to the blend module. The edit lands in this change (as the blend entry
  contract) once `feat/pipeline-slide` is merged; that capability's spec
  currently lives in the unmerged pipeline-slide change.
- The `results-presentation` behavior is unchanged.

## Impact

- New `src/wlceb3dgs_hpg2026_manim/blend.py` and two new image assets under
  `assets/`.
- `pipeline.py` (on `feat/pipeline-slide`) gains the closing blank-card
  segment; `results.py` is not touched.
- `Taskfile.yml` gains `blend-build`; the default present task gains the
  blend module after pipeline.
- New `media/blend/` render output and `slides/blend.json` manifest.
- No dependency changes.