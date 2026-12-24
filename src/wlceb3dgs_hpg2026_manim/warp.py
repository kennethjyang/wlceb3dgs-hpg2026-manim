"""Warp-level culling module for the HPG 2026 presentation.

Reference slides 20-26 as three display slides 16-18 in one scene with
exactly two presenter-controlled boundaries. Slide 16 fades in the
completed presentation-slide-9 diagram, reusing the blend module's
primitives and crop assets. The first click transforms it in place
into the warp pipeline (Stage 1.5 inserted, Stage 2 now using hit
click reveals the "Rejected from sub-tile!" resolution and tints the
rejected splat ovals orange. Layout
coordinates derive from the reference deck's ODP source (slides
20-26), converted with the same formula as :mod:`blend`.
"""

from __future__ import annotations

import math

import manim as m
from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Create,
    FadeIn,
    FadeOut,
    ImageMobject,
    Rectangle,
    Text,
    Transform,
    VGroup,
    Write,
    config,
)
from manim_slides import Slide

from wlceb3dgs_hpg2026_manim.blend import (
    ASSETS_DIR,
    BIG_CENTER,
    BIG_SIDE,
    CAPTION_BIG_CENTER,
    CAPTION_FONT,
    CAPTION_ONE_CENTER,
    CAPTION_TWO_CENTER,
    DIAGRAM_SHIFT,
    DRAM_CENTER,
    DRAM_SIZE,
    INSCRIBED_CENTER,
    INSCRIBED_SIDE,
    OVAL_SCALE,
    OVALS_OUTER,
    OVALS_TOUCHING,
    PANEL_CENTER,
    PANEL_WIDTH,
    RIGHT_SQUARE_CENTER,
    RIGHT_SQUARE_SIDE,
    SEL_CENTER,
    SEL_SIDE,
    SHARED_CENTER,
    SHARED_SIZE,
    SQUARE_STROKE_WIDTH,
    TEXT_LINE_SPACING,
    _build_box,
    _build_connector,
    _build_cylinder,
    _build_ovals,
    _build_square,
)
from wlceb3dgs_hpg2026_manim.reference_colors import (
    CHART_ORANGE,
    DIAGRAM_BLUE,
    DIAGRAM_GREEN,
    INK,
    PAPER,
    REJECTION_GREEN,
)

# Slide-17 geometry: the warp sub-tile sits under the slide-16 big
# square; the Stage 1.5 square and the rendered output square live at
# the right end of the pipeline.
SUBTILE_CENTER = (-5.312, -0.250, 0)
SUBTILE_SIDE = 1.683
# Inner rectangle of the warp sub-tile, its right edge flush with the
# warp square's right edge (-4.4705); top/bottom meet the connector
# lines at y 0.583 / -0.048.
SUBTILE_INNER_CENTER = (-4.892, 0.268, 0)
SUBTILE_INNER_SIZE = (0.842, 0.631)
STAGE15_SQUARE_CENTER = (2.498, 0.310, 0)
STAGE15_SQUARE_SIZE = (0.842, 0.631)

# Stage 1.5 oval cluster anchor: mirrors the left warp pair - the
# cloud sits lower-left of the warp square by the same offset the
# slide-17 sub-tile's inner warp rectangle does, so both squares
# surround their ovals in the same arrangement.
STAGE15_OVALS_CENTER = (2.078, -0.208, 0)
# Rendered output square: the slide-16 right square, morphed in place
# into a border around the rendered photo.
RENDERED_SQUARE_CENTER = (4.868, 0.310, 0)
RENDERED_SQUARE_SIDE = 1.20
SHARED_CENTER_17 = (-1.738, 0.034)
DRAM_CENTER_17 = (-1.730, -2.166)
# Slide-16 splat geometry is reused on slide 17: the warp and Stage
# 1.5 clusters are remaps of OVALS_TOUCHING/OVALS_OUTER, not new
# ODP-extracted sets.

# Caption left-edge x positions on slide 17 (ODP caption frames
# gr68-gr71), anchored LEFT so text does not run off the frame edge.
CAPTION_WARP_LEFT = -6.618
CAPTION_ONE_LEFT_17 = -3.470
CAPTION_MID_LEFT = 0.424
CAPTION_TWO_LEFT_17 = 4.029
# Caption row top, lowered so the block clears the title.
CAPTION_Y_17 = 2.55
# Slide-17 captions run slightly smaller than slide 16's so the four
# columns fit side by side.
CAPTION_FONT_17 = 20

# Rejection box on slide 18 (ODP slide 26, gr79): top edge level with
# the diagram's lower splat row, arrows out of its top corners to the
# left and right splat clusters.
REJECTION_CENTER = (-1.992, -3.30, 0)
REJECTION_SIZE = (6.106, 0.878)
REJECTION_ARROWS = (
    ((-5.045, -2.861, 0), (-5.820, -0.943, 0)),
    ((0.953, -2.861, 0), (1.178, -1.092, 0)),
)

# The nine slide-16 splat specs, shared by the slide-17 warp cluster
# and the Stage 1.5 cluster.
_WARP_OVAL_SPECS = OVALS_TOUCHING + OVALS_OUTER


def _caption(text: str, center: tuple[float, float, float]) -> Text:
    """Build a caption with a bold stage heading."""
    heading = text.splitlines()[0]
    return Text(
        text,
        font_size=CAPTION_FONT,
        color=INK,
        t2w={heading: BOLD},
        line_spacing=TEXT_LINE_SPACING,
    ).move_to(center)


def _caption_left(
    text: str,
    left_x: float,
    y: float,
    font_size: int = CAPTION_FONT_17,
) -> Text:
    """Build a caption anchored by its left edge at *left_x*, row at *y*.

    ODP caption frames give a left edge, not a center; anchoring LEFT
    keeps the widest line inside the frame. Anchored by the top edge
    so the caption's first line sits at *y* regardless of line count.
    """
    heading = text.splitlines()[0]
    return Text(
        text,
        font_size=font_size,
        color=INK,
        t2w={heading: BOLD},
        line_spacing=0.85,
    ).move_to((left_x, y, 0), aligned_edge=LEFT + UP)


def _slide17_oval_center(
    center: tuple[float, float], anchor: tuple[float, float, float]
) -> tuple[float, float, float]:
    """Map a slide-16 oval center into its slide-17 cluster position.

    :param center: unshifted slide-16 oval center.
    :param anchor: slide-17 cluster center (sub-tile or Stage 1.5).
    :return: the remapped center, scaled to the slide-17 0.8 layout.
    """
    return (
        anchor[0] + (center[0] - BIG_CENTER[0]) * 0.8,
        anchor[1] + (center[1] - BIG_CENTER[1]) * 0.8,
        0.0,
    )


def _oval_hits_square(
    spec: tuple[tuple[float, float], float, float, float],
    anchor: tuple[float, float, float],
    square_center: tuple[float, float, float],
    square_size: tuple[float, float],
) -> bool:
    """True when the remapped oval shares any point with the square.

    The oval is remapped into the cluster anchored at *anchor* (the
    sub-tile or the Stage 1.5 cluster) and tested against the
    *square_center*/*square_size* rectangle. The oval outline is tested
    against the rectangle and the rectangle corners against the oval
    outline, so an oval either crossing or swallowing the square both
    count as intersecting.
    """
    (cx, cy), width, height, rotation = spec
    px, py, _ = _slide17_oval_center((cx, cy), anchor)
    a = width * OVAL_SCALE * 0.8 / 2
    b = height * OVAL_SCALE * 0.8 / 2
    theta = math.radians(rotation)
    cos_t, sin_t = math.cos(theta), math.sin(theta)
    x0 = square_center[0] - square_size[0] / 2
    x1 = square_center[0] + square_size[0] / 2
    y0 = square_center[1] - square_size[1] / 2
    y1 = square_center[1] + square_size[1] / 2
    for step in range(720):
        t = 2 * math.pi * step / 720
        ox = a * math.cos(t)
        oy = b * math.sin(t)
        x = px + ox * cos_t - oy * sin_t
        y = py + ox * sin_t + oy * cos_t
        if x0 <= x <= x1 and y0 <= y <= y1:
            return True
    for x, y in ((x0, y0), (x0, y1), (x1, y0), (x1, y1)):
        dx, dy = x - px, y - py
        u = dx * cos_t + dy * sin_t
        v = -dx * sin_t + dy * cos_t
        if (u / a) ** 2 + (v / b) ** 2 <= 1:
            return True
    return False


# Indices into _WARP_OVAL_SPECS whose cluster remap never enters its
# square: the sub-tile and Stage 1.5 clusters' rejected splats, tinted
# orange when slide 18 reveals.
_WARP_EXCLUDED = tuple(
    i
    for i, spec in enumerate(_WARP_OVAL_SPECS)
    if not _oval_hits_square(
        spec, SUBTILE_CENTER, SUBTILE_INNER_CENTER, SUBTILE_INNER_SIZE
    )
)
_STAGE15_EXCLUDED = tuple(
    i
    for i, spec in enumerate(_WARP_OVAL_SPECS)
    if not _oval_hits_square(
        spec, STAGE15_OVALS_CENTER, STAGE15_SQUARE_CENTER, STAGE15_SQUARE_SIZE
    )
)


class warp(Slide):
    """Present the warp-level-culling pipeline, then its rejection."""

    def construct(self) -> None:
        """Fade in slide 16, morph to slide 17, then reveal slide 18."""
        self.camera.background_color = PAPER
        foreground = INK
        background = PAPER
        blue = DIAGRAM_BLUE
        green = DIAGRAM_GREEN

        # --- Display slide 16: the completed presentation-slide-9
        # diagram, already fully formed (the audience has just seen it
        # in the blend module) - fade it in briefly, do not re-animate.
        title = Text("Faster-GS's blend kernel", font_size=44, color=foreground)
        title.to_edge(UP, buff=0.5)
        number_16 = Text("16", font_size=28, color=foreground)
        number_16.to_corner(DOWN + RIGHT, buff=0.35)

        tile = ImageMobject(str(ASSETS_DIR / "blend_tile.png"))
        tile.width = PANEL_WIDTH
        tile.move_to(PANEL_CENTER)
        tile.shift(UP * DIAGRAM_SHIFT)

        selection = _build_square(SEL_CENTER, SEL_SIDE, sharp_corners=(2, 3))
        selection.shift(UP * DIAGRAM_SHIFT)
        selection.set_z_index(1, family=True)

        # All slide-16 mobjects are built before this single fade-in;
        # the slide-17 morph below transforms the same variables.

        big_square = _build_square(BIG_CENTER, BIG_SIDE, sharp_corners=(0, 1))
        big_square.shift(UP * DIAGRAM_SHIFT)
        big_square.set_z_index(1, family=True)
        funnel = VGroup(
            _build_connector(
                selection.get_right() + UP * SEL_SIDE / 2,
                big_square.get_left() + UP * BIG_SIDE / 2,
            ),
            _build_connector(
                selection.get_right() + DOWN * SEL_SIDE / 2,
                big_square.get_left() + DOWN * BIG_SIDE / 2,
            ),
        )
        funnel.set_z_index(0, family=True)
        big_caption = Text(
            "16 x 16 thread block\nis assigned to\n16 x 16 pixel tile",
            font_size=CAPTION_FONT,
            color=foreground,
            line_spacing=TEXT_LINE_SPACING,
        ).move_to(CAPTION_BIG_CENTER)
        big_caption.shift(UP * DIAGRAM_SHIFT)
        ovals_touching = _build_ovals(
            OVALS_TOUCHING, (blue, green, blue, green, blue, green)
        )
        ovals_touching.shift(UP * DIAGRAM_SHIFT)
        ovals_outer = _build_ovals(OVALS_OUTER, (green, blue, green))
        ovals_outer.shift(UP * DIAGRAM_SHIFT)
        ovals_touching.set_z_index(-1, family=True)
        ovals_outer.set_z_index(-1, family=True)
        # Flat view of the nine splat ovals, shared by the slide-17
        # remap and the slide-18 rejection tint.
        warp_ovals = VGroup(*ovals_touching, *ovals_outer)
        # (slide-16 mobjects built above; faded in below)

        shared = _build_cylinder(
            "Thread Block\nShared Memory",
            SHARED_CENTER,
            SHARED_SIZE,
            blue,
            foreground,
            background,
            22,
        )
        shared.shift(UP * DIAGRAM_SHIFT)
        dram = _build_cylinder(
            "GPU DRAM", DRAM_CENTER, DRAM_SIZE, blue, foreground, background, 28
        )
        dram.shift(UP * DIAGRAM_SHIFT)
        dram_arrow = m.Arrow(
            start=dram.get_top() + UP * 0.12,
            end=shared.get_bottom() + DOWN * 0.12,
            buff=0,
            stroke_width=SQUARE_STROKE_WIDTH,
            color=foreground,
        )
        stage1 = _caption(
            "Stage 1:\n16 x 16 threads\ncollaboratively fetch\n256 splats from DRAM",
            CAPTION_ONE_CENTER,
        )
        stage1.shift(UP * DIAGRAM_SHIFT)
        shared.set_z_index(2, family=True)
        # (cylinders, arrow and captions built above)

        stage2 = _caption(
            "Stage 2:\nEach thread\nrenders 1 pixel\nusing fetched splats",
            CAPTION_TWO_CENTER,
        )
        stage2.shift(UP * DIAGRAM_SHIFT)
        inscribed = _build_square(
            INSCRIBED_CENTER, INSCRIBED_SIDE, sharp_corners=(2, 3)
        )
        inscribed.shift(UP * DIAGRAM_SHIFT)
        inscribed.set_z_index(1, family=True)
        right_square = _build_square(
            RIGHT_SQUARE_CENTER, RIGHT_SQUARE_SIDE, sharp_corners=(0, 1)
        )
        right_square.shift(UP * DIAGRAM_SHIFT)
        right_square.set_z_index(1, family=True)
        right_lines = VGroup(
            _build_connector(
                inscribed.get_right() + UP * INSCRIBED_SIDE / 2,
                right_square.get_left() + UP * RIGHT_SQUARE_SIDE / 2,
            ),
            _build_connector(
                inscribed.get_right() + DOWN * INSCRIBED_SIDE / 2,
                right_square.get_left() + DOWN * RIGHT_SQUARE_SIDE / 2,
            ),
        )
        right_lines.set_z_index(0, family=True)
        region = ImageMobject(str(ASSETS_DIR / "blend_region.png"))
        region.height = RIGHT_SQUARE_SIDE - 0.08
        region.move_to(RIGHT_SQUARE_CENTER)
        region.shift(UP * DIAGRAM_SHIFT)
        # (stage-2 mobjects built above)
        self.play(
            FadeIn(
                m.Group(
                    title,
                    number_16,
                    tile,
                    selection,
                    funnel,
                    ovals_touching,
                    ovals_outer,
                    big_square,
                    big_caption,
                    shared,
                    dram,
                    dram_arrow,
                    stage1,
                    stage2,
                    inscribed,
                    right_square,
                    right_lines,
                    region,
                )
            ),
            run_time=0.5,
        )
        self.wait()
        self.next_slide()

        # --- Display slide 17: transform in place. Common mobjects move
        # to the compressed layout; the sub-tile and Stage 1.5 draw in.
        number_17 = Text("17", font_size=28, color=foreground)
        number_17.to_corner(DOWN + RIGHT, buff=0.35)
        warp_title = Text("Warp-level culling", font_size=44, color=foreground)
        warp_title.to_edge(UP, buff=0.5)

        warp_caption = Text(
            "32-thread warp\nis assigned to\n4 x 8 pixel sub-tile",
            font_size=CAPTION_FONT_17,
            color=foreground,
            line_spacing=TEXT_LINE_SPACING,
        ).move_to((CAPTION_WARP_LEFT, CAPTION_Y_17, 0), aligned_edge=LEFT + UP)
        stage1_17 = _caption_left(
            "Stage 1:\n16 x 16 threads\ncollaboratively fetch\n256 splats from DRAM",
            CAPTION_ONE_LEFT_17,
            CAPTION_Y_17,
        )
        stage1_5 = _caption_left(
            "Stage 1.5:\n32 threads\ncollaboratively hit-test\n32 splats from SM",
            CAPTION_MID_LEFT,
            CAPTION_Y_17,
        )
        stage2_17 = _caption_left(
            "Stage 2:\nEach thread\nrenders 1 pixel\nusing hit splats",
            CAPTION_TWO_LEFT_17,
            CAPTION_Y_17,
        )

        # The tile square: the slide-16 big square, morphed in place;
        # all four corners rounded.
        subtile = _build_square(SUBTILE_CENTER, SUBTILE_SIDE)
        subtile.set_z_index(1, family=True)
        # The warp rectangle inside it, flush with the tile's right edge;
        # sharp right corners where the connectors spring from.
        subtile_inner = _build_box(
            SUBTILE_INNER_CENTER,
            SUBTILE_INNER_SIZE[0],
            SUBTILE_INNER_SIZE[1],
            sharp_corners=(2, 3),
        )
        subtile_inner.set_z_index(1, family=True)
        # The slide-16 splat clusters, remapped to fill the warp
        # square: same oval specs (same count, colors, rotations),
        # shifted and shrunk so Transform carries them across.
        ovals_left_17 = VGroup(
            *(
                oval.copy()
                .scale(0.8)
                .move_to(_slide17_oval_center(spec[0], SUBTILE_CENTER))
                for oval, spec in zip(warp_ovals, _WARP_OVAL_SPECS, strict=True)
            )
        )
        ovals_left_17.set_z_index(-1, family=True)
        # Stage 1.5 cluster, remapped from the same slide-16 ovals
        # around the Stage 1.5 square.
        ovals_right_17 = VGroup(
            *(
                oval.copy()
                .scale(0.8)
                .move_to(_slide17_oval_center(spec[0], STAGE15_OVALS_CENTER))
                for oval, spec in zip(warp_ovals, _WARP_OVAL_SPECS, strict=True)
            )
        )
        ovals_right_17.set_z_index(-1, family=True)

        shared_17 = _build_cylinder(
            "Thread Block\nShared Memory",
            SHARED_CENTER_17,
            SHARED_SIZE,
            blue,
            foreground,
            background,
            22,
        )
        dram_17 = _build_cylinder(
            "GPU DRAM", DRAM_CENTER_17, DRAM_SIZE, blue, foreground, background, 28
        )
        dram_arrow_17 = m.Arrow(
            start=dram_17.get_top() + UP * 0.12,
            end=shared_17.get_bottom() + DOWN * 0.12,
            buff=0,
            stroke_width=SQUARE_STROKE_WIDTH,
            color=foreground,
        )

        # Stage 1.5 square: a sharp-cornered rectangle whose left edge
        # meets the shared-memory lines and whose right edge feeds the
        # rendered square.
        stage15_square = _build_box(
            STAGE15_SQUARE_CENTER,
            STAGE15_SQUARE_SIZE[0],
            STAGE15_SQUARE_SIZE[1],
            sharp_corners=(0, 1, 2, 3),
        )
        stage15_square.set_z_index(1, family=True)
        # Rendered output square: the slide-16 right square, morphed
        # in place and bordered around the photo.
        rendered_square = _build_square(
            RENDERED_SQUARE_CENTER, RENDERED_SQUARE_SIDE, sharp_corners=(0, 1)
        )
        rendered_square.set_z_index(1, family=True)
        region_17 = ImageMobject(str(ASSETS_DIR / "blend_region.png"))
        # Square photo, centered in the rendered square with a small
        # border margin.
        region_17.height = RENDERED_SQUARE_SIDE - 0.12
        region_17.move_to(RENDERED_SQUARE_CENTER)
        region_17.set_z_index(0, family=True)
        # Left connectors: warp rectangle -> shared memory, top and
        # bottom, springing from the warp's sharp right corners.
        inner_right = SUBTILE_INNER_CENTER[0] + SUBTILE_INNER_SIZE[0] / 2
        inner_top = SUBTILE_INNER_CENTER[1] + SUBTILE_INNER_SIZE[1] / 2
        inner_bottom = SUBTILE_INNER_CENTER[1] - SUBTILE_INNER_SIZE[1] / 2
        left_connectors = VGroup(
            _build_connector(
                (inner_right, inner_top, 0),
                (shared_17.get_left()[0], 0.625, 0),
            ),
            _build_connector(
                (inner_right, inner_bottom, 0),
                (shared_17.get_left()[0], -0.006, 0),
            ),
        )
        left_connectors.set_z_index(0, family=True)
        # Right connectors through the Stage 1.5 square: shared memory
        # -> square -> rendered output, top and bottom.
        right_connectors = VGroup(
            _build_connector(
                (shared_17.get_right()[0], 0.625, 0),
                (STAGE15_SQUARE_CENTER[0] - STAGE15_SQUARE_SIZE[0] / 2, 0.625, 0),
            ),
            _build_connector(
                (shared_17.get_right()[0], -0.006, 0),
                (STAGE15_SQUARE_CENTER[0] - STAGE15_SQUARE_SIZE[0] / 2, -0.006, 0),
            ),
            _build_connector(
                (STAGE15_SQUARE_CENTER[0] + STAGE15_SQUARE_SIZE[0] / 2, 0.625, 0),
                (
                    RENDERED_SQUARE_CENTER[0] - RENDERED_SQUARE_SIDE / 2,
                    RENDERED_SQUARE_CENTER[1] + RENDERED_SQUARE_SIDE / 2,
                    0,
                ),
            ),
            _build_connector(
                (STAGE15_SQUARE_CENTER[0] + STAGE15_SQUARE_SIZE[0] / 2, -0.006, 0),
                (
                    RENDERED_SQUARE_CENTER[0] - RENDERED_SQUARE_SIDE / 2,
                    RENDERED_SQUARE_CENTER[1] - RENDERED_SQUARE_SIDE / 2,
                    0,
                ),
            ),
        )
        right_connectors.set_z_index(0, family=True)

        # The photo, selection square and tile funnel do not exist on
        # the warp slide. The big square morphs into the warp sub-tile
        # (all four corners rounded), the ovals
        # remap into it, and the slide-16 right square morphs into the
        # bordered rendered square. The inscribed square becomes the
        # sharp Stage 1.5 square; the Stage 1.5 caption and ovals
        # draw in around it.
        self.play(
            FadeOut(tile),
            FadeOut(selection),
            FadeOut(funnel),
            FadeOut(right_lines),
            Transform(big_square, subtile),
            Transform(inscribed, stage15_square),
            Transform(right_square, rendered_square),
            Transform(warp_ovals, ovals_left_17),
        )
        self.play(
            Transform(title, warp_title),
            Transform(number_16, number_17),
            Transform(big_caption, warp_caption),
            Transform(shared, shared_17),
            Transform(dram, dram_17),
            Transform(dram_arrow, dram_arrow_17),
            Transform(stage1, stage1_17),
            Transform(stage2, stage2_17),
            Transform(region, region_17),
        )
        self.play(
            Create(left_connectors),
            Create(right_connectors),
            Create(subtile_inner),
            FadeIn(ovals_right_17),
            Write(stage1_5),
        )
        self.wait()
        self.next_slide()

        # --- Display slide 18: rejection box and arrows over the
        # restored pipeline.
        number_18 = Text("18", font_size=28, color=foreground)
        number_18.to_corner(DOWN + RIGHT, buff=0.35)
        rejection_box = Rectangle(
            width=REJECTION_SIZE[0],
            height=REJECTION_SIZE[1],
            fill_color=background,
            fill_opacity=1,
            stroke_color=REJECTION_GREEN,
            stroke_width=SQUARE_STROKE_WIDTH,
        ).move_to(REJECTION_CENTER)
        rejection_box.set_z_index(11, family=True)
        rejection_text = Text(
            "Rejected from sub-tile!",
            font_size=32,
            color=REJECTION_GREEN,
            weight=BOLD,
        ).move_to(REJECTION_CENTER)
        rejection_text.set_z_index(12, family=True)
        # Two arrows out of the box's top corners into the left and
        # right splat clusters: the rejected splats' groups (ODP gr78).
        arrows = VGroup(
            *(
                m.Arrow(
                    start=start,
                    end=end,
                    buff=0,
                    stroke_width=SQUARE_STROKE_WIDTH,
                    color=REJECTION_GREEN,
                    max_tip_length_to_length_ratio=1.0,
                    tip_style={"width": 0.38},
                )
                for start, end in REJECTION_ARROWS
            )
        )
        arrows.set_z_index(11, family=True)
        # Morph the live slide number into "18" as one beat with the
        # rejection reveal: number_16 is the corner mobject after the
        # slide-16->17 morph, so Transform carries that single label
        # over instead of stacking a second one. The ovals that never
        # enter their cluster's square - the splats rejected from the
        # sub-tile - tint orange in the same play.
        rejected_ovals = VGroup(
            *(oval for i, oval in enumerate(warp_ovals) if i in _WARP_EXCLUDED),
            *(oval for i, oval in enumerate(ovals_right_17) if i in _STAGE15_EXCLUDED),
        )
        self.play(
            Transform(number_16, number_18),
            Create(rejection_box),
            Write(rejection_text),
            Create(arrows),
            *(oval.animate.set_color(CHART_ORANGE) for oval in rejected_ovals),
        )
        self.wait()
        self.next_slide(auto_next=True)

        # Hand off to the FLOP show on the same blank white frame.
        blank_card = Rectangle(
            width=config.frame_width + 0.1,
            height=config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(self.mobjects, blank_card, direction=LEFT)
