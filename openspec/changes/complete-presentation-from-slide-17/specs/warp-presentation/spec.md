# Spec Delta

## Purpose

Recreates reference slides 20–26 as three display slides 16–18, preserving the
completed blend-kernel diagram while inserting warp-level culling and Stage 1.5,
then revealing the sub-tile rejection outcome.

## ADDED Requirements

### Requirement: Warp opening diagram
Display slide 16 SHALL start from the same completed diagram as presentation
slide 9 and SHALL show the title “Faster-GS's blend kernel”, the tile and
selection graphics, enlarged square and ovals, shared-memory and DRAM cylinders,
Stage 1 and Stage 2 captions, inscribed and rendered squares, and display number
16 in the bottom-right corner. The opening content SHALL draw in automatically
from the preceding white blank frame without a presenter click.

#### Scenario: Completed blend diagram entrance
- **WHEN** the warp module begins after the white hand-off
- **THEN** the completed presentation-slide-9 diagram appears automatically with
  no additional slide boundary between its diagram elements

### Requirement: In-place warp pipeline transformation
The first presenter-controlled boundary SHALL advance from display slide 16 to
display slide 17 while preserving common diagram elements and text on screen as
they shift to make room for Stage 1.5. The title SHALL transform to
“Warp-level culling” and the slide number SHALL transform to 17.

#### Scenario: Common diagram pieces transform
- **WHEN** the presenter advances from display slide 16
- **THEN** slide 17 preserves the common cylinders and captions as transformed
  elements and shows the warp title and slide number 17

### Requirement: Warp pipeline stage content
The transformed pipeline SHALL show a left caption “32-thread warp is assigned
to 4 x 8 pixel sub-tile”, a Stage 1.5 caption “32 threads collaboratively
hit-test 32 splats from SM”, and a Stage 2 caption ending “using hit splats”.
The Stage 1.5 diagram elements SHALL draw in while shared-memory and DRAM
elements remain recognizably the same diagram elements.

#### Scenario: Stage 1.5 insertion
- **WHEN** the presenter advances to display slide 17
- **THEN** the full four-part pipeline is visible with the warp, Stage 1.5 and
  hit-splat text and the new Stage 1.5 diagram elements

### Requirement: Automatic pipeline spotlight sequence
After the full warp pipeline appears, the module SHALL automatically emphasize
the warp/sub-tile, Stage 1, Stage 1.5 and Stage 2 groups in sequence using
white masks over the non-focused content, then remove the masks to restore the
full-color pipeline. These emphasis steps SHALL NOT create presenter-controlled
slide boundaries and SHALL replace reference slides 22–25.

#### Scenario: Spotlight walk without extra slides
- **WHEN** display slide 17 plays after its transformation
- **THEN** each pipeline group is emphasized in order with white masks hiding
  the other content, the complete pipeline is restored, and the presenter
  receives no additional next-slide boundary for reference slides 22–25

### Requirement: Rejected-from-sub-tile resolution
The second and final presenter-controlled boundary SHALL advance from display
slide 17 to display slide 18. The completed pipeline SHALL remain visible while
a green outlined box reading “Rejected from sub-tile!” and two green arrows
pointing at the rejected oval groups are drawn in. Display number 18 SHALL
appear in the bottom-right corner.

#### Scenario: Resolution overlay
- **WHEN** the presenter advances from the restored warp pipeline
- **THEN** display slide 18 shows the pipeline, the green rejection box and two
  arrows to the rejected groups, with slide number 18

### Requirement: Warp module colors and handoff
The warp module SHALL use the shared reference palette, including a reference-
extracted green for the resolution overlay, with no scene-local hex literals.
After display slide 18 is held, it SHALL wipe to a full-frame white blank card
and auto-advance into the next light module.

#### Scenario: Hidden cut after the resolution
- **WHEN** the presenter advances past display slide 18
- **THEN** the resolution wipes to white and the following scene begins from
  the identical blank frame

### Requirement: Warp module isolated build
The `warp` show SHALL have an isolated incremental build at 1920×1080 producing
its own manifest and per-slide videos, and the default present and offline HTML
tasks SHALL include it after the first contribution checklist and before the
FLOP comparison.

#### Scenario: Incremental warp render
- **WHEN** the warp sources and outputs are unchanged
- **THEN** the warp build reuses its existing manifest and videos
