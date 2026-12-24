# Spec Delta

## Purpose

Presents reference slide 17 as display slide 13, contrasting theoretical and
actual blend-kernel throughput for the three rendered datasets with the same
sequential chart animation used by the results presentation.

## ADDED Requirements

### Requirement: Motivation chart content
Display slide 13 SHALL show the title “Blend kernel has ≥2x less throughput
than theoretical”, the y-axis label “Hz (higher is better)” verbatim from the
reference deck, a subtitle “RTX 2070 Super”, and grouped bars for Mip-NeRF 360,
Tanks & Temples and Deep Blending. Theoretical and Actual bar heights SHALL use
1314.06/530.79, 1262.63/533.33 and 1795.33/656.17 respectively, with y-axis
ticks 0, 500, 1000, 1500 and 2000. The legend SHALL identify Theoretical and
Actual.

#### Scenario: Chart values and labels
- **WHEN** display slide 13 is rendered
- **THEN** each dataset shows its two reference values, the axis and legend
  labels match the reference, and the slide number 13 appears in the
  bottom-right corner

### Requirement: Motivation chart animation
The slide SHALL draw its title and number first, then reveal chart axes,
gridlines and labels, then grow all bars upward from their baselines, and then
reveal the legend. These phases SHALL occur without a presenter-controlled
slide boundary between them.

#### Scenario: Results-style chart phases
- **WHEN** display slide 13 plays
- **THEN** title and number appear, chart structure and text appear, bars grow
  individually from their baselines, and the legend appears in that order

### Requirement: Motivation chart colors and data provenance
Theoretical bars SHALL use the reference chart navy and Actual bars the
reference chart orange. The values SHALL be kept as module constants with a
comment identifying the reference deck's embedded chart object as their source,
and scene source SHALL NOT contain literal hex colors.

#### Scenario: Reference palette and data
- **WHEN** display slide 13 renders
- **THEN** Theoretical and Actual resolve to the shared palette's navy and
  orange and the chart constants identify their reference-deck source

### Requirement: Motivation build and section handoff
The `motivation` show SHALL have an isolated incremental build at 1920×1080.
After display slide 13 is held, the scene SHALL wipe to a full-frame black blank
card and auto-advance so the hard cut into the next dark agenda scene is
hidden.

#### Scenario: Hidden cut into the agenda return
- **WHEN** the presenter advances past display slide 13
- **THEN** the chart wipes to the black card, playback advances automatically,
  and the next scene begins from the identical dark frame

#### Scenario: Incremental motivation render
- **WHEN** the motivation build runs with unchanged sources and outputs
- **THEN** its existing manifest and per-slide videos are reused without
  rendering again
