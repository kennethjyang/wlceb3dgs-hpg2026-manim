# Tasks

## 1. Asset preparation

- [x] 1.1 Extract the clean bicycle photo embedded in `HPG Talk.odp`
  (Pictures entry, no overlays), crop it to the reference slide 6 framing,
  and save it as `assets/bicycle.png`; verify by comparing the crop against
  page 6 rendered from the reference PDF

## 2. Results module

- [x] 2.1 Create `src/wlceb3dgs_hpg2026_manim/results.py` with the Teaser
  sheet constants (provenance comment citing `SCEB3DGS paper metrics.ods`),
  the derived +19%/+32% computation, and a `build_bar_chart` helper returning
  axes/bars/annotation sub-groups in theme colors; verify with
  `uv run ruff check`, `uv run ruff format --check` and
  `uv run pyrefly check`

- [x] 2.2 Add the `results` scene: slide 5's three sequential synchronized
  phases (axes in, bars growing from the x-axis, arrow + percentages drawn
  in), the LEFT wipe to static slide 6 (photo plus manim primitives, held
  with `wait()`), and slide numbers 5/6 bottom-right; verify the module
  still passes ruff/pyrefly and a direct
  `uv run manim-slides render src/wlceb3dgs_hpg2026_manim/results.py results
  -q h --media_dir media/results` yields two slide entries in
  `slides/results.json`

## 3. Build integration

- [x] 3.1 Add a `results-build` task to `Taskfile.yml` mirroring `toc-build`
  (sources: module and bicycle asset; generates: `slides/results.json`,
  `slides/files/results/*.mp4`, `media/results/...`; same status check);
  verify `uv run task --list` shows it and a second run after a successful
  render reports up to date

## 4. Visual verification

- [x] 4.1 Render the module and compare both slides against the reference
  deck: final-frame layout of slides 5 and 6, and phase order by extracting
  intermediate frames from the `media/results` video (axes before bars, bars
  before arrows); verify against pages 5-6 of the reference PDF

## 5. Transition and playback refinements

- [x] 5.1 Wait at a presenter-controlled boundary after slide 4's arrow,
  push the agenda off to a white page that auto-advances into the results
  module, and draw in slide 5's title as the module's first animation
- [x] 5.2 Grow each bar on its own baseline-anchored animation instead of
  scaling the bar group as a unit
- [x] 5.3 Present intro, toc and results from the default task, starting at
  a given 1-based slide number via its `START` variable
 
## Workflow follow-up

- Archive the change after implementation and review are complete.