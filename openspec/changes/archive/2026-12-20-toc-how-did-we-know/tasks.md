# Tasks

## 1. New agenda-return scene

- [x] 1.1 Add the `toc_how_did_we_know` scene to `src/wlceb3dgs_hpg2026_manim/toc.py`:
      apply the inverted theme, build the agenda card with `build_agenda(7,
      foreground, arrow_target=1)`, add all its mobjects and hold with
      `self.wait()`, then `self.next_slide(auto_next=True)` and wipe the agenda
      to a full-frame white card (slightly oversized, as in `toc`).
      Verify: `uv run ruff check .` and `uv run pyrefly check` pass; rendering
      the scene produces `slides/toc_how_did_we_know.json` with two slide
      entries (the static hold and the white-page wipe).

## 2. Results closing transition

- [x] 2.1 In `src/wlceb3dgs_hpg2026_manim/results.py`, after slide 6's
      `self.wait()`, add `self.next_slide(auto_next=True)` and wipe
      `slide_6` to a full-frame black blank card built from the palette's
      `Foreground Color`, slightly oversized.
      Verify: `uv run ruff check .` and `uv run pyrefly check` pass; rendering
      `results` yields a final segment in `slides/results.json` whose last
      frame is fully black.

## 3. Build and present wiring

- [x] 3.1 In `Taskfile.yml`, add a `toc_how_did_we_know-build` task mirroring
      `toc-build` (sources, generates, status check, render command into
      `media/toc_how_did_we_know`), add it to `default` deps, and present
      `intro toc results toc_how_did_we_know pipeline` in that order, and
      remove the `START` slide-jump flag from `default` (manim-slides' `--sasn`
      is per-scene, so START never reached past the intro; user decision).
      Verify: `uv run task --list` shows the new task;
      `uv run task toc_how_did_we_know-build` renders the manifest and
      per-slide videos and skips on an immediate re-run.

## 4. Integration check

- [x] 4.1 Render the touched scenes and check the deck end to end: the recap
      slide shows title, items, arrow on item 2 and number 7 bottom-right on
      black; the black card's last frame matches the recap's first frame so no
      cut is visible; the default task's present command lists all five
      scenes in the new order and carries no slide-jump flag.
      Verify: rendered frames inspected (still or video) and the manifest
      slide counts match tasks 1.1 and 2.1.

## 5. Fade-in entrances

- [x] 5.1 Fade the agenda-return text in after the black-card cut and the
      pipeline chrome in after the white-page cut; amend the artifacts,
      including the pipeline-slide change's "Build animation" requirement.
      Verify: `uv run ruff check .`, `uv run ruff format --check .` and
      `uv run pyrefly check` pass; both scenes re-render; the recap's first
      frame is pure black and the pipeline's is pure white, each with its
      text present in a later frame; manifests still list 2 and 1 slides.