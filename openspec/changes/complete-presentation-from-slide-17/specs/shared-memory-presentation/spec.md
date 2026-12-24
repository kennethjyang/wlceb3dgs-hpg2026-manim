# Spec Delta

## Purpose

Presents reference slide 32 as display slide 24, diagramming how the original
shared-memory layouts are rearranged into optimized structures without carrying
the reference deck's off-slide presenter notes into the presentation.

## ADDED Requirements

### Requirement: Optimized shared-memory content
Display slide 24 SHALL show the title “Optimized shared-memory structures”, six
labeled vertical stacks, a blue right-pointing arrow between the original and
optimized groups, and display number 24 in the bottom-right corner.

#### Scenario: Before-and-after stack diagram
- **WHEN** display slide 24 is rendered
- **THEN** the title, six stacks, arrow and slide number 24 are visible

### Requirement: Original shared-memory stacks
The left group SHALL show “128-bit 4D float” over “Conic + Opacity” with four
cells, “64-bit 2D float” over “Position” with two cells, and “96-bit 3D float”
over “Color” with three cells and red bit-width text.

#### Scenario: Original stack layouts
- **WHEN** display slide 24 is rendered
- **THEN** the three original stacks have four, two and three cells respectively,
  the required data labels and the red 96-bit text

### Requirement: Optimized shared-memory stacks
The right group SHALL show 128-bit 4D float stacks labeled “Conic + Opacity”,
“Position + Bounding Box” and “Color + Padding”. The last two SHALL include the
reference green bounding-box/padding cells and the final dashed padding cell.

#### Scenario: Optimized stack layouts
- **WHEN** display slide 24 is rendered
- **THEN** the optimized stacks show the required labels, green additions and
  dashed padding cell

### Requirement: Shared-memory diagram entrance
The stacks SHALL draw in from left to right, followed by the blue transformation
arrow and the right-hand optimized stacks and labels, without a presenter-
controlled slide boundary inside the diagram.

#### Scenario: Left-to-right stack build
- **WHEN** display slide 24 plays
- **THEN** the left stacks appear first, then the arrow and optimized right
  stacks, with no intermediate next-slide boundary

### Requirement: Shared-memory colors and notes exclusion
Stack outlines SHALL use the reference blue, bounding-box and padding additions
SHALL use the reference-extracted green `#127622`, the original 96-bit label
SHALL use reference rejection red, and the dashed padding cell SHALL use the
reference blue. All colors SHALL come from the shared palette. The two sentences
beginning “No optimized instruction…” and “Put bounding box info…” SHALL NOT
appear on display slide 24 because they are off-slide presenter notes.

#### Scenario: Reference stack palette
- **WHEN** display slide 24 renders
- **THEN** blue, green and red resolve from the shared palette and neither
  presenter-note sentence is visible on the slide

### Requirement: Shared-memory build and section handoff
The `shared_memory` show SHALL have an isolated incremental build at 1920×1080.
After display slide 24 is held, it SHALL wipe to a full-frame white blank card
and auto-advance into the final contribution checklist.

#### Scenario: Hidden cut after the shared-memory diagram
- **WHEN** the presenter advances past display slide 24
- **THEN** the diagram wipes to white and the final checklist begins from the
  identical blank frame

#### Scenario: Incremental shared-memory render
- **WHEN** the shared-memory sources and outputs are unchanged
- **THEN** the build reuses its existing manifest and per-slide videos
