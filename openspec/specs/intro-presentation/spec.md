# intro-presentation Specification

## Purpose

Defines the opening HPG presentation, its visual behavior, and its reproducible build and playback workflow.

## Requirements

### Requirement: Opening slide content
The opening presentation SHALL reproduce the source title slide and the second slide’s three-line message, with text emphasis as specified by the `Slide typography` requirement.

#### Scenario: Title slide content
- **WHEN** the intro presentation is opened
- **THEN** the first slide contains “Warp-Level Culling for Efficient Blending in 3D Gaussian Splatting”, the source authors and affiliations, and the HPG, University of Washington, Inria, and Université Côte d’Azur logos

#### Scenario: Second slide content
- **WHEN** the second slide is reached
- **THEN** it contains “3DGS is important”, “We made rendering faster”, and “Without changing the output.”

#### Scenario: Title slide layout
- **WHEN** the intro presentation is opened
- **THEN** the title, authors, and affiliations are horizontally centered and positioned below the top of the frame, above the logo row, as in the source slides

### Requirement: Slide typography
The opening slides SHALL use the source slides’ text emphasis: centered, regular-weight title lines; on the second slide a regular, a bold, and an italic line. On the title slide, only the first author’s name SHALL be bold.

#### Scenario: Title slide emphasis
- **WHEN** the title slide is viewed
- **THEN** both title lines are centered and regular weight, and only "Kenneth J. Yang" is bold in the authors line

#### Scenario: Second slide emphasis
- **WHEN** the second slide is viewed
- **THEN** "3DGS is important" is regular, "We made rendering faster" is bold, and "Without changing the output." is italic

### Requirement: Black-on-white light theme
The opening slides SHALL use explicit reference colors: a white
background and black foreground text and logos, matching the reference
deck's title and second slides. No theme plugin SHALL be applied to
the scene.

#### Scenario: Themed presentation
- **WHEN** the intro presentation is rendered
- **THEN** both slides use the explicit white background and black
  foreground of the reference deck

### Requirement: Wipe transition
The transition from the title slide to the second slide SHALL be a wipe that moves the outgoing and incoming content across the frame.

#### Scenario: Transition between opening slides
- **WHEN** the user advances from the title slide
- **THEN** the title content wipes out and the three-line content wipes in

### Requirement: Slide numbering
The title slide SHALL have no slide number, and the second slide SHALL display `2` in a bottom corner.

#### Scenario: Opening slide numbers
- **WHEN** the intro presentation is viewed
- **THEN** the title slide has no number and the second slide shows `2`

### Requirement: 1080p rendering
The intro presentation SHALL be rendered at 1920×1080 resolution.

#### Scenario: High-quality render
- **WHEN** the intro slide is built
- **THEN** its rendered presentation is 1920×1080

### Requirement: Incremental build and playback
The default build-and-play command SHALL skip an up-to-date slide rebuild, rebuild when its source changes, and open the presentation without forcing fullscreen mode.

#### Scenario: Unchanged source
- **WHEN** the default command is run again without a source change
- **THEN** the existing slide build is reused and the presentation opens

#### Scenario: Changed source
- **WHEN** the slide source changes
- **THEN** the slide is rebuilt before the presentation opens

### Requirement: Isolated scene builds
Each slide scene SHALL use separate intermediate build folders so different scenes can be built concurrently without sharing intermediate files.

#### Scenario: Parallel scene builds
- **WHEN** two different slide scenes are built concurrently
- **THEN** each scene writes only to its own intermediate folder

### Requirement: Repository-local assets
All presentation images SHALL be stored inside the repository, and rendering SHALL NOT require the sibling reference presentation directory.

#### Scenario: Reference directory unavailable
- **WHEN** the sibling reference directory is unavailable
- **THEN** the intro presentation can still be rendered from repository-local assets

### Requirement: Ignored build outputs
Generated intermediate media folders and generated slide-file folders SHALL be excluded from version control.

#### Scenario: Generated files after a build
- **WHEN** a slide build has completed
- **THEN** its intermediate media and slide-file outputs are not reported as untracked source files

### Requirement: Title slide entrance
The first opening slide SHALL appear fully formed with no entrance animation,
holding until the presenter advances.

#### Scenario: Title slide appearance
- **WHEN** the intro presentation is opened
- **THEN** the title slide content is fully present with no fade, wipe, or
  other entrance animation

### Requirement: Black transition after second slide
After the second opening slide, a wipe SHALL clear the opening content and reveal a black transitional slide before the agenda.

#### Scenario: Transition after slide 2
- **WHEN** the presenter advances from the second opening slide
- **THEN** the opening content wipes away to reveal a black transitional slide before the agenda hard cut
