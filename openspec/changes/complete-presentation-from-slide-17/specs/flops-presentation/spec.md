# Spec Delta

## Purpose

Presents reference slide 27 as display slide 19, comparing Faster-GS and Ours
blend-kernel floating-point work for the three rendered datasets in a grouped
bar chart using the results presentation's animation phases.

## ADDED Requirements

### Requirement: FLOP chart content
Display slide 19 SHALL show the title “Warp-level culling saves significant
FLOPs”, the y-axis label “GFLOP (lower is better)” with ticks 0 through 6, and
grouped Faster-GS and Ours bars for Mip-NeRF 360, Tanks & Temples and Deep
Blending. Faster-GS SHALL use 5.249, 5.616 and 3.514 GFLOP; Ours SHALL use
2.309, 3.854 and 1.784 GFLOP. The legend SHALL identify both series and the
slide number 19 SHALL appear in the bottom-right corner.

#### Scenario: FLOP values and labels
- **WHEN** display slide 19 is rendered
- **THEN** each dataset shows the reference Faster-GS and Ours values, the axis
  and legend labels are present, and the slide number is 19

### Requirement: FLOP chart animation
The FLOP chart SHALL use the same phases as the results charts: title first,
then axes and labels, then all bars growing upward from their baselines, then
the legend. No presenter-controlled slide boundary SHALL occur within the chart
build.

#### Scenario: Results-style FLOP phases
- **WHEN** display slide 19 plays
- **THEN** its chart structure, bars and legend appear in those phases without
  an intermediate presenter click

### Requirement: FLOP data provenance and palette
The bar values SHALL be module constants identifying the reference deck's
embedded FLOP chart object as their source. Faster-GS SHALL use the shared
palette's reference-extracted steel blue `#2a6099` and Ours SHALL use chart
green; scene source SHALL NOT contain literal hex colors.

#### Scenario: Reference FLOP series colors
- **WHEN** display slide 19 renders
- **THEN** Faster-GS resolves to steel blue and Ours to chart green from the
  shared palette, with chart constants citing the reference source

### Requirement: FLOP build and section handoff
The `flops` show SHALL have an isolated incremental build at 1920×1080. After
display slide 19 is held, it SHALL wipe to a full-frame white blank card and
auto-advance into the next light contribution checklist.

#### Scenario: Hidden cut after the FLOP chart
- **WHEN** the presenter advances past display slide 19
- **THEN** the chart wipes to white and the next checklist begins from the
  identical blank frame

#### Scenario: Incremental FLOP render
- **WHEN** the flops sources and outputs are unchanged
- **THEN** the flops build reuses its existing manifest and per-slide videos
