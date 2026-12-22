# Spec Delta

## MODIFIED Requirements

### Requirement: Theme-derived chart colors
Chart colors SHALL come from the reference deck's chart palette: the
chart navy for the baseline bars and the chart green for the Ours bar,
arrows and percentage labels. Chart hex values SHALL be defined only in
the shared reference palette, not in the scene module.

#### Scenario: Themed palette
- **WHEN** the scene is rendered
- **THEN** baseline bars resolve to the reference chart navy and the
  Ours bar, arrows and percentages resolve to the reference chart green

### Requirement: Bit-identical slide content
Slide 6 SHALL be static and present the title "Bit-identical output!",
the bicycle render photo centered, a vertical split line, and two label
boxes reading "Faster-GS / PSNR: 27.52" and "Ours / PSNR: 27.52". The
photo SHALL be a repo-local asset; the title, split line, label boxes
and on-image text SHALL be manim primitives, with on-image text in
white for contrast against the black 50%-opacity label boxes, matching
the reference deck's slide-6 boxes.

#### Scenario: Static reveal
- **WHEN** the transition completes
- **THEN** the slide shows fully formed static content with no further
  animation before the presenter advances

### Requirement: Results closing black-card transition
After slide 6 is held for the presenter, the results presentation SHALL
wipe its content to a full-frame explicit black blank card and
auto-advance when its video ends, so the hard cut into the agenda-return
slide is hidden.

#### Scenario: Auto-advance into the agenda return
- **WHEN** the black-card slide finishes playing
- **THEN** the player advances automatically to the agenda-return slide
