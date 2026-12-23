"""Warp-level culling module for the HPG 2026 presentation.

Reference slides 20-26 as three display slides 16-18 in one scene with
exactly two presenter-controlled boundaries. Slide 16 fades in the
completed presentation-slide-9 diagram, reusing the blend module's
primitives and crop assets. The first click transforms it in place
into the warp pipeline (Stage 1.5 inserted, Stage 2 now
using hit splats); an automatic white-mask spotlight sequence then
emphasizes the warp/sub-tile, Stage 1, Stage 1.5 and Stage 2 groups
(replacing reference slides 22-25), and the second click reveals the
"Rejected from sub-tile!" resolution. Layout coordinates derive from
the reference deck's ODP source (slides 20-26), converted with the
same formula as :mod:`blend`.
"""

from __future__ import annotations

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
    _build_connector,
    _build_cylinder,
    _build_ovals,
    _build_square,
)
from wlceb3dgs_hpg2026_manim.reference_colors import (
    DIAGRAM_BLUE,
    DIAGRAM_GREEN,
    INK,
    PAPER,
    REJECTION_GREEN,
)

# Slide-17 geometry (ODP slide 21): the diagram compresses leftwards to
# make room for the Stage 1.5 column.
SUBTILE_CENTER = (-5.312, -0.250, 0)
SUBTILE_SIDE = 1.683
SUBTILE_INNER_CENTER = (-4.928, 0.268, 0)
SUBTILE_INNER_SIZE = (0.841, 0.631)
STAGE2_SQUARE_CENTER = (2.498, 0.310, 0)
STAGE2_SQUARE_SIZE = (0.842, 0.631)
STAGE2_INSCRIBED_CENTER = (2.744, 0.460, 0)
STAGE2_INSCRIBED_SIDE = 0.315
SHARED_CENTER_17 = (-1.738, 0.034)
DRAM_CENTER_17 = (-1.730, -2.166)
RIGHT_IMAGE_CENTER_17 = (5.230, 0.022, 0)
RIGHT_IMAGE_SIDE_17 = 1.121

# Caption left-edge x positions on slide 17 (ODP caption frames
# gr68-gr71), anchored LEFT so text does not run off the frame edge.
CAPTION_WARP_LEFT = -6.618
CAPTION_ONE_LEFT_17 = -3.470
CAPTION_MID_LEFT = 0.424
CAPTION_TWO_LEFT_17 = 4.029
CAPTION_Y_17 = 2.95

# Spotlight masks (ODP slides 22-25): white rectangles over the
# non-focused regions, kept above diagram content but below the
# focused captions and slide number. (center, width, height) in
# manim units; each page's masks hide everything except one group.
MASK_WARP = ((1.347, -0.546, 0), 10.177, 6.086)  # page 22: warp only
MASK_STAGE1 = ((3.371, -0.546, 0), 6.128, 6.086)  # page 23: Stage 1 only
MASK_STAGE1_L = ((-5.269, -0.193, 0), 3.039, 5.161)
MASK_STAGE1_15 = ((-1.721, -0.546, 0), 4.056, 6.086)  # page 24: Stage 1.5 only
MASK_STAGE1_15_R = ((5.153, -0.547, 0), 2.566, 6.086)
MASK_STAGE2 = ((0.053, -0.546, 0), 7.604, 6.086)  # page 25: Stage 2 only
MASK_STAGE2_L = ((-5.269, -0.193, 0), 3.039, 5.161)

# Rejection box on slide 18 (ODP slide 26, gr79), lowered to clear
# the captions; arrows target the sub-tile's inner groups.
REJECTION_CENTER = (-1.992, -3.0, 0)
REJECTION_SIZE = (6.6, 0.8)


def _mask(spec: tuple[tuple[float, float, float], float, float]) -> Rectangle:
    """Build one white spotlight mask rectangle."""
    center, width, height = spec
    return Rectangle(
        width=width,
        height=height,
        fill_color=PAPER,
        fill_opacity=1,
        stroke_width=0,
    ).move_to(center)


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


def _caption_left(text: str, left_x: float, y: float) -> Text:
    """Build a caption anchored by its left edge at *left_x*, row at *y*.

    ODP caption frames give a left edge, not a center; anchoring LEFT
    keeps the widest line inside the frame.
    """
    heading = text.splitlines()[0]
    # Anchor by the top edge so the caption's first line sits at *y*
    # regardless of how many lines the block has.
    return Text(
        text,
        font_size=CAPTION_FONT,
        color=INK,
        t2w={heading: BOLD},
        line_spacing=0.85,
    ).move_to((left_x, y, 0), aligned_edge=LEFT + UP)


class warp(Slide):
    """Present the warp-level-culling pipeline, then its rejection."""

    def construct(self) -> None:
        """Fade in slide 16, morph to slide 17, spotlight, then slide 18."""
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
            font_size=CAPTION_FONT,
            color=foreground,
            line_spacing=TEXT_LINE_SPACING,
        ).move_to((CAPTION_WARP_LEFT, CAPTION_Y_17, 0), aligned_edge=LEFT)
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

        subtile = _build_square(SUBTILE_CENTER, SUBTILE_SIDE, sharp_corners=(2, 3))
        subtile.set_z_index(1, family=True)
        subtile_inner = Rectangle(
            width=SUBTILE_INNER_SIZE[0],
            height=SUBTILE_INNER_SIZE[1],
            stroke_color=DIAGRAM_GREEN,
            stroke_width=SQUARE_STROKE_WIDTH,
        ).move_to(SUBTILE_INNER_CENTER)
        subtile_inner.set_z_index(1, family=True)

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

        stage2_square = _build_square(
            STAGE2_SQUARE_CENTER, STAGE2_SQUARE_SIZE[0], sharp_corners=(0, 1)
        )
        stage2_square.set_z_index(1, family=True)
        stage2_inscribed = _build_square(
            STAGE2_INSCRIBED_CENTER, STAGE2_INSCRIBED_SIDE, sharp_corners=(2, 3)
        )
        stage2_inscribed.set_z_index(1, family=True)
        region_17 = ImageMobject(str(ASSETS_DIR / "blend_region.png"))
        region_17.height = RIGHT_IMAGE_SIDE_17
        region_17.move_to(RIGHT_IMAGE_CENTER_17)

        # The photo, selection square, funnel, ovals and right-side
        # connectors do not exist on the reference warp slide; fade
        # them out while the common elements transform.
        self.play(
            FadeOut(tile),
            FadeOut(selection),
            FadeOut(funnel),
            FadeOut(ovals_touching),
            FadeOut(ovals_outer),
            FadeOut(right_lines),
        )
        self.play(
            Transform(title, warp_title),
            Transform(number_16, number_17),
            Transform(big_square, subtile),
            Transform(big_caption, warp_caption),
            Transform(shared, shared_17),
            Transform(dram, dram_17),
            Transform(dram_arrow, dram_arrow_17),
            Transform(stage1, stage1_17),
            Transform(stage2, stage2_17),
            Transform(inscribed, stage2_inscribed),
            Transform(right_square, stage2_square),
            Transform(region, region_17),
        )
        self.play(Create(subtile_inner), Write(stage1_5))
        self.wait()

        # --- Automatic spotlight sequence (reference slides 22-25):
        # white masks hide the non-focused regions, then clear. The
        # masks sit above diagram content; the focused caption is kept
        # above them so it stays readable.
        for focus, masks in (
            (warp_caption, (_mask(MASK_WARP),)),
            (stage1_17, (_mask(MASK_STAGE1_L), _mask(MASK_STAGE1))),
            (stage1_5, (_mask(MASK_STAGE1_15), _mask(MASK_STAGE1_15_R))),
            (stage2_17, (_mask(MASK_STAGE2), _mask(MASK_STAGE2_L))),
        ):
            mask_group = VGroup(*masks)
            mask_group.set_z_index(10, family=True)
            focus.set_z_index(11, family=True)
            self.play(FadeIn(mask_group))
            self.wait()
            self.play(FadeOut(mask_group))
            self.wait()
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
        arrow_origin = (
            REJECTION_CENTER[0] - REJECTION_SIZE[0] / 2,
            REJECTION_CENTER[1],
            0,
        )
        # Two arrows from the box's left edge into the sub-tile's
        # inner rectangle: the rejected splats' groups.
        arrows = VGroup(
            *(
                m.Arrow(
                    start=arrow_origin,
                    end=(
                        SUBTILE_INNER_CENTER[0] + dx,
                        SUBTILE_INNER_CENTER[1] + dy,
                        0,
                    ),
                    buff=0,
                    stroke_width=SQUARE_STROKE_WIDTH,
                    color=REJECTION_GREEN,
                    max_tip_length_to_length_ratio=1.0,
                    tip_style={"width": 0.38},
                )
                for dx, dy in ((-0.3, 0.2), (0.3, -0.2))
            )
        )
        arrows.set_z_index(11, family=True)
        self.play(Transform(number_17, number_18))
        self.play(Create(rejection_box), Write(rejection_text), Create(arrows))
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
