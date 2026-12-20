# Proposal

## Why

The rebuilt deck currently ends at intro slide 2. The reference talk opens its body
with an agenda ("In this talk…", slides 3–4) that also serves as the section-marker
device: the same agenda reappears per section with an arrow pointing at the current
item. Those slides invert the opening slides' palette (dark background, light text)
for deliberate contrast, so the deck needs them next to establish both the agenda
and the section-contrast pattern.

## What Changes

- New `toc` module (`src/wlceb3dgs_hpg2026_manim/toc.py`) holding a parameterized
  agenda-slide builder — slide number plus optional arrow target — that future TOC
  slides reuse with the arrow moved and the number changed.
- New `toc` slide scene (manim-slides `Slide`) with two slides: the agenda numbered
  `3` without an arrow, then the agenda numbered `4` with a block arrow drawn in
  pointing at "How much faster?".
- Inverted palette on the TOC slides: apply the Karma Light HC theme, then swap its
  foreground and background colors (black background, white text) on purpose for
  contrast against the light intro slides.
- Hard cut from the intro show to the TOC show; no transition animation at the
  boundary and no entrance animation on the first TOC slide.
- The intro title slide appears fully formed: its `FadeIn` entrance is removed
  (static add plus a no-op hold; the same manim-slides constraint as the
  agenda's first slide).
- Slide numbers render bottom-right (a deliberate deviation from the reference's
  bottom-left), matching the corner the intro scene already uses.
- New `toc-build` Taskfile task with its own isolated `media/toc` build directory;
  the default task presents the deck in order (`intro` then `toc`).

## Capabilities

### New Capabilities

- `toc-presentation`: agenda slide content and layout, inverted theme, slide
  numbering, arrow draw-in behavior, hard cut from the intro, and build/playback
  parity with the intro presentation.

### Modified Capabilities

- `intro-presentation`: the title slide's entrance changes from a fade-in to a
  static appearance; the intro scene is no longer untouched.

## Impact

- Code: new `src/wlceb3dgs_hpg2026_manim/toc.py`; the intro title slide's
  `FadeIn` entrance removed in `src/wlceb3dgs_hpg2026_manim/intro.py`;
  `Taskfile.yml` gains a `toc-build` task and the default task's present
  command lists both scenes.
- Build outputs: new `media/toc` intermediate directory (gitignored, same pattern as
  `media/intro`); the iTerm2 theme file downloads on demand into it.
- No dependency changes; the intro scene change is limited to the title slide
  entrance, its assets and spec are otherwise untouched.