# Spec Delta

## ADDED Requirements

### Requirement: Mid-talk agenda return slide
After the results presentation, the deck SHALL show the agenda again as its own
scene, reproducing reference slide 7: the same centered title "In this talk…"
and the same three numbered items on the inverted black background, a filled
block arrow in the theme's primary blue pointing left at the second item, the
slide number 7 in the bottom-right corner, and the full-width bottom rule.

#### Scenario: Slide content when reached
- **WHEN** the agenda-return slide is reached after the results presentation
- **THEN** it shows the title, the three numbered items, a block arrow beside
  the second item pointing left at it, the number 7 in the bottom-right
  corner, and the bottom rule, on the black background

### Requirement: Agenda-return fade-in entrance
When the cut from the black transitional card lands on the agenda-return
scene, the black background SHALL already be visible - matching the card's
last frame - and the title, items, arrow, slide number and rule SHALL fade
in, after which the slide holds at a boundary until the presenter advances.

#### Scenario: Fade in after the cut
- **WHEN** the cut from the black transitional card lands on the agenda-return
  slide
- **THEN** the black background is visible, the content fades in, and
  playback then waits for the presenter before any transition

### Requirement: Agenda-return closing white-page transition
After the presenter advances from the agenda-return slide, the scene SHALL push
its content off to a full-frame white page and auto-advance when its video
ends, hard-cutting to the first pipeline slide.

#### Scenario: Auto-advance into pipeline
- **WHEN** the white-page slide finishes playing
- **THEN** the player advances automatically to the pipeline presentation
  without further interaction

### Requirement: Agenda-return scene build
The agenda-return scene SHALL use its own go-task build, rendering with
manim-slides at 1920×1080 into its own manifest and media directory separate
from the other scenes', and SHALL skip the render when its outputs are up to
date.

#### Scenario: Incremental render
- **WHEN** the build task runs with unchanged sources
- **THEN** the manifest and per-slide videos exist and a subsequent run skips
  the render step

## MODIFIED Requirements

### Requirement: Incremental build and deck playback
The default build-and-play command SHALL skip an up-to-date agenda rebuild,
rebuild when its source changes, and present the opening presentation, agenda
presentation, results presentation, agenda-return presentation and pipeline
presentation in order.

#### Scenario: Unchanged source
- **WHEN** the default command is run again without an agenda source change
- **THEN** the existing agenda build is reused and the deck opens at the
  opening presentation

#### Scenario: Changed source
- **WHEN** the agenda source changes
- **THEN** the agenda presentation is rebuilt before the deck is presented

#### Scenario: Start at a slide
- **WHEN** the default command is run
- **THEN** playback starts at the opening presentation's first slide and the
  command accepts no slide number