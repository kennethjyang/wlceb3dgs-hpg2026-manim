# Spec Delta

## ADDED Requirements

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
