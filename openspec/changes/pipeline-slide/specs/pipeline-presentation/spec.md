# Spec Delta

## Purpose

Defines the pipeline-runtime slide show of the HPG presentation: the content,
theming, layout, and build animation of reference slide 8 ("Blend stage takes
a while"), which introduces the blend-kernel section.

## ADDED Requirements

### Requirement: Pipeline slide content

The pipeline presentation SHALL reproduce reference slide 8: a centered title
"Blend stage takes a while"; a horizontal pipeline bar containing four labeled
blocks "Preprocess", "Sort", "Distribute", and "Blend" sized proportionally to
stage cost (Blend widest, Sort narrowest); and a right-pointing block arrow
labeled "Render pipeline runtime" spanning the pipeline width beneath the bar.

#### Scenario: Slide content when reached

- **WHEN** the pipeline slide is reached after its build animations
- **THEN** it shows the title, the four-block pipeline bar, and the labeled
  arrow, as in the reference slide

#### Scenario: Proportional block widths

- **WHEN** the pipeline bar is viewed
- **THEN** the Blend block is the widest, Sort the narrowest, and Distribute
  wider than Sort, matching the reference proportions

### Requirement: Theme-derived colors

The pipeline presentation SHALL derive all colors from the applied Karma Light
HC theme palette, with no hardcoded reference-presentation hexes: strokes from
the theme's dark blue rung, block fills from a lighter rung, the arrow fill
lighter than the block fills, block labels in the palette background color, and
title, arrow label, and slide number in the palette foreground color.

#### Scenario: No reference hexes in source

- **WHEN** the pipeline scene module is inspected
- **THEN** every color traces to the applied theme palette or its `apply_theme`
  overrides, with no literal reference-deck hex codes

#### Scenario: Arrow reads lighter than blocks

- **WHEN** the rendered slide is viewed
- **THEN** the arrow fill reads lighter than the block fills, and block labels
  are legible against their fills

### Requirement: Slide numbering

The pipeline slide SHALL display `8` in the bottom-right corner, matching the
project-wide slide-number placement rule.

#### Scenario: Number placement

- **WHEN** the pipeline slide is viewed
- **THEN** the number `8` appears in the bottom-right corner

### Requirement: Build animation

The pipeline slide SHALL animate in as follows: the four blocks draw in
sequentially from left to right, each with a border-then-fill draw-in; after
the fourth block completes, the arrow draws in with the same treatment. The
title and slide number SHALL be present without entrance animation.

#### Scenario: Sequential block entrance

- **WHEN** the slide is played back
- **THEN** Preprocess, Sort, Distribute, and Blend draw in one after another
  from left to right, never concurrently

#### Scenario: Arrow after blocks

- **WHEN** the fourth block's draw-in completes
- **THEN** the arrow begins its draw-in, and no block animation overlaps the
  arrow's

### Requirement: Show and build wiring

The pipeline slide SHALL ship as a manim-slides show `pipeline` built by a
go-task task mirroring the existing per-show tasks, and included in the
default presentation order after the intro and agenda shows.

#### Scenario: Taskfile builds the show

- **WHEN** the pipeline build task runs
- **THEN** it renders the `pipeline` scene to the per-show media directory and
  produces the manim-slides manifest alongside `slides/intro.json` and
  `slides/toc.json`

#### Scenario: Present order includes the show

- **WHEN** the default presentation task runs
- **THEN** the intro, agenda, and pipeline shows play back-to-back in that order