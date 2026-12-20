# Tasks

## 1. TOC module and scene

- [x] 1.1 Create `src/wlceb3dgs_hpg2026_manim/toc.py` with the agenda builder
  (centered title, three left-aligned numbered items, bottom-right slide number,
  thin bottom footer rule), the theme-blue block-arrow factory, and the inverted
  Karma Light HC palette (apply the theme, then swap foreground/background using
  the loaded theme palette), with type hints and docstrings per repo conventions;
  verify `uv run ruff check .` and `uv run pyrefly check` pass on the new module.
- [x] 1.2 Add the `toc` slide scene in the same module: first slide shows the
  number-3 agenda statically with no entrance animation (fall back to a no-op hold
  if manim-slides rejects a zero-animation slide, per design D6), then the second
  slide transforms the number 3 → 4 and draws the block arrow beside
  "How much faster?"; verify by rendering with
  `uv run manim-slides render src/wlceb3dgs_hpg2026_manim/toc.py toc -q h
  --media_dir media/toc` and confirming two slide files are produced.

## 2. Build wiring

- [x] 2.1 Add a `toc-build` task to `Taskfile.yml` mirroring `intro-build`
  (sources: `toc.py`; generates and status-checks `slides/toc.json` and
  `slides/files/toc/*`; renders `-q h --media_dir media/toc`), and extend the
  default task to present `intro` then `toc`; verify with `uv run task --list`
  and `uv run task toc-build --dry` showing the expected commands.

## 3. Verification

- [x] 3.1 Render the agenda scene with `uv run task toc-build` and visually
  compare extracted frames of both agenda slides against reference slides 3–4:
  inverted palette, layout, footer rule, bottom-right numbers 3/4, arrow shape,
  position, and shade (settle the design open question: `m.BLUE` vs `BLUE_A`);
  verify the frames match the reference except for the number corner and the
  chosen arrow shade.
- [x] 3.2 Run the repo-wide static checks `uv run ruff check .`,
  `uv run ruff format --check .`, and `uv run pyrefly check` and confirm zero
  errors.

## 4. Intro title slide entrance

- [x] 4.1 Remove the `FadeIn` entrance from the intro title slide in
  `src/wlceb3dgs_hpg2026_manim/intro.py` (static `add` plus no-op hold, design
  D9), re-render with `uv run task intro-build`, and confirm two slides are
  produced with a static first slide; confirm `uv run ruff check .`,
  `uv run ruff format --check .`, and `uv run pyrefly check` pass.

## Workflow follow-up

- Present the deck with `uv run task default` and confirm it plays the intro
  presentation, then the agenda, with a hard cut at the boundary.
- Archive the change once the project's review requirements are satisfied.