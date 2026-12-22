# pipeline-presentation Specification

## Purpose

Defines the pipeline-runtime slide show of the HPG presentation: the content,
theming, layout, and build animation of reference slide 8 ("Blend stage takes
a while"), which introduces the blend-kernel section.

## Requirements

### Requirement: Pipeline slide content
The pipeline presentation SHALL reproduce reference slide 8: a centered title
"Blend stage takes a while"; a horizontal pipeline bar containing four labeled
blocks "Preprocess", "Sort", "Distribute", and "Blend" sized proportionally to
stage cost (Blend widest, Sort narrowest), with no outer frame around the bar;
and the caption "Render pipeline runtime" beneath the bar.

#### Scenario: Slide content when reached
- **WHEN** the pipeline slide is reached after its build animations
- **THEN** it shows the title, the four-block pipeline bar, and the caption,
  as in the reference slide without the arrow

#### Scenario: Proportional block widths
- **WHEN** the pipeline bar is viewed
- **THEN** the Blend block is the widest, Sort the narrowest, and Distribute
  wider than Sort, matching the reference proportions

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

### Requirement: Slide numbering
The pipeline slide SHALL display `8` in the bottom-right corner, matching the
project-wide slide-number placement rule.

#### Scenario: Number placement
- **WHEN** the pipeline slide is viewed
- **THEN** the number `8` appears in the bottom-right corner

### Requirement: Build animation
The pipeline slide SHALL animate in as follows: the four blocks draw in
sequentially from left to right, each with a short border-then-fill draw-in;
the sequential build itself is the horizontal progress indicator, and after
the fourth block completes the build ends. There is no arrow. The title,
caption, and slide number SHALL fade in after the hard cut from the recap's
white page, before the first block draws in.

#### Scenario: Sequential block entrance
- **WHEN** the slide is played back
- **THEN** Preprocess, Sort, Distribute, and Blend draw in one after another
  from left to right, never concurrently

#### Scenario: Build ends on the last block
- **WHEN** the fourth block's draw-in completes
- **THEN** all four blocks and the caption are visible and no further entrance
  animation plays

#### Scenario: Chrome fade-in entrance
- **WHEN** the cut from the recap's white page lands on the slide
- **THEN** the white background is already visible and the title, caption
  and slide number fade in before the first block draws in

### Requirement: Show and build wiring
The pipeline slide SHALL ship as a manim-slides show `pipeline` built by a
go-task task mirroring the existing per-show tasks, and included in the
default presentation order after the intro and agenda shows.

#### Scenario: Taskfile builds the show
- **WHEN** the pipeline build task runs
- **THEN** it renders the `pipeline` scene to the per-show media directory and
  produces the manim-slides manifest alongside `slides/intro.json` and
  `slides/toc.json`

#### Scenario: Present order includes the show
- **WHEN** the default presentation task runs
- **THEN** the intro, agenda, and pipeline shows play back-to-back in that order
