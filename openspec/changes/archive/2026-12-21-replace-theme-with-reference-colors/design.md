# Design

## Context

All five scenes (`intro.py`, `toc.py`, `results.py`, `pipeline.py`,
`blend.py`) call `manim_themes.apply_theme(self, "Karma Light HC", ...)`
and read palette entries via `load_iterm2_theme` /
`convert_colors_to_manim_colors`. That call also globally overrides
manim's named colors, so several `Text` objects and `m.BLUE`/`m.GREEN`/
`m.GREY_*` uses have no explicit color of their own and only look right
because of the override. The reference deck `HPG Talk.odp` (in
`~/Documents/WLCEB3DGS Paper Assets/`) already carries explicit hexes
for the text runs and overlay (`#c9211e` rejection red, `#127622` dark
green, `#ffffff` white) and for its embedded chart objects (navy
`#004586`, green `#00a933`, orange `#ff420e`, yellow `#ffd320`, greys
`#cccccc`/`#e6e6e6`); the slide-9/13 diagram squares, cylinders and
ovals are vector shapes whose fills are only recoverable from the
rendered `HPG Talk.pdf`. See proposal.md for motivation.

## Goals / Non-Goals

**Goals:**

- Every rendered color matches the reference deck, sourced from one
  shared, role-named palette.
- Zero runtime dependency on `manim-themes`; no theme files in `media/`.
- Backgrounds and default-looking colors become explicit, so a scene
  renders correctly with no global side effects.

**Non-Goals:**

- Content, geometry, animation order, timing, typography, or slide
  numbering changes.
- A generic theming system: the palette is a flat, role-named constant
  set for this deck only.
- Changing `manim-slides` playback or the go-task build wiring.

## Decisions

### D1: One `reference_colors.py` module, `ManimColor` constants

Add `src/wlceb3dgs_hpg2026_manim/reference_colors.py` exporting
`ManimColor` constants named by role: `INK`/`PAPER` (black/white),
`REJECTION_RED`, `CHART_NAVY`, `CHART_GREEN`, `CHART_GREY_*`,
`DIAGRAM_YELLOW`, `DIAGRAM_BLUE`, `DIAGRAM_GREEN`, `AGENDA_BLUE`, and
the pipeline bar rungs. Scene modules import from it; no hex literal
lives in a scene module.

*Alternative — hex literals at each use site:* rejected; the same red
appears in `blend.py` three times and the same white/black in all five
scenes, and the pipeline spec previously forbade exactly this scatter.
*Alternative — keep ANSI-slot naming:* rejected; slots encode terminal
semantics (bright/dark variants) that do not map to the reference deck's
objects.

### D2: Extract hexes from the ODP first, sample the PDF only where needed

Apply-time extraction reads `content.xml`/`styles.xml` of
`HPG Talk.odp` with stdlib `zipfile` + `xml.etree` (style → `fo:color`,
`draw:fill-color`, `svg:stroke-color`, plus embedded chart objects) for
all text, overlay, and chart colors. Only the slide-9/13 diagram
fills/strokes (yellow squares, blue cylinders, oval cycle) come from
the PDF, preferring vector fill operators over pixel sampling. The
palette module's docstring records the source slide/shape for each
constant. The extraction script is a throwaway; only its verified
output (the constants) is committed.

*Alternative — hand-pick colors by eye from screenshots:* rejected;
unverifiable and already caused the current drift. *Alternative — a
committed ODP-parsing tool:* rejected (YAGNI); the deck is static.

### D3: Explicit backgrounds and explicit text colors everywhere

`apply_theme` currently supplies the white background on light slides
and, via its named-color override, black text. After removal, each
scene sets `self.camera.background_color` explicitly before its first
animation, and every `Text` that previously relied on the override
gains an explicit `color=` from the palette (intro title/authors/second
lines/number, results title/ticks/category labels/subtitle, blend
captions). This is the largest diff surface and the main regression
risk if a `Text` is missed (it would render white on white).

*Alternative — set `config` defaults per render:* rejected; global and
would leak between scenes in one invocation.

### D4: Drop the theme helpers, keep builder signatures

`apply_pipeline_theme` and `apply_inverted_theme` are deleted; their
call sites pass palette constants directly. `build_pipeline`,
`build_agenda`, `_build_cylinder`, and `_build_ovals` already take
colors as parameters, so their signatures survive unchanged — only the
values at the call sites change. `results.build_bar_chart` keeps taking
no palette argument but switches `m.BLUE`/`m.GREEN`/`m.GREY_*` to
palette constants internally (its current "read at call time" comment is
removed, since nothing is themed at call time anymore).

*Alternative — builders import the palette directly:* rejected; it would
remove the existing separation that made the helpers testable and
would touch every builder signature for no behavioral gain.

### D5: Dependency and doc cleanup in the same change

`uv remove manim-themes` (drops the `[tool.uv.sources]` git entry and
regenerates `uv.lock`), delete `media/*/themes/Karma Light HC.itermcolors`
(5 copies), and rewrite the two `AGENTS.md` theme rules (2.3, 4.3) plus
the 2.1 project description to state the reference-palette rule. The
`AGENTS.md` append-only convention is overridden here only for those
theme-specific lines, per the user's explicit request.

## Risks / Trade-offs

- [A `Text` missing an explicit color renders white-on-white] → Apply
  phase audits every `Text(` in the five modules against a checklist
  in tasks.md and renders each scene; first frames are inspected, not
  just exit codes.
- [Diagram hexes sampled from a rasterized PDF are approximate] →
  Prefer vector operators in the PDF; record the sampled source in the
  palette docstring; visually compare rendered slide 9/10 against the
  reference PDF page before calling the task done.
- [Slide-8 embedded chart object mapping (which `Object N` is the
  pipeline bar) is ambiguous] → Extraction task resolves it by matching
  chart series order/values to the slide-8 bar before choosing rungs;
  if unresolved, sample the PDF page 8 bar instead.
- [Removing the named-color override changes `m.BLUE_A`/`m.GOLD_*`
  uses that were silently remapped] → Those call sites are enumerated
  in tasks.md (pipeline base/accent, toc `block_arrow`) and replaced
  with explicit palette constants, not left to manim defaults.
- [Rollback cost] → Single feature branch; reverting the change
  restores `manim-themes`, the five theme files, and `uv.lock` from
  git history.

## Migration Plan

1. Create a feature branch (never commit to `main`).
2. Extract and verify the palette, then recolor scene by scene
   (intro → toc → results → pipeline → blend), rendering each scene
   after its edit.
3. Remove the dependency and theme files last, after all imports are
   gone; `uv run ruff check .`, `uv run ruff format --check .`, and
   `uv run pyrefly check` must pass, and a grep for `manim_themes`,
   `THEME_NAME`, and `apply_theme` must return zero hits.
4. Rollback: revert the branch's commits; the theme files and lockfile
   come back with them.

## Open Questions

None. The only unknowns (diagram hexes, slide-8 chart mapping) are
resolved inside the extraction task by the D2 procedure and do not
change the specs, approach, or task breakdown.
