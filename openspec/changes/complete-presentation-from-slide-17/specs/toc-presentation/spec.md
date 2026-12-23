# Spec Delta

## ADDED Requirements

### Requirement: What-did-we-do agenda return
After display slide 13, the deck SHALL show the agenda again on the explicit
black background with white title and items. The filled blue block arrow SHALL
point left at “3. What did we do?”, display slide number 14 SHALL appear in the
bottom-right corner, and the full-width bottom rule SHALL remain visible.

#### Scenario: Arrow on the third agenda item
- **WHEN** the third agenda return is reached
- **THEN** the agenda title, three numbered items, blue arrow beside the third
  item, number 14 and bottom rule are visible on the black background

### Requirement: Fully formed third agenda return
The third agenda return SHALL be fully formed on entry from the matching black
card and SHALL hold at a slide boundary until the presenter advances; its text
SHALL NOT be drawn in again.

#### Scenario: Static agenda hold
- **WHEN** the black card transitions into the third agenda return
- **THEN** the complete agenda is already visible and no further entrance
  animation occurs before the presenter advances

### Requirement: Third agenda return closing white page
After the presenter advances from the third agenda return, its scene SHALL wipe
the complete agenda to a full-frame white page and auto-advance when that video
ends, hiding the hard cut into the next light presentation slide.

#### Scenario: Auto-advance into contributions
- **WHEN** the white-page slide finishes playing
- **THEN** the player advances automatically to the first contribution checklist
  from the identical white frame

### Requirement: Third agenda return scene build
The third agenda return SHALL have its own incremental go-task build and its own
manifest and media directory, separate from the other agenda scenes.

#### Scenario: Isolated agenda return render
- **WHEN** the other agenda scenes and the third agenda return are built
  concurrently
- **THEN** each writes only to its own manifest and intermediate directories
