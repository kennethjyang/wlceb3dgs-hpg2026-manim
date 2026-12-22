# Design

## Context

The deck uses separate `manim-slides` modules and explicit white-to-blank handoffs between shows. `blend.py` already contains the memory-cylinder, splat-oval, crop geometry, and square-outline construction needed by the throughput diagram. The project already depends on Typst, and `manim-slides` supports automatic advancement through `next_slide(auto_next=True)` in both the desktop player and offline HTML output.

Reference pages 14 and 15 are successive build phases of presentation slide 11; reference page 16 becomes presentation slide 12. Reference page 15's vertically compressed arrangement is intentionally not copied.

## Goals / Non-Goals

**Goals:**

- Keep the equation and its annotations continuously animated across the slide 11→12 boundary.
- Reuse blend-diagram geometry and assets rather than duplicating the visual language.
- Make the cross-module handoff automatic and visually continuous while requiring a presenter action for the internal slide 11→12 transition.

**Non-Goals:**

- Recreating the omitted reference pages 10–12 or changing existing slide numbers.
- Rounding the rejection overlay or unrelated rectangular layout elements.
- Adding a general equation-rendering framework or new dependencies.

## Decisions

### D1: One scene with two slide boundaries
Implement `throughput` as one `manim-slides` scene with slide 11's title, equation, and annotations followed by `next_slide()` without `auto_next`, then slide 12's transform and fade-in. This preserves object identity across the boundary, which is necessary for true transforms, and leaves slide 12 under presenter control. Alternatives of separate scenes or static slide images would require a wipe or cut and would lose the requested morph.

### D2: Typst SVG compiled at render time
Compile the equation to SVG using the existing `typst` Python package, load it with Manim's SVG support, and animate the resulting vector mobject with a draw/write-style entrance. A temporary SVG under Manim's media/cache area avoids committing generated artwork. This preserves vector text and fractions; rasterizing the equation would make the draw animation and scaling less suitable. If Typst SVG import proves incompatible with Manim's path parser, the fallback is a committed, reviewed SVG asset produced by the same Typst source rather than substituting a different equation typesetter.

### D3: Reuse blend visual primitives
Extract or share only the cylinder and rendered-square helpers needed by both modules. Reuse `assets/blend_region.png` for the rendered square. Keep the existing blend geometry and palette unchanged except for rounded square outlines; a broad refactor of the blend animation is unnecessary. Alternatives of copying the cylinder code or cropping another asset would create drift and duplicate assets.

### D4: Consistent hidden-cut handoff
Change the end of `blend` from its current manual ending to a full-frame white-card wipe followed by `next_slide(auto_next=True)`. Start `throughput` on the identical blank frame, then draw its title and equation. This follows the existing pipeline-to-blend pattern and avoids a visible module cut. The transition from slide 11 to slide 12 remains a true animation inside `throughput`, started by the presenter's `next_slide()`, not a blank-card wipe or automatic advance.

### D5: Rounded outlines only
Replace the four orange square outlines on slides 9/10 and slide 12's rendered-square outline with rounded rectangles while retaining their centers, sizes, strokes, funnel/right connector endpoints, and crop placement. Do not round the red rejection overlay or memory-block bodies. A shared rounded-square helper can keep corner radius and stroke treatment consistent without changing unrelated shapes.

### D6: Manim default font, no reference fonts
Drop font selection from the reference presentation everywhere. Throughput
`Text` objects set no `font`, so Manim's default applies, and the Typst
equation source drops its `Liberation Serif` pin. The other modules already
set no font, so this policy needs no change there. Pinning a reference font
was a visual approximation that drifted from the rest of the deck; the
default font is the only consistent choice across modules.

## Risks / Trade-offs

- Typst SVG path structure may differ from Manim's expected SVG subset → Compile a representative equation first and inspect imported paths; use a committed Typst-produced SVG fallback if runtime import fails.
- Long transformed captions may overlap the equation or diagram during interpolation → Render slide 11's hold and slide 12's completed frame, then inspect intermediate transition frames for collisions.
- Rounded rectangles can shift connector attachment points → Derive connector endpoints from the rounded outline geometry and visually check both slides 9/10.
- Desktop and HTML players handle automatic advancement differently → Verify both `manim-slides present` behavior where practical and the generated offline HTML controls.

## Migration Plan

1. Implement the rounded square outlines and blend-to-throughput blank-card handoff.
2. Add the throughput scene, Typst equation asset generation, presenter-controlled slide 11→12 transition, and stage-diagram build.
3. Add incremental render tasks and place `throughput` after `blend` in presentation and HTML task order.
4. Run Ruff, formatting, and Pyrefly; render `blend` and `throughput`, inspect completed and intermediate frames, verify automatic cross-module playback and presenter-controlled slide 11→12 advancement. Roll back by removing the new show from task order and reverting the blend handoff and rounded-outline edits.
