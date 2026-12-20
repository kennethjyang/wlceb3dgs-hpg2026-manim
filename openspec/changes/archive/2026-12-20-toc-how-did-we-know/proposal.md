# Proposal

## Why

The reference deck revisits the agenda after the results (reference slide 7) to
re-mark the section before the "what did we do" material, and the rebuilt deck
currently skips that recap entirely: it hard-cuts from the bit-identical slide
straight into the pipeline slide. Inserting the recap between the two shows
also leaves two raw module cuts (results → recap, recap → pipeline) where every
other boundary in the deck already hides its cut behind a wipe to a blank card.

## What Changes

- Add a second manim-slides scene, `toc_how_did_we_know`, in the `toc` module
  reproducing reference slide 7: inverted dark agenda card, block arrow on the
  second item, slide number 7 bottom-right, shown fully formed (static hold, no
  entrance animation — the audience has seen this slide already).
- Place the new scene in the deck order between the results and pipeline
  presentations.
- End the results presentation with a wipe to a full-frame black blank card
  (the inverted agenda's background) that auto-advances, so the hard cut into
  the recap is invisible.
- End the new scene with a wipe to a full-frame white blank card that
  auto-advances into the pipeline presentation, matching the existing
  blank-card idiom.
- Add a go-task build for the new scene and extend the default present order.
- Remove the `START` slide-jump flag from the default task: manim-slides'
  `--sasn` indexes slides within the current scene, so it never opened a
  slide past the intro (user decision).
- The pipeline presentation is untouched.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `toc-presentation`: gains the mid-talk agenda-return slide (content,
  fade-in entrance after the black-card cut, closing white-card transition)
  and its own isolated scene build; its
  deck-playback requirement gains the new scene in the present order.
- `results-presentation`: gains the closing black-card transition after slide
  6; its deck-playback requirement gains the new scene in the present order.
- `pipeline-presentation`: its "Build animation" requirement gains the
  chrome fade-in entrance (delta amended in the unarchived pipeline-slide
  change, the capability's only pre-sync source).

## Impact

- `src/wlceb3dgs_hpg2026_manim/toc.py` — new scene class reusing the existing
  inverted-theme and agenda builders.
- `src/wlceb3dgs_hpg2026_manim/results.py` — closing wipe after slide 6.
- `Taskfile.yml` — new build task; default deps and present order updated.
- New build outputs: `slides/toc_how_did_we_know.json`,
  `slides/files/toc_how_did_we_know/`, `media/toc_how_did_we_know/`.
- No dependency changes; `pipeline.py` gains the chrome fade-in and its
  spec text is amended in the pipeline-slide change's delta.