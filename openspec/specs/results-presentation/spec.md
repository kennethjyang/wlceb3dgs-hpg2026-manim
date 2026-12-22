# results-presentation Specification

## Purpose

Recreates the reference deck's two results slides - the dual-GPU rendering
FPS comparison and the bit-identical output proof - as a ManimCE/manim-slides
module, with data traceable to the metrics spreadsheet, theme-derived colors,
and a defined animation sequence.

## Requirements

### Requirement: Faster rendering FPS slide content
Slide 5 SHALL present the title "Faster rendering FPS" and two bar charts
labeled "RTX 4090" and "RTX 2070 Super", each with five method bars (3DGS,
TC-GS, FlashGS, Faster-GS, Ours), y-axis tick labels with gridlines, and
45-degree rotated category labels. Bar heights SHALL be proportional to the
charted FPS values.

#### Scenario: Chart values
- **WHEN** the slide renders
- **THEN** the 4090 chart shows 189, 285.0, 774.2, 937.4 and 1111.6 and the
  2070 Super chart shows 88, 133.0, 334.1, 390.5 and 513.8 for 3DGS, TC-GS,
  FlashGS, Faster-GS and Ours respectively

### Requirement: Chart data provenance
Bar values SHALL be the numbers from the "Teaser" sheet of
`SCEB3DGS paper metrics.ods`, kept in the module as constants with a comment
citing the sheet. Percentage labels SHALL be computed from the same
constants (Ours versus Faster-GS), not transcribed separately.

#### Scenario: Percentage derivation
- **WHEN** the annotation is built
- **THEN** the 4090 chart shows +19% (from 1111.6/937.4) and the 2070 Super
  chart shows +32% (from 513.8/390.5)

### Requirement: Sequential chart animation within one slide
The slide SHALL draw in its title first, then animate the two charts in
three sequential phases: axes (ticks, gridlines, axis lines, category
labels, subtitles); then all bars growing up from the x-axis, each bar on
its own baseline-anchored animation rather than a group scale; then the
arrows and percentage labels drawn in. Both charts SHALL animate together
within each phase, and no next-slide boundary SHALL occur inside the slide.

#### Scenario: Phase order
- **WHEN** the slide plays
- **THEN** the title draws in, then axes appear, then the bars grow
  individually, then arrows and percentages appear, in that order, with
  both charts synchronized at every phase

### Requirement: Theme-derived chart colors
Chart colors SHALL come from the reference deck's chart palette: the
chart navy for the baseline bars and the chart green for the Ours bar,
arrows and percentage labels. Chart hex values SHALL be defined only in
the shared reference palette, not in the scene module.

#### Scenario: Themed palette
- **WHEN** the scene is rendered
- **THEN** baseline bars resolve to the reference chart navy and the
  Ours bar, arrows and percentages resolve to the reference chart green

### Requirement: Bit-identical slide content
Slide 6 SHALL be static and present the title "Bit-identical output!",
the bicycle render photo centered, a vertical split line, and two label
boxes reading "Faster-GS / PSNR: 27.52" and "Ours / PSNR: 27.52". The
photo SHALL be a repo-local asset; the title, split line, label boxes
and on-image text SHALL be manim primitives, with on-image text in
white for contrast against the black 50%-opacity label boxes, matching
the reference deck's slide-6 boxes.

#### Scenario: Static reveal
- **WHEN** the transition completes
- **THEN** the slide shows fully formed static content with no further
  animation before the presenter advances

### Requirement: Wipe transition between the results slides
A wipe transition in the same direction as the intro module's wipe SHALL
reveal slide 6 from slide 5.

#### Scenario: Wipe
- **WHEN** slide 5 finishes its animations
- **THEN** a wipe moves the outgoing charts away and reveals the
  bit-identical slide

### Requirement: Results slide numbering
The results slides SHALL display slide numbers 5 and 6 in the bottom-right
corner, consistent with the existing intro and agenda modules.

#### Scenario: Numbered slides
- **WHEN** either results slide renders
- **THEN** it shows its number (5 or 6) in the bottom-right corner

### Requirement: Incremental build and deck playback
A go-task named `results-build` SHALL render the results module with
manim-slides into `slides/results.json` and `media/results/`, skipping the
render when outputs are up to date. The default present task SHALL present the
opening, agenda, results, agenda-return and pipeline presentations in order.

#### Scenario: Incremental render
- **WHEN** the task runs with unchanged sources
- **THEN** the manifest and per-slide videos exist and a subsequent run skips
  the render step

#### Scenario: Start at a slide
- **WHEN** the default task is run
- **THEN** playback starts at the opening presentation's first slide and the
  task accepts no slide number

### Requirement: Results closing black-card transition
After slide 6 is held for the presenter, the results presentation SHALL
wipe its content to a full-frame explicit black blank card and
auto-advance when its video ends, so the hard cut into the agenda-return
slide is hidden.

#### Scenario: Auto-advance into the agenda return
- **WHEN** the black-card slide finishes playing
- **THEN** the player advances automatically to the agenda-return slide
