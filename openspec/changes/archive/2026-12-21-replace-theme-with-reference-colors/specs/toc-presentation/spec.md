# Spec Delta

## MODIFIED Requirements

### Requirement: Inverted dark palette
The agenda slides SHALL use explicit reference colors on purpose for
contrast: a black background with white foreground text, against the
white-background light palette of the opening slides. No theme plugin
SHALL be applied to the scene.

#### Scenario: Contrast against the opening slides
- **WHEN** the agenda presentation is rendered
- **THEN** both agenda slides use a black background and white text, the
  inverse of the opening slides' palette

### Requirement: Section marker arrow
The second agenda slide SHALL display a filled block arrow pointing at
the first item ("How much faster?"), drawn in after that slide appears,
colored with the reference deck's blue (the blue used by the reference
agenda arrow). The first agenda slide SHALL have no arrow.

#### Scenario: Arrow absent on first agenda slide
- **WHEN** the first agenda slide is reached
- **THEN** no arrow appears anywhere on the slide

#### Scenario: Arrow drawn on second agenda slide
- **WHEN** the second agenda slide is reached
- **THEN** a block arrow in the reference deck's blue is drawn in beside
  the first item, pointing left at "How much faster?"

### Requirement: Mid-talk agenda return slide
After the results presentation, the deck SHALL show the agenda again as
its own scene, reproducing reference slide 7: the same centered title
"In this talk…" and the same three numbered items on the explicit black
background, a filled block arrow in the reference deck's blue pointing
left at the second item, the slide number 7 in the bottom-right corner,
and the full-width bottom rule.

#### Scenario: Slide content when reached
- **WHEN** the agenda-return slide is reached after the results presentation
- **THEN** it shows the title, the three numbered items, a block arrow
  beside the second item pointing left at it, the number 7 in the
  bottom-right corner, and the bottom rule, on the black background
