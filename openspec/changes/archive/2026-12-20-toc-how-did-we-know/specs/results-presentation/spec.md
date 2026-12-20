# Spec Delta

## ADDED Requirements

### Requirement: Results closing black-card transition
After slide 6 is held for the presenter, the results presentation SHALL wipe
its content to a full-frame black blank card - the inverted agenda palette's
background color - and auto-advance when its video ends, so the hard cut into
the agenda-return slide is hidden.

#### Scenario: Auto-advance into the agenda return
- **WHEN** the black-card slide finishes playing
- **THEN** the player advances automatically to the agenda-return slide
  without a visible cut or further interaction

## MODIFIED Requirements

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