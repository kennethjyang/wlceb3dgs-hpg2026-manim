# Spec Delta

## Purpose

Closes the presentation with reference slide 35 as display slide 26, preserving
the acknowledgements, funding note, QR assets and intentionally blank contact
and conference fields without adding destinations absent from the reference.

## ADDED Requirements

### Requirement: Acknowledgements content
The final slide SHALL show the title “Acknowledgements” and the acknowledgement
text “Professor Gilbert Bernstein”, “Dr. George Drettakis”, and “Is funded by
the European Union, European Research Council (ERC) Advanced Grant NERPHYS”.
It SHALL also show the labels “Project source code and contact:” and
“Conference info:” without inventing text, URLs or other destinations for those
blank reference fields.

#### Scenario: Reference acknowledgement text
- **WHEN** the final slide is rendered
- **THEN** the title, both names, funding text and the two blank labels match
  the reference slide

### Requirement: Acknowledgements QR assets
Two QR images SHALL be extracted from the reference ODP's embedded pictures and
stored as repo-local assets. One larger QR SHALL appear beside the source/contact
area and the smaller HPG-logo QR SHALL appear near the conference area, matching
the reference placement. No QR target SHALL be inferred or replaced.

#### Scenario: Reference QR images
- **WHEN** the final slide renders
- **THEN** both source-extracted QR images are visible in their reference
  positions and no replacement or generated QR is used

### Requirement: Final slide presentation and numbering
The acknowledgements SHALL use the explicit white page background and Manim's
default font. Display slide 26 SHALL appear in the bottom-right corner, following
the deck's established slide-number convention even though the reference places
its printed number at the bottom left.

#### Scenario: Numbered final reference slide
- **WHEN** the final slide renders
- **THEN** its background is white, its text uses the default font, and the
  bottom-right slide number is 26

### Requirement: Final scene build and deck order
The `acknowledgements` show SHALL have an isolated incremental build at 1920×1080
and SHALL be the final show in both the default presentation and offline HTML
tasks. It SHALL NOT add a closing blank-card transition after the final slide.

#### Scenario: Final incremental render and playback
- **WHEN** the acknowledgements build runs with unchanged sources and outputs
- **THEN** its existing manifest and per-slide videos are reused
- **WHEN** the completed deck is presented
- **THEN** acknowledgements is the last show and the final slide holds without
  an additional transition
