# Spec Delta

## MODIFIED Requirements

### Requirement: Theme-derived colors
The pipeline presentation SHALL color every object from the shared
reference palette, extracted from the reference deck's slide-8 runtime
bar. Block strokes and fills use the bar's dark and light rungs at a
thicker stroke width; the Blend fill and stroke use the bar's highlight
color. Block labels are white; title, caption, and slide number are
black on the explicit white background.
No color SHALL be taken from a theme plugin.

#### Scenario: No reference hexes in source
- **WHEN** the pipeline scene module is inspected
- **THEN** every color traces to the shared reference palette, with no
  literal hex codes in the module and no theme-plugin dependency

#### Scenario: Blend block reads as an accent
- **WHEN** the rendered slide is viewed
- **THEN** the Blend fill reads clearly distinct from the blue block fills,
  and block labels are legible against their fills
