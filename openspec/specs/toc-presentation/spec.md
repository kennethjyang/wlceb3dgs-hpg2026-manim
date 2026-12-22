# toc-presentation Specification

## Purpose

Defines the agenda ("In this talk…") slides of the HPG presentation, their inverted
section-contrast palette, section-marker arrow behavior, and their build and
playback workflow.

## Requirements

### Requirement: Agenda slide content
The agenda presentation SHALL reproduce the source agenda slides: a centered title
"In this talk…" and three left-aligned numbered items "1. How much faster?",
"2. How did we know we could do that?", and "3. What did we do?".

#### Scenario: First agenda slide content
- **WHEN** the first agenda slide is reached
- **THEN** it shows the title and the three numbered items listed above, with no section arrow

#### Scenario: Second agenda slide content
- **WHEN** the second agenda slide is reached
- **THEN** it shows the same title and the same three numbered items as the first agenda slide

### Requirement: Agenda slide layout
The agenda slides SHALL place the title horizontally centered near the top of the
frame, the numbered items left-aligned below it with generous vertical spacing, and
a thin horizontal rule spanning the full bottom edge of the frame.

#### Scenario: Source-faithful layout
- **WHEN** an agenda slide is viewed
- **THEN** its title is centered at the top, its items are left-aligned below, and a thin rule runs across the bottom edge, as in the source slides

### Requirement: Inverted dark palette
The agenda slides SHALL use explicit reference colors on purpose for
contrast: a black background with white foreground text, against the
white-background light palette of the opening slides. No theme plugin
SHALL be applied to the scene.

#### Scenario: Contrast against the opening slides
- **WHEN** the agenda presentation is rendered
- **THEN** both agenda slides use a black background and white text, the
  inverse of the opening slides' palette

### Requirement: Slide numbering
The first agenda slide SHALL display `3` and the second agenda slide SHALL display
`4`, both in the bottom-right corner, matching the corner the opening slides use.

#### Scenario: Agenda slide numbers
- **WHEN** the agenda presentation is viewed
- **THEN** the first agenda slide shows `3` and the second shows `4`, each in the bottom-right corner

### Requirement: Section marker arrow
The second agenda slide SHALL display a filled block arrow pointing at
the first item ("How much faster?"), drawn in after that slide appears,
colored with the reference deck's blue (the blue used by the reference
agenda arrow). The first agenda slide SHALL have no arrow.

#### Scenario: Arrow absent on first agenda slide
- **WHEN** the first agenda slide is reached
- **THEN** no arrow appears anywhere on the slide

#### Scenario: Arrow drawn on second agenda slide
- **WHEN** the second agenda slide is reached
- **THEN** a block arrow in the reference deck's blue is drawn in beside
  the first item, pointing left at "How much faster?"

### Requirement: Hard cut from the opening slides
Advancing from the black transitional slide to the first agenda slide SHALL be a hard cut with no transition animation at the boundary, triggered automatically when the black transitional slide finishes playing.

#### Scenario: Boundary playback
- **WHEN** the black transitional slide finishes playing
- **THEN** the hard cut reveals the first agenda slide without a wipe or fade, and its title and items draw in without further interaction

### Requirement: 1080p rendering
The agenda presentation SHALL be rendered at 1920×1080 resolution.

#### Scenario: High-quality render
- **WHEN** the agenda presentation is built
- **THEN** its rendered slides are 1920×1080

### Requirement: Isolated scene builds
The agenda scene SHALL use its own intermediate build folder, separate from the
opening slides', so the two scenes can be built concurrently without sharing
intermediate files.

#### Scenario: Parallel scene builds
- **WHEN** the agenda scene and the opening scene are built concurrently
- **THEN** each scene writes only to its own intermediate folder

### Requirement: Incremental build and deck playback
The default build-and-play command SHALL skip an up-to-date agenda rebuild,
rebuild when its source changes, and present the opening presentation, agenda
presentation, results presentation, agenda-return presentation and pipeline
presentation in order.

#### Scenario: Unchanged source
- **WHEN** the default command is run again without an agenda source change
- **THEN** the existing agenda build is reused and the deck opens at the opening presentation

#### Scenario: Changed source
- **WHEN** the agenda source changes
- **THEN** the agenda presentation is rebuilt before the deck is presented

#### Scenario: Start at a slide
- **WHEN** the default command is run
- **THEN** playback starts at the opening presentation's first slide and the
  command accepts no slide number

### Requirement: Agenda text entrance
The first agenda slide SHALL draw in its title and three agenda items after the hard cut rather than appearing fully formed.

#### Scenario: Text drawn after cut
- **WHEN** the first agenda slide is reached after the hard cut
- **THEN** the title and three agenda items draw in on the black background

### Requirement: Agenda closing white-page transition
After the section arrow is drawn in on the second agenda slide, the scene SHALL wait at a
slide boundary for the presenter. The slide after that boundary pushes the agenda content
off to a full-frame white page and SHALL auto-advance when its video ends, hard-cutting to
the first results slide so that its title draws in without interaction.

#### Scenario: Presenter-controlled boundary
- **WHEN** the second agenda slide finishes drawing its arrow
- **THEN** playback waits for the presenter before any white page appears

#### Scenario: Auto-advance into results
- **WHEN** the white-page slide finishes playing
- **THEN** the player advances automatically to the first results slide and its title draws in without further interaction

### Requirement: Mid-talk agenda return slide
After the results presentation, the deck SHALL show the agenda again as
its own scene, reproducing reference slide 7: the same centered title
"In this talk…" and the same three numbered items on the explicit black
background, a filled block arrow in the reference deck's blue pointing
left at the second item, the slide number 7 in the bottom-right corner,
and the full-width bottom rule.

#### Scenario: Slide content when reached
- **WHEN** the agenda-return slide is reached after the results presentation
- **THEN** it shows the title, the three numbered items, a block arrow
  beside the second item pointing left at it, the number 7 in the
  bottom-right corner, and the bottom rule, on the black background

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
