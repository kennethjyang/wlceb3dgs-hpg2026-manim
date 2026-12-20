# Design

## Context

See proposal.md for motivation. State of the deck today:

- `src/wlceb3dgs_hpg2026_manim/intro.py` defines one manim-slides `Slide` subclass
  per show. `apply_theme("Karma Light HC")` sets `camera.background_color` to the
  theme's Background (white) and patches `Text`/`Mobject` defaults to the theme's
  Foreground (black). The intro's slide number sits bottom-right
  (`to_corner(DOWN + RIGHT, buff=0.35)`, font_size 28).
- manim-slides plays one scene as one slide show; `present` accepts several scenes
  and plays them back-to-back with a hard cut between shows. Its `wipe`/`Wipe`
  animation only shifts mobjects out/in across `next_slide()` boundaries inside a
  single scene — there is no cross-scene transition mechanism anywhere in the
  package (manim-slides 5.7.1).
- `Taskfile.yml` builds each scene with its own `--media_dir` and status-checks the
  slide manifest; the default task presents `intro` only.
- `media/` and `slides/` are gitignored; iTerm2 theme files download on demand via
  `manim_themes.load_iterm2_theme` when missing.
- Reference slides 3–4 (in `~/Documents/WLCEB3DGS Paper Assets/HPG Talk.pdf`): dark
  agenda, slide 4 adds a thick blue block arrow beside item 1, numbers bottom-left.
  The user chose bottom-right numbering as a deliberate deviation.

## Goals / Non-Goals

**Goals:**

- Reproduce reference slides 3–4 as two manim-slides slides in a new `toc` scene.
- Put the agenda construction in a `toc` module behind a parameterized builder so
  future section slides reuse it with a moved arrow and a changed number.
- Invert the theme palette for the agenda slides; bottom-right numbering; theme
  primary-blue block arrow drawn in on the second slide; hard cut from intro.
- Build/playback parity with the intro scene (isolated media dir, incremental
  rebuild, deck presented in order).

**Non-Goals:**

- Future agenda slides for later sections (the builder must support them; building
  them is out of scope).
- Any transition or entrance animation at the intro→agenda boundary.
- Changes to the intro scene beyond the title slide entrance (its spec,
  assets, and the wipe transition are otherwise untouched).
- Matching the reference deck's exact font (the intro already uses manim's default
  `Text` font).

## Decisions

**D1 — Separate `toc` scene, hard cut.** New `toc` module with its own `Slide`
subclass; the boundary between shows is the player's hard cut. Alternative
considered: one opening show whose construct wipes from intro into the agenda
slides. Rejected: the user chose a hard cut, and under the inverted palette the
outgoing half of a wipe would be invisible anyway (black intro text crossing an
already-black background), so the wipe would buy nothing visible.

**D2 — Parameterized builder, not per-slide subclasses.** The `toc` module exposes a
builder that returns the agenda group (title, numbered items, slide number, footer
rule) given a slide number and an optional arrow target, plus a block-arrow factory
positioned next to a target item. The scene composes two slides from it; future
agenda slides call it again with a different number/target. Alternative considered:
one subclass per agenda slide — rejected, it would duplicate the same construction
per section.

**D3 — Inversion by loading the theme palette explicitly.** Call
`apply_theme("Karma Light HC", themes_dir=media/toc/themes)` as intro does, then
load the same palette via `manim_themes.load_iterm2_theme` +
`convert_colors_to_manim_colors` and set `camera.background_color` to the theme's
Foreground and the agenda text color to the theme's Background. This keeps the
inversion theme-driven and local instead of hardcoding hex values or fighting
`apply_theme`'s default constructor patches (which also override `m.WHITE`, so
manim constants alone can't express "the theme's background"). Alternative
considered: a dark iTerm2 theme — rejected, the user asked for a deliberate
inversion of this theme, not a second theme.

**D4 — Block arrow as a filled polygon, theme blue, `DrawBorderThenFill`.** The
reference arrow is a PowerPoint-style block arrow (rectangular shaft + triangular
head); manim's `Arrow` is a thin stroked line and does not match that silhouette,
so the arrow is a filled `Polygon`. Color is the applied theme's primary blue
(`m.BLUE` after `apply_theme`, Ansi 4 ≈ rgb(0.18, 0.37, 0.62)). Animation is
`DrawBorderThenFill` so the filled shape reads as "drawn in". Alternative
considered: `Create` (outline-only trace) — rejected, it leaves the fill abrupt.

**D5 — Numbering bottom-right with `Transform` 3 → 4.** Same corner, buff, and font
size as the intro's `2`. Slide 4 changes the number via `Transform` rather than a
crossfade, so the digit morphs in place as the arrow draws.

**D6 — First agenda slide is static.** The agenda group exists on slide 1 of the
show with no entrance animation (user: hard cut, no fade). See Risks for the
manim-slides zero-animation-slide concern and its fallback.

**D7 — Footer rule is part of the agenda group.** A thin white line spanning the
full frame width at the bottom edge, present on both agenda slides, matching the
source.

**D8 — Build wiring mirrors intro.** New `toc-build` task (sources: `toc.py`;
generates/status-checks `slides/toc.json` and `slides/files/toc/*`; render with
`-q h --media_dir media/toc`). Themes live in `media/toc/themes`, downloaded on
demand — the same pattern intro uses, with no coupling between the two scenes'
media dirs. The default task's present command becomes `manim-slides present intro
toc` so the deck plays in order.

**D9 — Title slide appears statically.** The intro title slide loses its
`FadeIn`: `self.add` plus a no-op `wait` hold, because manim-slides drops slide
boundaries that contain no animations (same constraint as D6). The wipe to the
second slide is unchanged.

## Risks / Trade-offs

- [manim-slides may not accept a slide with zero animations] → Verify at first
  render; if the static slide fails to play, fall back to the smallest no-op hold
  (e.g. a zero-visual `wait`) so slide 1 still shows the agenda fully formed.
- [Theme blue is dim on a black background] → Check contrast in the visual
  verification pass; if it reads poorly, switch to the theme's lighter blue
  variant (`BLUE_A`, same hue lightened) — still "the theme's primary blue".
- [Theme download needs network on a fresh clone] → Accepted; identical to the
  intro scene's existing behavior.
- [Default task now presents two shows] → Intended deck behavior; users who want
  only the intro can still present `intro` directly.

## Migration Plan

Additive change: new module, new task, default task extended. Rollback is deleting
the `toc` module and reverting the two Taskfile lines; no intro or spec changes to
undo.

## Open Questions

- Exact arrow shade (`m.BLUE` vs its lighter variant) — resolved visually during
  the render check; does not change any spec text or the task breakdown.
  Resolved: `m.BLUE_A` (the theme blue lightened 0.2, `#587EB1`). `m.BLUE`
  (`#2F5E9E`) reads dim and muted on the black background; `BLUE_A` is close to
  the reference arrow (`#729FCF`) and stays "the theme's primary blue".