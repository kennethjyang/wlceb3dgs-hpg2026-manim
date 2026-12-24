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

SUBTILE_CENTER = (-5.312, -0.250, 0)
SUBTILE_SIDE = 1.683


SUBTILE_INNER_CENTER = (-4.892, 0.268, 0)
SUBTILE_INNER_SIZE = (0.842, 0.631)
STAGE15_SQUARE_CENTER = (2.498, 0.310, 0)
STAGE15_SQUARE_SIZE = (0.842, 0.631)


STAGE15_OVALS_CENTER = (2.078, -0.208, 0)


RENDERED_SQUARE_CENTER = (4.868, 0.310, 0)
RENDERED_SQUARE_SIDE = 1.20
SHARED_CENTER_17 = (-1.738, 0.034)
DRAM_CENTER_17 = (-1.730, -2.166)


CAPTION_WARP_LEFT = -6.618
CAPTION_ONE_LEFT_17 = -3.470
CAPTION_MID_LEFT = 0.424
CAPTION_TWO_LEFT_17 = 4.029

CAPTION_Y_17 = 2.55


CAPTION_FONT_17 = 20


REJECTION_CENTER = (-1.992, -3.30, 0)
REJECTION_SIZE = (6.106, 0.878)
REJECTION_ARROWS = (
    ((-5.045, -2.861, 0), (-5.820, -0.943, 0)),
    ((0.953, -2.861, 0), (1.178, -1.092, 0)),
)


_WARP_OVAL_SPECS = OVALS_TOUCHING + OVALS_OUTER


def _caption(text: str, center: tuple[float, float, float]) -> Text:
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
    def construct(self) -> None:
        self.camera.background_color = PAPER
        foreground = INK
        background = PAPER
        blue = DIAGRAM_BLUE
        green = DIAGRAM_GREEN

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

        warp_ovals = VGroup(*ovals_touching, *ovals_outer)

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

        subtile = _build_square(SUBTILE_CENTER, SUBTILE_SIDE)
        subtile.set_z_index(1, family=True)

        subtile_inner = _build_box(
            SUBTILE_INNER_CENTER,
            SUBTILE_INNER_SIZE[0],
            SUBTILE_INNER_SIZE[1],
            sharp_corners=(2, 3),
        )
        subtile_inner.set_z_index(1, family=True)

        ovals_left_17 = VGroup(
            *(
                oval.copy()
                .scale(0.8)
                .move_to(_slide17_oval_center(spec[0], SUBTILE_CENTER))
                for oval, spec in zip(warp_ovals, _WARP_OVAL_SPECS, strict=True)
            )
        )
        ovals_left_17.set_z_index(-1, family=True)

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

        stage15_square = _build_box(
            STAGE15_SQUARE_CENTER,
            STAGE15_SQUARE_SIZE[0],
            STAGE15_SQUARE_SIZE[1],
            sharp_corners=(0, 1, 2, 3),
        )
        stage15_square.set_z_index(1, family=True)

        rendered_square = _build_square(
            RENDERED_SQUARE_CENTER, RENDERED_SQUARE_SIDE, sharp_corners=(0, 1)
        )
        rendered_square.set_z_index(1, family=True)
        region_17 = ImageMobject(str(ASSETS_DIR / "blend_region.png"))

        region_17.height = RENDERED_SQUARE_SIDE - 0.12
        region_17.move_to(RENDERED_SQUARE_CENTER)
        region_17.set_z_index(0, family=True)

        inner_right = SUBTILE_INNER_CENTER[0] + SUBTILE_INNER_SIZE[0] / 2
        inner_top = SUBTILE_INNER_CENTER[1] + SUBTILE_INNER_SIZE[1] / 2
        inner_bottom = SUBTILE_INNER_CENTER[1] - SUBTILE_INNER_SIZE[1] / 2
        stage15_left = STAGE15_SQUARE_CENTER[0] - STAGE15_SQUARE_SIZE[0] / 2
        stage15_right = STAGE15_SQUARE_CENTER[0] + STAGE15_SQUARE_SIZE[0] / 2
        connectors = VGroup(
            _build_connector((inner_right, inner_top, 0), (stage15_left, 0.625, 0)),
            _build_connector((inner_right, inner_bottom, 0), (stage15_left, -0.006, 0)),
            _build_connector(
                (stage15_right, 0.625, 0),
                (
                    RENDERED_SQUARE_CENTER[0] - RENDERED_SQUARE_SIDE / 2,
                    RENDERED_SQUARE_CENTER[1] + RENDERED_SQUARE_SIDE / 2,
                    0,
                ),
            ),
            _build_connector(
                (stage15_right, -0.006, 0),
                (
                    RENDERED_SQUARE_CENTER[0] - RENDERED_SQUARE_SIDE / 2,
                    RENDERED_SQUARE_CENTER[1] - RENDERED_SQUARE_SIDE / 2,
                    0,
                ),
            ),
        )
        connectors.set_z_index(0, family=True)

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
            Create(connectors),
            Create(subtile_inner),
            FadeIn(ovals_right_17),
            Write(stage1_5),
        )
        self.wait()
        self.next_slide()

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

        blank_card = Rectangle(
            width=config.frame_width + 0.1,
            height=config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(self.mobjects, blank_card, direction=LEFT)
