# Tasks

## 1. Shared palette and assets

- [x] 1.1 Add reference-traceable palette entries for Faster-GS steel blue `#2a6099`, shared-memory green `#127622`, the slide-26 rejection green, and any unresolved shared-memory stack color after checking the ODP inherited style; verify every new scene can import them and existing palette values are unchanged through Ruff and Pyrefly.
- [x] 1.2 Extract the two QR PNGs already embedded in `HPG Talk.odp` into descriptively named files under `assets/`; verify both files are valid PNGs and render the acknowledgements slide with them at the reference positions.

## 2. Motivation and throughput handoff

- [x] 2.1 Create `motivation.py` with the ODP-sourced grouped-bar builder and display slide 13, including the verbatim “Hz (higher is better)” axis, reference values, legend and navy/orange series; verify `uv run task motivation-build` renders the chart and its completed frame matches the extracted data and labels.
- [x] 2.2 Animate display slide 13 in the results order—title/number, axes and labels, individual baseline-grown bars, then legend—and close it with a black-card wipe plus automatic advance; verify the slide has no internal presenter boundary and its final frame is fully black.
- [x] 2.3 Add the closing full-frame paper-card wipe and `next_slide(auto_next=True)` after the held throughput slide 12; verify `uv run task throughput-build` produces a blank final frame and automatic handoff into the motivation show's identical blank first frame.

## 3. Recurring agenda and contribution checklists

- [x] 3.1 Add `toc_what_did_we_do` to `toc.py` using the existing agenda builder with display number 14 and the blue arrow on item 3; verify `uv run task toc_what_did_we_do-build` renders a fully formed static agenda that holds, then wipes to the auto-advancing white page.
- [x] 3.2 Create `contributions.py` with the shared checklist builder and four scene classes for display slides 15, 20, 23 and 25; verify all base rows remain aligned, only the selected green `✓` marks and gains appear, and each scene renders through its own build task.
- [x] 3.3 Give each contribution scene the confirmed white hand-off and closing behavior, including the final checklist wiping to a white card and auto-advancing into acknowledgements; verify automatic white-card cuts into the warp, batch, shared-memory and acknowledgements shows.

## 4. Warp-level culling module

- [x] 4.1 Create `warp.py` and automatically draw display slide 16 from the completed presentation-slide-9 diagram using shared blend primitives and existing crop assets; verify `uv run task warp-build` renders the opening diagram without an internal presenter boundary.
- [x] 4.2 On the first presenter click, transform display slide 16 into display slide 17 with the warp title/number, 4×8 sub-tile caption, inserted Stage 1.5 content, shifted common diagram elements and “using hit splats”; verify exactly one click occurs and common mobjects transform rather than being rebuilt as unrelated content.
- [x] 4.3 Add the automatic warp/sub-tile, Stage 1, Stage 1.5 and Stage 2 emphasis sequence using white masks like reference slides 22–25, then restore the complete pipeline without adding slide boundaries; verify each mask region and the restored final frame by inspecting rendered intermediate frames.
- [x] 4.4 On the second presenter click, draw display slide 18 with the green “Rejected from sub-tile!” box and two arrows while preserving the pipeline, then hold and wipe to the auto-advancing white card; verify there are exactly two presenter-controlled boundaries in the module and its final frame is blank white.

## 5. FLOP and batch-size charts

- [x] 5.1 Create `flops.py` using the shared grouped-bar builder with display slide 19, the ODP FLOP values, steel-blue Faster-GS and green Ours series; verify `uv run task flops-build` renders the results-style phases and correct completed chart.
- [x] 5.2 Close `flops` with the full-frame white-card wipe and automatic advance into the next contribution checklist; verify its final frame is blank white and playback advances without another click.
- [x] 5.3 Create `batch.py` with the ODP-sourced three-line chart and display slide 21 using navy, orange and yellow lines with reference markers; verify all eight batch-size values per dataset render and `uv run task batch-build` produces the initial 0–18 chart.
- [x] 5.4 On the batch module's first presenter click, transform to display slide 22 with the same data, 14–16% axis and number 22; verify line geometry and labels transform together, then close the module with a white-card wipe and automatic advance.

## 6. Shared-memory and acknowledgements scenes

- [x] 6.1 Create `shared_memory.py` with display slide 24's six vector stacks, labels, blue arrow, green additions, red 96-bit text and dashed padding cell; verify `uv run task shared_memory-build` renders the complete before/after diagram, excludes both ODP presenter-note sentences and closes with the white-card handoff.
- [x] 6.2 Create `acknowledgements.py` with the reference names, funding text, blank source/contact and conference labels, both extracted QR assets and bottom-right display number 26; verify `uv run task acknowledgements-build` renders the white final slide with its number, without an invented destination or closing blank-card transition.

## 7. Deck integration and verification

- [x] 7.1 Add isolated incremental go-task builds for every new scene, including the third agenda return and all four contribution scenes, with separate media directories and manifests; verify each task renders its own outputs and skips an unchanged rebuild.
- [x] 7.2 Update both `default` and `html` dependency lists and presentation command lists to the confirmed order: `intro toc results toc_how_did_we_know pipeline blend throughput motivation toc_what_did_we_do three_optimizations warp flops contributions_warp batch contributions_batch shared_memory contributions_all acknowledgements`; verify both lists match exactly and reference slide 34 is absent.
- [x] 7.3 Run `uv run ruff check .`, `uv run ruff format --check .` and `uv run pyrefly check`; verify all three complete without errors after the final scene edits.
- [x] 7.4 Render each changed or new show individually, then run the full `uv run task html` build; inspect the motivation/agenda handoffs, warp transform and all four spotlight frames, batch zoom, shared-memory diagram and final QR slide, and verify the offline deck ends on acknowledgements.
