# reference-palette Specification

## Purpose

Defines the single shared color palette for the presentation, extracted
from the reference deck (`HPG Talk.odp` and its rendered PDF) and keyed
by what each color is, so every scene colors its objects the way the
reference presentation does instead of through a terminal color theme.

## Requirements

### Requirement: Reference-extracted palette

The presentation SHALL define its colors in one shared palette whose
hex values are extracted from the reference deck (`HPG Talk.odp`,
including its embedded chart objects, and the rendered `HPG Talk.pdf`
where the ODP carries no explicit color), keyed by the role each color
plays (for example rejection red, overlay white, Ours green, baseline
navy). No palette value SHALL be taken from an iTerm2 or other terminal
color theme.

#### Scenario: Palette provenance
- **WHEN** the shared palette is inspected
- **THEN** every hex traces to a named shape, text run, or chart series
  in the reference deck, and none traces to a terminal theme

#### Scenario: Verified rejection red
- **WHEN** the palette is inspected
- **THEN** the rejection-overlay color is `#c9211e`, as defined by the
  reference deck's slide-13 overlay style and its text runs

### Requirement: Single source of truth for scene colors

Every scene SHALL take its colors from the shared reference palette
instead of defining scene-local hex literals or reading colors from a
theme plugin. Scene-local constants that are geometry, timing, or text
are unaffected.

#### Scenario: No scattered hex literals
- **WHEN** the scene modules are inspected
- **THEN** no scene module contains a literal hex color; all fills,
  strokes, and text colors come from the shared palette

#### Scenario: No theme plugin
- **WHEN** the project is inspected
- **THEN** `manim-themes` is not a dependency and no module imports it,
  and no `media/*/themes/` directory ships a theme file

### Requirement: Explicit scene backgrounds

Scene backgrounds SHALL be set explicitly to the reference deck's page
color for that slide (white for the light slides, black for the agenda
slides and the closing cards) instead of being inherited from an
applied theme.

#### Scenario: Light slide background
- **WHEN** a light slide (intro, results, pipeline, blend) is rendered
- **THEN** its background is white, set explicitly by the scene

#### Scenario: Dark slide background
- **WHEN** an agenda slide or a closing black card is rendered
- **THEN** its background is black, set explicitly by the scene
