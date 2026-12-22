# Spec Delta

## MODIFIED Requirements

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
