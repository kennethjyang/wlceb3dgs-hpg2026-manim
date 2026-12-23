# Spec Delta

## Purpose

Presents reference slides 29–30 as display slides 21–22, showing how frame-time
improvement changes with render batch size and then zooming the same data into
the narrow 14–16% range.

## ADDED Requirements

### Requirement: Batch-size line chart content
Display slide 21 SHALL show the title “% improved frame time over Faster-GS”,
three dataset lines over batch sizes 32 through 256 in steps of 32, the x-axis
label “Number of splats processed per batch”, the y-axis label “% improvement
over Faster-GS (higher is better)”, a 0–18 y-axis, a dataset legend and display
number 21 in the bottom-right corner.

#### Scenario: Full-range batch chart
- **WHEN** display slide 21 is rendered
- **THEN** all three lines contain the reference values at all eight batch
  sizes, the initial axis is 0–18, a legend identifies the datasets, and the
  slide number is 21

### Requirement: Batch chart data provenance
The three line series SHALL use the embedded reference values at batch sizes 32,
64, 96, 128, 160, 192, 224 and 256, kept as module constants with a comment
identifying the reference deck's embedded batch-size chart object as their
source. The initial y-axis ticks SHALL be 0, 3, 6, 9, 12, 15 and 18.

#### Scenario: Reference batch values
- **WHEN** display slide 21 is inspected
- **THEN** Mip-NeRF 360 contains 10.07, 13.13, 13.97, 14.61, 15.61, 15.78, 15.53,
  15.62; Tanks & Temples contains 9.58, 12.33, 13.18, 13.80, 14.80, 15.00, 14.81,
  14.96; Deep Blending contains 10.08, 13.09, 13.81, 14.34, 15.31, 15.22, 14.96,
  15.05 in batch-size order
### Requirement: Batch chart entrance animation
The batch chart SHALL draw its title and axes first, then write its labels and
legend, and then draw the three dataset lines in sequence without an intervening
presenter-controlled slide boundary.

#### Scenario: Line chart entrance
- **WHEN** display slide 21 plays
- **THEN** title, chart structure, labels, legend and dataset lines appear in
  that order

### Requirement: Zoomed second batch slide
The presenter-controlled boundary after display slide 21 SHALL advance to
display slide 22 using the same three datasets and batch-size values. The
y-axis SHALL transform to a 14–16% range with ticks 14, 14.5, 15, 15.5 and 16,
the lines SHALL transform to the zoomed coordinates, the title and legend SHALL
remain, and display number 22 SHALL replace 21.

#### Scenario: Zoom into improvement plateau
- **WHEN** the presenter advances from display slide 21
- **THEN** display slide 22 preserves all line data and labels while showing
  the 14–16% axis, transformed line positions and slide number 22

### Requirement: Batch chart palette and provenance
The three dataset lines SHALL use the shared palette's chart navy, chart orange
and chart yellow in reference-legend order. Values SHALL be module constants
with a comment identifying the reference deck's embedded batch-size chart object
as their source, and scene source SHALL NOT contain literal hex colors.

#### Scenario: Batch series colors
- **WHEN** either batch slide renders
- **THEN** Mip-NeRF 360, Tanks & Temples and Deep Blending resolve to navy,
  orange and yellow respectively from the shared palette

### Requirement: Batch build and section handoff
The `batch` show SHALL have an isolated incremental build at 1920×1080. After
display slide 22 is held, it SHALL wipe to a full-frame white blank card and
auto-advance into the next light contribution checklist.

#### Scenario: Hidden cut after the zoomed batch chart
- **WHEN** the presenter advances past display slide 22
- **THEN** the zoomed chart wipes to white and the next checklist begins from
  the identical blank frame

#### Scenario: Incremental batch render
- **WHEN** the batch sources and outputs are unchanged
- **THEN** the batch build reuses its existing manifest and per-slide videos
