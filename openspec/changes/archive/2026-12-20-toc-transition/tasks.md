# Tasks

## 1. Intro black transition

- [x] 1.1 Add a full-frame black transitional slide after slide 2 in `src/wlceb3dgs_hpg2026_manim/intro.py`, using a wipe from the second-slide group to the black rectangle and a new slide boundary; verify with `uv run task intro-build` that the expected slide files are produced and the transition ends on black.
- [x] 1.2 Run `uv run ruff check src/wlceb3dgs_hpg2026_manim/intro.py` and `uv run ruff format --check src/wlceb3dgs_hpg2026_manim/intro.py` and confirm both pass.
- [x] 1.3 Mark the black transitional slide `auto_next` in `src/wlceb3dgs_hpg2026_manim/intro.py` so the hard cut into the agenda and its text draw-in happen automatically; verify with `uv run task intro-build` (slide 3 `auto_next` true in the manifest) and a `present --start-at 1,3` run that the agenda draws in without a key press.

## 2. Agenda text entrance

- [x] 2.1 Update the first agenda slide in `src/wlceb3dgs_hpg2026_manim/toc.py` to keep the number and footer rule static and draw the title and three agenda items after the hard cut, leaving slide 4 unchanged; verify with `uv run task toc-build` and extracted frames that the new entrance and unchanged slide 4 render correctly.
- [x] 2.2 Run `uv run ruff check src/wlceb3dgs_hpg2026_manim/toc.py` and `uv run ruff format --check src/wlceb3dgs_hpg2026_manim/toc.py` and confirm both pass.

## 3. Integration verification

- [x] 3.1 Run `uv run pyrefly check` and confirm zero errors across the changed scenes.
- [x] 3.2 Run `uv run task default` and verify the full sequence: slide 2 wipes to black, the hard cut reveals the agenda background, slide 3 text draws in, and slide 4 remains unchanged.
