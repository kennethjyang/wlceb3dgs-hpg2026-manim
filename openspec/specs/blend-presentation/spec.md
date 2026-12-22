# blend-presentation Specification

## Purpose

Recreates the reference deck's blend-kernel slides (reference slides 9 and
13) as a ManimCE/manim-slides module: one auto-playing slide that builds the
diagram in sequence, a rejection-overlay slide reached by a presenter click,
a blank-card handoff that hides the scene cut from the pipeline module,
theme-derived colors, and defined incremental build behavior.

## Requirements

### Requirement: Blend kernel slide content

Slide 9 SHALL present the title "Faster-GS's blend kernel" and a diagram of
the reference slide 9 layout: photo crops, selection and inscribed squares,
funnel lines, splat ovals, memory cylinders and the stage captions.

#### Scenario: Final diagram

- **WHEN** the slide 9 build completes
- **THEN** the diagram shows a cropped bicycle photo with faded edges, an
  orange selection square around a section of it, funnel lines pushing right
  to an enlarged 16x16 square, the caption "16 x 16 thread block is assigned
  to 16 x 16 pixel tile" above it, overlapping translucent ovals covering
  square, a blue black-outlined "Thread Block Shared Memory"
  cylinder and a "GPU DRAM" cylinder with an arrow from DRAM up to
  shared memory, the Stage 1 caption "16 x 16 threads
  collaboratively fetch 256 splats from DRAM", the Stage 2 caption "Each
  thread renders 1 pixel using fetched splats", a smaller square inscribed
  in the 16x16 square, a line expanding right through the shared-memory
  cylinder to a right-hand square, and the cropped image of the same region
  covered by the selection square inside it, with slide number 9 in the
  bottom-right corner

### Requirement: Sequential step build within one slide

Slide 9 SHALL build in this order with no slide boundary between steps:
first the title and the faded-edge crop fade in together; then the selection
square is drawn; then the funnel lines and ovals, then the enlarged square
and its caption; then the cylinders, a DRAM-to-shared-memory arrow and the
Stage 1 caption; then the Stage 2 caption, the inscribed smaller square,
the expanding right line and the right-hand crop square. The steps SHALL
play sequentially in the slide's single video, in the order above.

#### Scenario: Step order

- **WHEN** slide 9 plays
- **THEN** the elements appear in the order above, each step following the
  previous one without a key press

### Requirement: Blank-card handoff hides the scene cut

The pipeline show's final segment SHALL wipe its content out to a
full-frame blank card in the reference palette's white and
auto-advance, and the blend module's first frame SHALL be that blank
frame, so the player's hard cut from the pipeline show is invisible.
Slide 9's opening content SHALL fade in from the blank frame without a
key press.

#### Scenario: Hidden cut

- **WHEN** the presenter clicks on the pipeline slide and playback advances
  to the blend module
- **THEN** the pipeline slide wipes to the blank white card, the show
  auto-advances, the hard cut lands on slide 9's blank first frame without a
  visible jump, and the build's first step fades in automatically

Slide 10 SHALL overlay the completed slide 9 diagram with a red box
filled with the reference palette's white, reading "Processed, but no
contribution to pixel, so rejected." with "no contribution" and
"rejected." in bold, and red arrows pointing at the three ovals that do
not touch the inscribed smaller square.

#### Scenario: Overlay

- **WHEN** the presenter advances to slide 10 with a `next_slide` click
- **THEN** the red box, its text and the three red arrows are drawn over the
  finished diagram, with the slide number 10 in the bottom-right corner

The selection square, funnel lines and inscribed square SHALL use the
reference palette's yellow; the ovals SHALL use a per-oval cycle of the
reference palette's blue, yellow and green (the non-touching ovals are
green, blue, yellow in order); the cylinder fills SHALL use the
reference palette's blue; the cylinder outlines SHALL use black; the
overlay box, its text and its arrows SHALL use the reference palette's
rejection red; cylinder labels SHALL use white for contrast. The
module SHALL NOT hardcode reference hex values: every color SHALL come
from the shared reference palette, and no theme plugin SHALL be applied
to the scene.

#### Scenario: Themed palette

- **WHEN** the scene is rendered
- **THEN** every diagram stroke and fill resolves to a color from the
  shared reference palette

### Requirement: Baked crop assets

The faded-edge crop and the region crop SHALL be repo-local PNG assets
cropped from the bicycle photo in `assets/`, with the edge fade baked into
the alpha channel rather than drawn with overlay mobjects at render time.

#### Scenario: Asset usage

- **WHEN** slide 9 renders
- **THEN** the left panel shows the faded-edge crop asset and the right-hand
  square shows the region crop asset

### Requirement: Incremental build and deck playback

A go-task named `blend-build` SHALL render the blend module with
manim-slides into `slides/blend.json` and `media/blend/`, skipping the
render when outputs are up to date. The default present task SHALL present
all shows in deck order with the blend presentation last, after the pipeline
presentation.

#### Scenario: Incremental render

- **WHEN** the task runs with unchanged sources
- **THEN** the manifest and per-slide videos exist and a subsequent run
  skips the render step

### Requirement: Rounded diagram square outlines
The selection square, enlarged 16x16 square, inscribed smaller square, and right-hand rendered square on presentation slides 9/10 SHALL have visibly rounded corners. The rejection overlay on slide 10 SHALL remain rectangular.

#### Scenario: Rounded diagram outlines
- **WHEN** presentation slides 9 and 10 render
- **THEN** all four orange diagram square outlines have rounded corners while the red rejection overlay remains rectangular

### Requirement: Hidden cut into throughput presentation
After the completed slide 10 overlay is held, the blend module SHALL wipe its content to a full-frame blank white card and automatically advance into the throughput module. The throughput module's first frame SHALL be that same blank white frame, and its slide 11 title and equation SHALL begin drawing automatically.

#### Scenario: Blend-to-throughput handoff
- **WHEN** the presenter advances past the completed slide 10 overlay
- **THEN** the blend content wipes to a blank white card, playback advances automatically, and the throughput title and equation build from the identical blank frame without a visible scene-cut jump

### Requirement: Blue and green oval cycle only
The ovals in the 16 x 16 box on presentation slides 9/10 SHALL use only the
reference palette's blue and green. The touching ovals SHALL cycle blue, green,
blue, green, blue, green; the non-touching ovals SHALL be green, blue, green
in order. No oval SHALL use the palette's yellow.

#### Scenario: Oval colors on slides 9 and 10
- **WHEN** presentation slides 9 and 10 render
- **THEN** every oval in the 16 x 16 box is blue or green and none is yellow

### Requirement: Ovals render beneath connector lines
On presentation slides 9/10, the ovals in the 16 x 16 box SHALL render beneath
the funnel lines coming off the leftmost square and the right-hand connector
lines, while the square outlines stay on top. The ovals SHALL sit at a lower
z-order than the connector lines.

#### Scenario: Connector lines cross over ovals
- **WHEN** the funnel and right-hand connector lines cross the ovals
- **THEN** the lines are drawn over the ovals and the square outlines remain
  above both
