# Proposal

## Why

Every scene currently derives its colors from the `manim-themes` plugin's
"Karma Light HC" iTerm2 palette (`#c01650` red, `#2f5e9e` blue, `#1a6e1c`
green, `#9c6800` amber), and `apply_theme` silently overrides manim's
named colors at render time. The reference deck (`HPG Talk.odp`) uses a
different, object-specific palette — red `#c9211e` for the rejection
overlay, dark green `#127622` for the agenda's highlighted text, navy
`#004586` / orange `#ff420e` / yellow `#ffd320` for chart series — so the
rebuild does not match the talk it is meant to reproduce. The plugin also
forces five duplicated `media/*/themes/Karma Light HC.itermcolors` copies
and a git-sourced dependency whose only job is terminal-color mapping.

## What Changes

- **BREAKING**: Remove the `manim-themes` dependency (and its
  `[tool.uv.sources]` git entry) from `pyproject.toml`; delete the five
  `media/*/themes/` `.itermcolors` copies. No scene imports
  `manim_themes` afterwards.
- Remove every `apply_theme` / `load_iterm2_theme` /
  `convert_colors_to_manim_colors` call and the `THEME_NAME` constants
  from `intro.py`, `toc.py`, `results.py`, `pipeline.py`, and `blend.py`.
  Backgrounds and named colors are set explicitly per scene instead of
  relying on the plugin's global color override.
- Introduce a single shared reference palette module
  (`src/wlceb3dgs_hpg2026_manim/reference_colors.py`) holding hex values
  extracted from `HPG Talk.odp` (and, for the raster diagram, from the
  reference PDF), keyed by what each color *is* (e.g. rejection red,
  overlay white, Ours green, baseline blue), not by terminal ANSI slots.
- Recolor each object by role from that palette:
  - `intro`: explicit white background, black text, black transition.
  - `toc`: explicit black background, white text, and the section arrow
    in the reference deck's blue (no longer the theme's primary blue).
  - `results`: baseline bars in the reference chart navy, the Ours bar,
    arrows and percentages in the reference chart green; slide 6 keeps
    the black 50%-opacity PSNR boxes with white text, and the closing
    card is explicit black.
  - `pipeline`: blocks in the reference slide-8 bar fills/strokes
    (extracted from the chart object), Blend stage in the reference
    highlight color; white labels on the dark fills.
  - `blend`: selection/funnel/inscribed/right squares in the reference
    yellow, cylinders in the reference blue, ovals in the blue/yellow/
    green cycle, rejection overlay in reference red `#c9211e` on white;
    all captions and slide numbers in black.
- Update `AGENTS.md`: replace "Use theme colors instead of the reference
  presentation colors" and the `manim-themes` theming rules with the
  reference-palette rule (2.3, 4.3), and drop `manim-themes` from the
  project description in 2.1. (Planning artifact only; the edit itself
  lands in the apply phase.)
- No slide content, geometry, animation order, timing, or numbering
  changes; only colors (and the mechanism that supplies them) change.

## Capabilities

### New Capabilities

- `reference-palette`: The shared, reference-extracted color palette
  module, its provenance rules (hexes come from `HPG Talk.odp` / the
  reference PDF, never from a terminal theme), and the rule that scenes
  take colors only from it.

### Modified Capabilities

- `intro-presentation`: "Black-on-white light theme" requirement is
  replaced by explicit white-background/black-foreground coloring.
- `toc-presentation`: "Inverted dark palette" and the section-marker
  arrow color requirements are re-based on explicit reference colors
  (black background, white text, reference-blue arrow).
- `results-presentation`: "Theme-derived chart colors" requirement is
  replaced by reference chart colors (navy baselines, green Ours).
- `pipeline-presentation`: "Theme-derived colors" requirement is
  replaced by reference slide-8 colors; the "no hardcoded
  reference-presentation hexes" clause is inverted — hexes now live in
  one palette module instead of being scattered or theme-derived.
- `blend-presentation`: theme-derived color requirements are re-based on
  reference diagram colors (yellow squares, blue cylinders, blue/yellow/
  green ovals, red rejection overlay).

## Impact

- Code: `src/wlceb3dgs_hpg2026_manim/{intro,toc,results,pipeline,blend}.py`
  (imports, theme helpers, color arguments) plus one new module;
  `pyproject.toml` / `uv.lock` (dependency removal); five
  `media/*/themes/` directories deleted.
- Specs: five delta specs plus one new capability spec, as above.
- Docs: `AGENTS.md` design/theming rules.
- Behavior: rendered colors change to match the reference deck; slide
  flow, text, layout, and animation are unchanged. All scenes must be
  re-rendered and visually checked after the change.
- Out of scope: new slides or content, geometry/layout changes, font
  changes, and any change to `manim-slides` playback behavior.
