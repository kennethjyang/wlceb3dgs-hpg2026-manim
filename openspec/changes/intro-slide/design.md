# Design

## Context

The project has Manim Community Edition, Manim Slides, and the iTerm2 theme plugin installed, but no presentation scenes or Taskfile yet. The source ODP/PDF in the sibling directory is reference material only. The implementation must not depend on that directory at render time. See `proposal.md` for motivation and `specs/intro-presentation/spec.md` for the behavior contract.

## Goals / Non-Goals

**Goals:**

- Provide a two-slide `intro` presentation with the source content, Karma Light HC theme, wipe transition, and requested numbering.
- Render at 1080p and provide a default incremental build-and-play workflow.
- Isolate different scenes’ intermediate files so their builds can run concurrently.
- Keep all required images and other runtime assets inside this repository.

**Non-Goals:**

- Rebuilding the remaining source slides.
- Adding a custom push animation, fullscreen playback, or a runtime dependency on the reference directory.

## Decisions

### Scene and transition

Use one `intro` Manim Slides scene with two slide sections. Keep the title text, authors, affiliations, and four logos in the outgoing group. Center the title, authors, and affiliations horizontally and place the block in the upper-middle region of the frame, above the logo row, matching the source deck's composition. Call `next_slide()` and then `self.wipe(title_group, second_group, direction=LEFT)` so the installed Manim Slides `wipe()` supplies the frame-sized transition. Add the `2` indicator only with the second slide; do not add a title-slide number.

A custom push animation is unnecessary because the requested built-in `wipe()` already provides the behavior.

### Theme, text, and assets

Apply `apply_theme(self, "Karma Light HC")` before constructing presentation objects so the theme sets the background and default text color; the name must match the upstream iTerm2 scheme filename exactly. Karma Light HC keeps the primary background white and the text black: manim_themes maps the scheme's Ansi 7 color (which it renders black, `#2e2c30`) to manim's `WHITE` and the `Text` default, whereas GitHub Light Default's Ansi 7 (`#59636e`) renders text grey. Use Manim `Text` objects for all textual content and `ImageMobject` for the four source logos.

Text emphasis follows the source deck: the two title lines are centered regular `Text` objects arranged in a `VGroup` (manim’s `Text` has no paragraph-alignment parameter), the authors line is regular with `t2w={"Kenneth J. Yang": BOLD}` so only the presenter’s name is bold, and the second slide’s lines are regular, `weight=BOLD`, and `slant=ITALIC`. The project also declares the `typst` Python dependency (added by the maintainer for future typesetting work); the current render pipeline does not use it — manim’s Pango-backed `Text` objects already provide the weight, slant, and caching the slides need.

Copy the four images embedded in the source ODP into descriptive files under `assets/`, such as `assets/hpg.png`, `assets/uw.png`, `assets/inria.png`, and `assets/universite-cote-dazur.png`. Resolve asset paths from the repository root using the scene file location, never from the sibling directory. This keeps rendering independent of the reference folder.

### Render and build layout

Render with Manim Slides using `-q h` for 1920×1080 at 60 FPS and `--media_dir media/intro` for the intro. Future scenes use `media/<scene>` so partial movies, caches, and logs are isolated by scene. Keep Manim Slides’ final output root at `slides/`, producing `slides/intro.json` and `slides/files/intro/`; this preserves the default player layout while giving each scene its own final media subdirectory.

Use a separate checksum-based build task with the scene source and required generated outputs declared. The default task must always run the presenter after its build dependencies, using `manim-slides present intro` without `--full-screen`; otherwise an up-to-date build could incorrectly skip playback.

Manim Slides can reuse existing final slide videos. On an actual source rebuild, refresh only the current scene’s `slides/files/<scene>` folder, for example through the scene’s cache-flush setting, while retaining useful Manim animation caching. Do not flush another scene’s folder.

Add `media/` and `slides/` to `.gitignore` so generated build outputs are not treated as source files.

## Risks / Trade-offs

- The theme plugin may download its theme on a first render → verify the first render with network access and retain the downloaded theme in the ignored media cache; vendor it later only if an offline requirement is added.
- A Task output declaration that omits required slide media could skip a needed rebuild → declare the manifest and scene-specific generated outputs, or an equivalent complete stamp, and verify unchanged, changed, and missing-output cases.
- Different scenes are isolated, but two simultaneous builds of the same scene still share that scene’s folders → serialize same-scene builds while allowing different scenes to run in parallel.
- The four logos are binary assets copied from the reference ODP → verify their rendered appearance and ensure no scene or task retains a sibling path.
