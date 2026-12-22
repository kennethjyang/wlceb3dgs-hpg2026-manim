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
