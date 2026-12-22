# Tasks

## 1. Extract the reference palette

- [x] 1.1 Extract explicit hexes from `HPG Talk.odp` (`content.xml`/`styles.xml`, embedded chart objects) with a throwaway stdlib `zipfile`/`xml.etree` script — covering `#c9211e` rejection red, `#127622` dark green, `#ffffff`/`#000000`, chart navy `#004586`, chart green `#00a933`, orange `#ff420e`, yellow `#ffd320`, greys `#cccccc`/`#e6e6e6` — and verify each value against the shape/text-run it came from
- [x] 1.2 Resolve which embedded chart `Object N` is the slide-8 runtime bar and read its series rungs and highlight color; if the mapping cannot be resolved unambiguously, sample the bar fills/strokes from `HPG Talk.pdf` page 8 instead and record the source
- [x] 1.3 Extract the slide-9/13 diagram colors (yellow squares, funnel lines, cylinder fill/outline, oval cycle) from the vector fill/stroke operators in `HPG Talk.pdf`, falling back to pixel sampling only where no vector operator exists, and verify them visually against the PDF pages
- [x] 1.4 Create `src/wlceb3dgs_hpg2026_manim/reference_colors.py` exporting role-named `ManimColor` constants (ink/paper, rejection red, chart navy/green/orange/yellow/greys, diagram yellow/blue/green, agenda blue, pipeline bar rungs), each documented with its ODP slide/shape or PDF source; verify by importing the module and printing every constant's hex

## 2. Recolor the scenes

- [x] 2.1 `intro.py`: delete the `manim_themes` import and `apply_theme` call, set the scene background explicitly to white, and give every `Text` an explicit ink color; verify by rendering the scene and confirming black text on white with no theme file present
- [x] 2.2 `toc.py`: delete `apply_inverted_theme` and all `manim_themes` imports, set the background explicitly to black in both `toc` and `toc_how_did_we_know`, pass explicit white/black from the palette into `build_agenda`, and recolor `block_arrow` from the reference agenda blue; verify by rendering both scenes and confirming white content on black with the blue arrow
- [x] 2.3 `results.py`: delete the theme calls and `THEME_NAME`, recolor `build_bar_chart` (baseline bars to chart navy, Ours bar/arrow/percentages to chart green, axes/gridlines to chart greys), give the title, tick labels, category labels and subtitle explicit ink colors, keep slide 6's black 50%-opacity boxes with white text, and set the closing card explicitly to black; verify by rendering and confirming the chart colors and slide 6 match the reference
- [x] 2.4 `pipeline.py`: delete `apply_pipeline_theme` and all `manim_themes` imports, recolor blocks from the slide-8 rungs and the Blend stage from the reference highlight, keep labels white and title/caption/number black on an explicit white background, and set the closing blank card explicitly to white; verify by rendering and confirming the Blend block reads as an accent with legible labels
- [x] 2.5 `blend.py`: delete the theme calls, `THEME_NAME` and `BLEND_MEDIA_DIR`, replace `amber`/`blue`/`green`/`red`/`foreground`/`background` with palette constants (yellow squares, blue cylinders, blue/yellow/green oval cycle, rejection red on white, black captions), set the background explicitly to white, and audit every `Text` for an explicit color; verify by rendering and comparing slide 9 and slide 10 against `HPG Talk.pdf` pages 9 and 13

## 3. Remove the plugin and update docs

- [x] 3.1 Run `uv remove manim-themes` and delete `media/*/themes/Karma Light HC.itermcolors` (5 copies); verify `uv sync` succeeds and `grep -rn "manim_themes\|apply_theme\|THEME_NAME" src` returns no hits
- [x] 3.2 Update `AGENTS.md`: drop `manim-themes` from the 2.1 project description, replace the 2.3 "Use theme colors instead of the reference presentation colors" rule with the reference-palette rule, and replace the 4.3 theming section with the shared-palette rule; verify by reading the three edited sections

## 4. Verify the whole deck

- [x] 4.1 Run `uv run ruff check .`, `uv run ruff format --check .`, and `uv run pyrefly check`; verify all three exit clean
- [x] 4.2 Render all five scenes at 1080p (`intro`, `toc`, `toc_how_did_we_know`, `results`, `pipeline`, `blend`) and visually inspect first frames and final frames of each for wrong or invisible colors; verify no scene relies on a theme file
- [x] 4.3 Confirm no hex literal remains in any scene module (`grep -rnE '#[0-9a-fA-F]{6}' src/wlceb3dgs_hpg2026_manim/*.py` returns only `reference_colors.py`); verify the grep output

## Workflow follow-up

- Archive the change after the project's review requirements are satisfied.
- Verify the archived result.
