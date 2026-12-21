"""Blend-kernel slides for the HPG 2026 presentation.

Rebuilds reference slide 9 ("Faster-GS's blend kernel") as one auto-playing
slide whose steps build in sequence, entered from the pipeline show's closing
blank card, plus reference slide 13's rejection overlay as slide 10, reached
with a single presenter click. All colors derive from the Karma Light HC
theme; layout coordinates derive from the reference deck's ODP source
("HPG Talk.odp", slides 9 and 13), converted from centimetres to manim units
with x' = (x - 14) * 14.2222 / 28 and y' = (7.875 - y) * 14.2222 / 28.
"""

from __future__ import annotations

import math
from pathlib import Path

import manim as m
from manim import (
    BOLD,
    DOWN,
    ORIGIN,
    RIGHT,
    UP,
    Create,
    Ellipse,
    FadeIn,
    FadeOut,
    ImageMobject,
    Line,
    Rectangle,
    Text,
    VGroup,
)
from manim_slides import Slide
from manim_themes import apply_theme, load_iterm2_theme
from manim_themes.manim_theme import convert_colors_to_manim_colors

REPO_ROOT = Path(__file__).resolve().parents[2]
ASSETS_DIR = REPO_ROOT / "assets"
BLEND_MEDIA_DIR = REPO_ROOT / "media" / "blend"
THEME_NAME = "Karma Light HC"

# Crop boxes in source-pixel coordinates of assets/bicycle.png: the faded-edge
# tile is the reference slide's photo frame (4.78 x 5.091 cm, near square);
# the region crop is exactly the selection square's footprint inside it.
TILE_BOX = (452, 139, 952, 671)
REGION_BOX = (620, 300, 770, 450)

# Diagram geometry in manim units, taken from the ODP (reference slide 9).
PANEL_CENTER = (-5.688, -0.835, 0)
PANEL_WIDTH = 2.428
SEL_CENTER = (-5.722, -0.689, 0)
SEL_SIDE = 0.730
BIG_CENTER = (-2.706, -1.013, 0)
BIG_SIDE = 2.140
INSCRIBED_CENTER = (-2.337, -0.706, 0)
INSCRIBED_SIDE = 0.535
SHARED_CENTER = (1.434, -0.722)
SHARED_SIZE = (3.258, 1.536)
DRAM_CENTER = (1.443, -2.922)
DRAM_SIZE = (3.581, 1.161)
RIGHT_SQUARE_CENTER = (5.126, -0.881, 0)
RIGHT_SQUARE_SIDE = 0.730
CAPTION_BIG_CENTER = (-2.644, 1.541, 0)
CAPTION_ONE_CENTER = (1.162, 1.325, 0)
CAPTION_TWO_CENTER = (5.080, 1.325, 0)
CAPTION_FONT = 24
DIAGRAM_SHIFT = 0.35
SQUARE_STROKE_WIDTH = 15
ARROW_STROKE_WIDTH = 12
TEXT_LINE_SPACING = 1.2

# Splat ovals: (center, width, height, rotation) in manim units, split into
# the sub-group overlapping the inscribed square and the three that do not
# (design D5); the three non-touching ovals are the slide 10 arrow targets.
OVALS_TOUCHING = (
    ((-2.55, -0.38), 2.676, 1.271, 16.3),
    ((-3.20, -1.08), 2.023, 1.270, -5.6),
    ((-2.02, -0.30), 2.675, 1.271, 16.3),
)
OVALS_OUTER = (
    ((-2.30, -1.70), 2.675, 1.271, 7.9),
    ((-3.75, -1.70), 2.420, 1.270, 12.0),
    ((-2.60, -2.35), 2.611, 1.298, -0.8),
)

# Slide 10 overlay, from reference slide 13's ODP shapes.
OVERLAY_CENTER = (2.750, -1.304, 0)
OVERLAY_SIZE = (6.773, 1.953)
ARROW_STARTS = ((-6.5, -1.15), (-4.1, -1.30), (-4.9, -1.95))
# Ordered so the arrows fan out without crossing: the far-left oval
# starts highest, then the right-most, then the lowest.
ARROW_TARGETS = (OVALS_OUTER[1], OVALS_OUTER[0], OVALS_OUTER[2])


def _build_cylinder(
    label: str,
    center: tuple[float, float],
    size: tuple[float, float],
    fill: m.ManimColor,
    stroke: m.ManimColor,
    label_color: m.ManimColor,
    label_font: int,
) -> VGroup:
    """Build one 2D-style memory cylinder without a body bottom edge.

    :param label: text centered on the body, e.g. "GPU DRAM".
    :param center: scene position of the cylinder's middle.
    :param size: (width, height) of the cylinder in manim units.
    :param fill: body and cap fill color.
    :param stroke: outline color.
    :param label_color: label text color.
    :param label_font: label text font size.
    :return: the cylinder and its label as one group.
    """
    width, height = size
    cap_height = 0.3
    body_height = height - cap_height / 2
    body = Rectangle(
        width=width,
        height=body_height,
        fill_color=fill,
        fill_opacity=1,
        stroke_width=0,
    ).move_to((center[0], center[1] - cap_height / 4, 0))
    body_sides = VGroup(
        Line(
            start=(body.get_left()[0], body.get_bottom()[1], 0),
            end=(body.get_left()[0], body.get_top()[1], 0),
            color=stroke,
            stroke_width=3,
        ),
        Line(
            start=(body.get_right()[0], body.get_bottom()[1], 0),
            end=(body.get_right()[0], body.get_top()[1], 0),
            color=stroke,
            stroke_width=3,
        ),
    )
    bottom = Ellipse(
        width=width,
        height=cap_height,
        fill_color=fill,
        fill_opacity=1,
        stroke_color=stroke,
        stroke_width=3,
    ).move_to((body.get_bottom()[0], body.get_bottom()[1], 0))
    top = Ellipse(
        width=width,
        height=cap_height,
        fill_color=fill,
        fill_opacity=1,
        stroke_color=stroke,
        stroke_width=3,
    ).move_to((body.get_top()[0], body.get_top()[1], 0))
    # One Text per line, centred on the cylinder axis: a single
    # multi-line Text left-aligns its lines, leaving short lines
    # off-centre inside the body.
    text = VGroup(
        *(
            Text(line, font_size=label_font, color=label_color)
            for line in label.split("\n")
        )
    ).arrange(DOWN, buff=0.12, aligned_edge=ORIGIN)
    text.set_width(min(text.width, width * 0.9))
    text.move_to(body)
    return VGroup(bottom, body, body_sides, top, text)


def _build_ovals(
    specs: tuple[tuple[tuple[float, float], float, float, float], ...],
    colors: tuple[m.ManimColor, ...],
) -> VGroup:
    """Build translucent splat ovals with one theme color per oval.

    :param specs: (center, width, height, rotation) per oval.
    :param colors: fill and stroke color for each corresponding oval.
    :return: the ovals as one group.
    """
    return VGroup(
        *(
            Ellipse(
                width=width,
                height=height,
                fill_opacity=0.25,
                stroke_width=4,
                color=color,
            )
            .move_to((cx, cy, 0))
            .rotate(rotation * m.DEGREES)
            for ((cx, cy), width, height, rotation), color in zip(
                specs, colors, strict=True
            )
        )
    )


def _ellipse_boundary_point(
    center: tuple[float, float],
    size: tuple[float, float],
    rotation_deg: float,
    origin: tuple[float, float],
) -> tuple[float, float]:
    """Return the rotated-ellipse boundary point on the ray to the centre.

    :param center: ellipse centre in manim units.
    :param size: (width, height) of the ellipse in manim units.
    :param rotation_deg: ellipse rotation in degrees.
    :param origin: ray start, outside the ellipse.
    :return: (x, y) of the first boundary crossing from ``origin``.
    """
    cx, cy = center
    semi_a, semi_b = size[0] / 2, size[1] / 2
    theta = math.radians(rotation_deg)
    cos_t, sin_t = math.cos(theta), math.sin(theta)
    rel_x, rel_y = origin[0] - cx, origin[1] - cy
    dir_x, dir_y = cx - origin[0], cy - origin[1]
    local_x = cos_t * rel_x + sin_t * rel_y
    local_y = -sin_t * rel_x + cos_t * rel_y
    local_dx = cos_t * dir_x + sin_t * dir_y
    local_dy = -sin_t * dir_x + cos_t * dir_y
    quad_a = (local_dx / semi_a) ** 2 + (local_dy / semi_b) ** 2
    quad_b = 2 * (local_x * local_dx / semi_a**2 + local_y * local_dy / semi_b**2)
    quad_c = (local_x / semi_a) ** 2 + (local_y / semi_b) ** 2 - 1
    disc = quad_b**2 - 4 * quad_a * quad_c
    t = (-quad_b - math.sqrt(disc)) / (2 * quad_a)
    return (origin[0] + t * dir_x, origin[1] + t * dir_y)


class blend(Slide):
    """Present the blend-kernel diagram, then its rejection overlay."""

    def construct(self) -> None:
        """Build slide 9's steps, then slide 10's overlay on one click."""
        apply_theme(self, THEME_NAME, themes_dir=BLEND_MEDIA_DIR / "themes")
        palette = convert_colors_to_manim_colors(
            load_iterm2_theme(THEME_NAME, themes_dir=BLEND_MEDIA_DIR / "themes")
        )
        amber = palette["Ansi 3 Color"]
        blue = palette["Ansi 4 Color"]
        green = palette["Ansi 2 Color"]
        red = palette["Ansi 1 Color"]
        foreground = palette["Foreground Color"]
        background = palette["Background Color"]

        # Slide 9 opens on the blank frame handed off from the pipeline show;
        # the title and the faded-edge crop fade in together (design D1).
        title = Text("Faster-GS's blend kernel", font_size=44, color=foreground)
        title.to_edge(UP, buff=0.5)
        number_9 = Text("9", font_size=28, color=foreground)
        number_9.to_corner(DOWN + RIGHT, buff=0.35)

        tile = ImageMobject(str(ASSETS_DIR / "blend_tile.png"))
        tile.width = PANEL_WIDTH
        tile.move_to(PANEL_CENTER)
        tile.shift(UP * DIAGRAM_SHIFT)

        selection = Rectangle(
            width=SEL_SIDE,
            height=SEL_SIDE,
            stroke_color=amber,
            stroke_width=SQUARE_STROKE_WIDTH,
        ).move_to(SEL_CENTER)
        selection.shift(UP * DIAGRAM_SHIFT)
        selection.set_z_index(1, family=True)

        self.play(FadeIn(title), FadeIn(tile), FadeIn(number_9))

        # Step 2: the selection square is drawn around the chosen section.
        self.play(Create(selection))

        # Step 3: funnel lines, the enlarged square, its caption and ovals.
        big_square = Rectangle(
            width=BIG_SIDE,
            height=BIG_SIDE,
            stroke_color=amber,
            stroke_width=SQUARE_STROKE_WIDTH,
        ).move_to(BIG_CENTER)
        big_square.shift(UP * DIAGRAM_SHIFT)
        big_square.set_z_index(1, family=True)
        funnel = VGroup(
            Line(
                start=selection.get_right() + UP * SEL_SIDE / 2,
                end=big_square.get_left() + UP * BIG_SIDE / 2,
                color=amber,
                stroke_width=SQUARE_STROKE_WIDTH,
            ),
            Line(
                start=selection.get_right() + DOWN * SEL_SIDE / 2,
                end=big_square.get_left() + DOWN * BIG_SIDE / 2,
                color=amber,
                stroke_width=SQUARE_STROKE_WIDTH,
            ),
        )
        big_caption = Text(
            "16 x 16 thread block\nis assigned to\n16 x 16 pixel tile",
            font_size=CAPTION_FONT,
            color=foreground,
            line_spacing=TEXT_LINE_SPACING,
        ).move_to(CAPTION_BIG_CENTER)
        big_caption.shift(UP * DIAGRAM_SHIFT)
        ovals_touching = _build_ovals(OVALS_TOUCHING, (blue, amber, green))
        ovals_touching.shift(UP * DIAGRAM_SHIFT)
        ovals_outer = _build_ovals(OVALS_OUTER, (green, blue, amber))
        ovals_outer.shift(UP * DIAGRAM_SHIFT)
        # Funnel lines first, above the ovals, then the enlarged square
        # under the 16 x 16 caption.
        funnel.set_z_index(2, family=True)
        self.play(Create(funnel), FadeIn(ovals_touching), FadeIn(ovals_outer))
        self.play(Create(big_square), FadeIn(big_caption))

        # Step 4: the cylinders, the DRAM arrow and the Stage 1 caption.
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
            stroke_width=ARROW_STROKE_WIDTH,
            color=foreground,
        )
        stage1 = Text(
            "Stage 1:\n16 x 16 threads\ncollaboratively fetch\n256 splats from DRAM",
            font_size=CAPTION_FONT,
            color=foreground,
            t2w={"Stage 1:": BOLD},
            line_spacing=TEXT_LINE_SPACING,
        ).move_to(CAPTION_ONE_CENTER)
        stage1.shift(UP * DIAGRAM_SHIFT)
        shared.set_z_index(2, family=True)
        self.play(
            FadeIn(shared),
            FadeIn(dram),
            Create(dram_arrow),
            FadeIn(stage1),
        )

        # Step 5: Stage 2 caption, inscribed square, right lines and crop.
        stage2 = Text(
            "Stage 2:\nEach thread\nrenders 1 pixel\nusing fetched splats",
            font_size=CAPTION_FONT,
            color=foreground,
            t2w={"Stage 2:": BOLD},
            line_spacing=TEXT_LINE_SPACING,
        ).move_to(CAPTION_TWO_CENTER)
        stage2.shift(UP * DIAGRAM_SHIFT)
        inscribed = Rectangle(
            width=INSCRIBED_SIDE,
            height=INSCRIBED_SIDE,
            stroke_color=amber,
            stroke_width=SQUARE_STROKE_WIDTH,
        ).move_to(INSCRIBED_CENTER)
        inscribed.shift(UP * DIAGRAM_SHIFT)
        inscribed.set_z_index(1, family=True)
        right_square = Rectangle(
            width=RIGHT_SQUARE_SIDE,
            height=RIGHT_SQUARE_SIDE,
            stroke_color=amber,
            stroke_width=SQUARE_STROKE_WIDTH,
        ).move_to(RIGHT_SQUARE_CENTER)
        right_square.shift(UP * DIAGRAM_SHIFT)
        right_lines = VGroup(
            Line(
                start=inscribed.get_right() + UP * INSCRIBED_SIDE / 2,
                end=right_square.get_left() + UP * RIGHT_SQUARE_SIDE / 2,
                color=amber,
                stroke_width=SQUARE_STROKE_WIDTH,
            ),
            Line(
                start=inscribed.get_right() + DOWN * INSCRIBED_SIDE / 2,
                end=right_square.get_left() + DOWN * RIGHT_SQUARE_SIDE / 2,
                color=amber,
                stroke_width=SQUARE_STROKE_WIDTH,
            ),
        )
        right_lines.set_z_index(1, family=True)
        region = ImageMobject(str(ASSETS_DIR / "blend_region.png"))
        region.height = RIGHT_SQUARE_SIDE - 0.08
        region.move_to(RIGHT_SQUARE_CENTER)
        region.shift(UP * DIAGRAM_SHIFT)
        self.play(FadeIn(stage2))
        self.play(Create(inscribed))
        self.play(Create(right_lines))
        self.play(FadeIn(right_square), FadeIn(region))
        self.next_slide()

        # Slide 10: the rejection overlay draws in over the finished diagram
        # after one presenter click (design D2).
        number_10 = Text("10", font_size=28, color=foreground)
        number_10.to_corner(DOWN + RIGHT, buff=0.35)
        overlay_text = Text(
            "Processed,\nbut no contribution to pixel,\nso rejected.",
            font_size=28,
            color=red,
            t2w={"no contribution": BOLD, "rejected.": BOLD},
            line_spacing=0.8,
        ).set_width(OVERLAY_SIZE[0] * 0.85)
        overlay_box = Rectangle(
            width=OVERLAY_SIZE[0],
            height=OVERLAY_SIZE[1],
            fill_color=background,
            fill_opacity=1,
            stroke_color=red,
            stroke_width=SQUARE_STROKE_WIDTH,
        ).move_to(OVERLAY_CENTER)
        overlay_box.shift(UP * DIAGRAM_SHIFT)
        overlay_box.z_index = 3
        overlay_text.move_to(
            (
                OVERLAY_CENTER[0] - OVERLAY_SIZE[0] / 2 + 0.35 + overlay_text.width / 2,
                OVERLAY_CENTER[1],
                0,
            )
        )
        overlay_text.shift(UP * DIAGRAM_SHIFT)
        overlay_text.set_z_index(4, family=True)
        arrows = VGroup(
            *(
                m.Arrow(
                    start=(sx, sy, 0),
                    end=(
                        *_ellipse_boundary_point(center, (w, h), rotation, (sx, sy)),
                        0,
                    ),
                    buff=0.08,
                    stroke_width=ARROW_STROKE_WIDTH,
                    color=red,
                    max_tip_length_to_length_ratio=0.25,
                )
                for (sx, sy), (center, w, h, rotation) in zip(
                    ARROW_STARTS, ARROW_TARGETS, strict=True
                )
            )
        )
        arrows.shift(UP * DIAGRAM_SHIFT)
        arrows.set_z_index(4, family=True)
        self.play(FadeOut(number_9), FadeIn(number_10))
        self.play(
            Create(overlay_box),
            FadeIn(overlay_text),
            Create(arrows),
        )
        self.wait()
