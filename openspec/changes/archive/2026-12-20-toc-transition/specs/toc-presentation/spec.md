# Spec Delta

## MODIFIED Requirements

### Requirement: Hard cut from the opening slides
Advancing from the black transitional slide to the first agenda slide SHALL be a hard cut with no transition animation at the boundary, triggered automatically when the black transitional slide finishes playing.

#### Scenario: Boundary playback
- **WHEN** the black transitional slide finishes playing
- **THEN** the hard cut reveals the first agenda slide without a wipe or fade, and its title and items draw in without further interaction

## ADDED Requirements

### Requirement: Agenda text entrance
The first agenda slide SHALL draw in its title and three agenda items after the hard cut rather than appearing fully formed.

#### Scenario: Text drawn after cut
- **WHEN** the first agenda slide is reached after the hard cut
- **THEN** the title and three agenda items draw in on the black background
