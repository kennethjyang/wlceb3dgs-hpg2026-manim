# Spec Delta

## Purpose

Represents the reference deck's optimization and contribution checklists as a
reusable presentation capability whose visible list, check marks and improvement
labels are selected by display slide number.

## ADDED Requirements

### Requirement: Shared contribution checklist content
Each contribution checklist SHALL show a centered title “Three optimizations”
or “Three contributions” as in the selected reference slide, followed by the
three numbered items “Warp-level culling.”, “Adjusted render batch size.” and
“Rearrange data in shared memory.” The applicable item SHALL display a green
check mark and its associated improvement text.

#### Scenario: Checklist rows and marks
- **WHEN** any contribution checklist is rendered
- **THEN** all three numbered items remain visible and only the items selected
  for that display slide show green checks and improvement text

### Requirement: Progressive contribution states
Display slide 15 SHALL show “Three optimizations” with no checks. Display slide
20 SHALL show “Three contributions” with only warp-level culling checked and
“+13.57% frame time improvement”. Display slide 23 SHALL additionally check
adjusted render batch size with “+8.75%”. Display slide 25 SHALL check all three
items and add “+5.44%” for rearrange data in shared memory.

#### Scenario: Each checklist advancement
- **WHEN** display slides 15, 20, 23 and 25 are rendered in sequence
- **THEN** their check marks and gains accumulate exactly as the reference
  slides show, without changing the three base item labels

### Requirement: Contribution checklist layout and numbering
The checklist title SHALL be centered near the top, the three items SHALL be
left-aligned with generous vertical spacing, and check and improvement content
SHALL remain beside its item without displacing the other rows. Display numbers
15, 20, 23 and 25 SHALL appear in the bottom-right corner on their respective
slides.

#### Scenario: Stable checklist layout
- **WHEN** a checklist changes from an unchecked to a checked state
- **THEN** the base rows retain their alignment and only the applicable check
  and gain content is added, with the correct display number at the corner

### Requirement: Light contribution scene handoffs
Each contribution scene SHALL begin from a full-frame white hand-off and hold
its complete checklist until the presenter advances. Its closing transition
SHALL wipe to a full-frame white blank card and auto-advance so the cut into the
next light module is hidden, including the final checklist advancing into the
acknowledgements show.

#### Scenario: Hidden light-module cuts
- **WHEN** the presenter advances from a contribution checklist
- **THEN** its checklist wipes to white and playback advances automatically
  into the next light scene without a visible hard-cut jump

### Requirement: Isolated contribution scene builds
Each of the four contribution scenes SHALL have an isolated incremental build
at 1920×1080 with its own manifest and media directory. The default present and
offline HTML tasks SHALL include all four in deck order after the warp
presentation and their intervening chart modules.

#### Scenario: Parallel and ordered contribution builds
- **WHEN** the four contribution scenes are built concurrently
- **THEN** each writes only to its own outputs
- **WHEN** the default presentation runs
- **THEN** the checklists appear at display slides 15, 20, 23 and 25 in the
  established deck order
