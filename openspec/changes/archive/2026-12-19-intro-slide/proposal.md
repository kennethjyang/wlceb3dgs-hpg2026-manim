# Proposal

## Why

The source HPG talk needs a reproducible Manim Slides opening that preserves its title, second-slide message, visual identity, and numbering. The project currently has no scene or build workflow, and the presentation must remain renderable if the reference asset directory is removed.

## What Changes

- Add an `intro` slide scene containing the source title slide and the second slide with its three lines of text.
- Apply the Karma Light HC theme (white background, black foreground), use built-in Manim text objects, render at 1080p, wipe between the slides, number only the second slide as `2`, and center the title-slide text above the logo row as in the source slides.
- Match the source slides’ text emphasis: centered regular-weight title lines, bold only the first author’s name on the title slide, and regular/bold/italic lines on the second slide.
- Add the `typst` Python dependency for future typesetting work; the current render pipeline uses built-in Manim `Text` objects.
- Add a default Task workflow that incrementally builds changed slide sources and then presents without fullscreen mode, with isolated intermediate folders for future parallel scene builds.
- Copy the four title-slide logos into the repository, ignore generated build folders, and remove any runtime dependency on the sibling reference directory.

## Capabilities

### New Capabilities

- `intro-presentation`: Opening presentation content, theming, transitions, numbering, and reproducible slide build and playback behavior.

### Modified Capabilities

- None.

## Impact

- New scene module, Taskfile, `.gitignore` entries, repo-local `assets/` logo files, and the `typst` dependency in `pyproject.toml`.
- Generated `media/` and `slides/files/` build outputs.
