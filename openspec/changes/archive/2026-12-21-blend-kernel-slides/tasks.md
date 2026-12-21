# Tasks

## 1. Crop assets

- [x] 1.1 Produce two committed PNG assets from `assets/bicycle.png` with a
  throwaway PIL script: the faded-edge tile crop for slide 9's left panel
  (edge fade baked into the alpha channel) and the region crop matching the
  selection square for the right-hand square. Verify: both PNGs exist under
  `assets/` with an alpha channel, and the throwaway script is deleted.

## 2. Pipeline blank-card ending

- [x] 2.1 After `feat/pipeline-slide` merges (pipeline.py does not exist on
  main yet), add a closing blank-card segment to `pipeline.py`: following
  the content slide's hold, one `next_slide(auto_next=True)` boundary, then
  a wipe to a full-frame white blank card (theme background color, slightly
  oversized to hide the frame-edge seam), mirroring the results module's
  closing black card. Verify: `uv run ruff check .`, `uv run ruff format
  --check .` and `uv run pyrefly check` pass, `uv run task pipeline-build`
  re-renders with the manifest's last slide carrying `auto_next: true`, and
  the show's final frame is fully blank.

## 3. Blend module

- [x] 3.1 Create `src/wlceb3dgs_hpg2026_manim/blend.py` with scene `blend`:
  slide 9 opens on the blank frame (matching the pipeline show's closing
  white card), fades in the title + faded-edge crop, then plays the
  sequential steps (selection square; funnel lines, enlarged square, caption
  and ovals; cylinders + Stage 1 caption; Stage 2 caption, inscribed square,
  right line, region crop) as consecutive `self.play()` calls; slide 10's
  red overlay box with bold caption and three arrows to the non-touching
  ovals follows a single `next_slide()` click, printed numbers 9 and 10,
  theme-derived colors and oval sub-groups per design D4 and D5. Verify:
  `uv run ruff check .`, `uv run ruff format --check .` and `uv run pyrefly
  check` pass on the new module.

## 4. Build integration

- [x] 4.1 Add a `blend-build` Taskfile task mirroring `results-build`
  (sources: `blend.py` and the two crop assets; generates:
  `slides/blend.json`, `slides/files/blend/*.mp4`,
  `media/blend/videos/blend/1080p60/blend.mp4`) and add it to the default
  task's deps and present order last, after pipeline (order: intro toc
  results toc_how_did_we_know pipeline blend; requires the pipeline-slide
  and agenda-recap changes merged first). Verify: `uv run task --list` lists
  `blend-build` and `uv run task blend-build` produces the manifest and
  per-slide videos.

## 5. Visual verification

- [x] 5.1 Render the blend module and compare slides 9 and 10 against
  reference slides 9 and 13. Verify the handoff: extract the pipeline show's
  final blank-card frame and blend slide 9's first frame, confirm both are
  blank white so the hard cut is invisible, and confirm slide 9's build
  autoplays while one click advances to slide 10. Verify: extracted frame
  comparison plus visual inspection of the rendered slides and the presented
  transition.