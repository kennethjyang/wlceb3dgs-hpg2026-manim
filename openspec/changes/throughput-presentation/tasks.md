# Tasks

## 1. Shared diagram updates

- [x] 1.1 Replace the four orange square outlines on presentation slides 9/10 with rounded rectangles while preserving geometry and leaving the rejection overlay rectangular; verify by rendering and visually inspecting slides 9 and 10.
- [x] 1.2 Replace the end of the blend scene with a full-frame white-card wipe and automatic advance; verify that its final frame is blank white and that playback advances without a presenter click.

## 2. Throughput scene

- [x] 2.1 Create the throughput scene and compile the duration equation through Typst to a vector SVG asset; verify that Manim imports the SVG and that the equation's text and fractions render correctly.
- [x] 2.2 Build slide 11 in the order title, Typst equation, then reference-15 arrows and profiling/spec-sheet labels, using the enlarged centered layout and bottom-right slide number 11; verify each animation order and the completed frame without copying the compressed reference spacing.
- [x] 2.3 Call `next_slide()` without `auto_next` to advance to slide 12, shifting the equation upward while transforming the labels and arrows into Stage 1/Stage 2 content; verify that playback waits for the presenter and that the slide number changes to 12, then inspect intermediate frames for overlap.
- [x] 2.4 Fade in the shared-memory and GPU DRAM blocks, connecting arrow, stage captions, and rounded rendered square using shared blend helpers/assets and the reference palette; verify the completed slide 12 against reference slide 16.
- [x] 2.5 Remove the throughput font pin: drop `FONT = "serif"` from `throughput.py` so `Text` uses Manim's default, and remove the `Liberation Serif` pin from the Typst equation source; verify slide 11 and 12 still render.

## 3. Deck integration

- [x] 3.1 Add the incremental `throughput-build` go-task and include `throughput` after `blend` in default presentation and offline HTML tasks; verify the task generates `slides/throughput.json` and media and that both task command lists have the required order.
- [x] 3.2 Run `uv run ruff check .`, `uv run ruff format --check .`, and `uv run pyrefly check`; verify all three complete without errors.
- [x] 3.3 Render the blend and throughput shows and inspect the automatic cross-module handoff, presenter-controlled slide 11→12 transition, completed slides, and rounded squares; verify desktop playback where practical and inspect the offline HTML next-slide configuration.
