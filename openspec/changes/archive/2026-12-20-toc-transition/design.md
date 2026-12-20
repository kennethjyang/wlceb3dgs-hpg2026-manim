# Design

## Context

`intro` and `toc` are separate manim-slides shows played back-to-back. Manim Slides' `Wipe` shifts and fades mobjects within one scene; it cannot animate the player's cross-scene hard cut or animate the camera background. The existing agenda builder returns the full group, slide number, items, and optional arrow, while slide 4 already transforms the number and draws the arrow.

## Goals / Non-Goals

**Goals:**

- Preserve separate scene builds and the existing playback order.
- Keep the transition implementation local to the intro and agenda scenes.

**Non-Goals:**

- No changes to the title-to-slide-2 wipe, slide 4 number transform or arrow, dependencies, or build-task wiring.

## Decisions

### D1 — Wipe in a full-frame black rectangle

After a new `next_slide()` boundary, wipe the existing second-slide group out and a full-frame black rectangle in. This makes the black state its own transitional slide. Changing the camera background is not an alternative because background changes are instantaneous rather than a wipe.

### D2 — Keep the cross-scene hard cut

Leave `intro` and `toc` as separate shows; the player performs the hard cut from the black transitional slide to the agenda show. The black transitional slide is marked `auto_next`, so the cut — and the agenda text draw-in that follows it — happens automatically when its playback ends, without a key press. Merging the scenes is rejected because it changes playback and build structure without being needed for this transition.

### D3 — Static agenda chrome, drawn text

On the first agenda slide, add the number `3` and footer rule statically on the black background, then draw the title and three agenda items with Manim's text drawing animation. This preserves the existing numbering and layout behavior while limiting entrance animation to the confirmed text scope. Showing the full agenda group at the cut is rejected, and fading the text is rejected because it is not a draw-in.

### D4 — Leave slide 4 unchanged

After the first agenda slide's text entrance, retain the existing slide boundary, number `3` to `4` transform, and block-arrow draw-in.

## Risks / Trade-offs

- [Wipe only moves mobjects] → use a full-frame black rectangle rather than relying on camera background animation, and verify that the final frame is fully black.
- [Zero-animation slides can be dropped] → the black transition has a wipe animation and the first agenda slide has text drawing animations before the next boundary.
- [Cross-scene transitions are unsupported] → keep the wipe before the player hard cut and do not attempt to animate the agenda entrance across shows.

## Migration Plan

Implement in `intro.py` and `toc.py`, render both scenes and the full deck, and visually verify the transition. Rollback means removing the black transitional slide and restoring the fully formed first agenda slide; no dependency changes are required.
