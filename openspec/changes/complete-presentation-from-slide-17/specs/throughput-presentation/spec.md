# Spec Delta

## ADDED Requirements

### Requirement: Throughput closing blank-card transition
After the completed slide 12 stage diagram is held, the throughput presentation
SHALL wipe its content to a full-frame blank white card and automatically
advance when that video ends. The `motivation` presentation's first frame SHALL
be that same blank white frame, so the hard cut between the two scenes is hidden
and its slide 13 title and chart begin drawing automatically.

#### Scenario: Throughput-to-motivation handoff
- **WHEN** the presenter advances past display slide 12
- **THEN** the completed stage diagram wipes to a blank white card, playback
  advances automatically, and the motivation chart builds from the identical
  blank frame without a visible scene-cut jump
