# Spec Delta

## Purpose

Extends the agenda slides with the closing transition into the results
module and the deck-wide playback task that now includes results.

## MODIFIED Requirements

### Requirement: Incremental build and deck playback

The default build-and-play command SHALL skip an up-to-date agenda rebuild,
rebuild when its source changes, and present the opening presentation, the
agenda presentation and the results presentation in order. It SHALL accept
a 1-based slide number that starts playback at that slide.

#### Scenario: Unchanged source

- **WHEN** the default command is run again without an agenda source change
- **THEN** the existing agenda build is reused and the deck opens at the
  opening presentation

#### Scenario: Changed source

- **WHEN** the agenda source changes
- **THEN** the agenda presentation is rebuilt before the deck is presented

#### Scenario: Start at a slide

- **WHEN** the default command is given a slide number
- **THEN** playback starts at that slide instead of the first one

## ADDED Requirements

### Requirement: Agenda closing white-page transition

After the section arrow is drawn in on the second agenda slide, the scene
SHALL wait at a slide boundary for the presenter. The slide after that
boundary pushes the agenda content off to a full-frame white page and SHALL
auto-advance when its video ends, hard-cutting to the first results slide so
that its title draws in without interaction.

#### Scenario: Presenter-controlled boundary

- **WHEN** the second agenda slide finishes drawing its arrow
- **THEN** playback waits for the presenter before any white page appears

#### Scenario: Auto-advance into results

- **WHEN** the white-page slide finishes playing
- **THEN** the player advances automatically to the first results slide and
  its title draws in without further interaction