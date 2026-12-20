# Tasks

## 1. Scene module

- [x] 1.1 Create `src/wlceb3dgs_hpg2026_manim/pipeline.py` with scene class
  `pipeline` (manim-slides `Slide`): apply the Karma Light HC theme and read the
  palette; build the centered title, the stroke-only outer frame, four
  cost-proportional block `VGroup`s (rectangle + centered label) per design D2/D3,
  the right-pointing block-arrow `Polygon` with its shaft label, and the slide
  number `8` bottom-right.
- [x] 1.2 Implement the build animation: title and number static; each block
  `DrawBorderThenFill` in its own `self.play` left to right; after the fourth
  block, one `self.play` `DrawBorderThenFill`s the arrow and its label.

## 2. Build wiring

- [x] 2.1 Add a `pipeline-build` task to `Taskfile.yml` mirroring `toc-build`
  (sources, generates, manifest status check, `manim-slides render ... -q h
  --media_dir media/pipeline`), and extend the `default` present order to
  `intro toc pipeline`.

## 3. Validation

- [x] 3.1 Run `uv run ruff check .`, `uv run ruff format --check .`, and
  `uv run pyrefly check`; zero errors on the changed files.
- [x] 3.2 Run `uv run task pipeline-build`, extract frames, and visually verify
  against reference page 8: block proportions, arrow lighter than block fills,
  label legibility, number bottom-right; adjust one theme rung or opacity per
  the design risks if the tones read wrong.
- [x] 3.3 Present the deck in order (`intro toc pipeline`) and confirm the
  pipeline show plays after the agenda with the build animation as specified.