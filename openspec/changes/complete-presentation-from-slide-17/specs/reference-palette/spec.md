# Spec Delta

## ADDED Requirements

### Requirement: New-scene reference colors
The shared reference palette SHALL include reference-extracted colors required
by the new presentation slides: Faster-GS steel blue `#2a6099` from the
reference deck's FLOP chart, shared-memory stack blue from the reference slide
32 shapes, bounding-box/padding green `#127622` from those shapes, and the
rejection-overlay green used by reference slide 26. Every added value SHALL have
a comment naming its reference-deck source; scene modules SHALL NOT introduce
literal hex colors.

#### Scenario: New-scene palette provenance
- **WHEN** the shared palette is inspected
- **THEN** every newly required color has a reference-deck source and all new
  scenes resolve their fills and strokes through the shared palette

#### Scenario: Existing palette preserved
- **WHEN** the shared palette is extended for the new slides
- **THEN** existing role names and values remain unchanged and no theme plugin
  or terminal color source is introduced
