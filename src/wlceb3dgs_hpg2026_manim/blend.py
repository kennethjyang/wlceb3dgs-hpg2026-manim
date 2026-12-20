"""Blend-kernel slides for the HPG 2026 presentation.

Rebuilds reference slide 9 ("Faster-GS's blend kernel") as one auto-playing
slide whose steps build in sequence, entered from the pipeline show's closing
blank card, plus reference slide 13's rejection overlay as slide 10, reached
with a single presenter click. All colors derive from the Karma Light HC
theme.
"""

from __future__ import annotations

from pathlib import Path

import manim as m
from manim import (
    BOLD,
    DOWN,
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

# Left-panel tile and right-hand region crops, in source-pixel coordinates of
# assets/bicycle.png; the selection square is the region crop's box.
BICYCLE_SIZE = (1237, 822)
TILE_BOX = (420, 100, 1237, 700)
REGION_BOX = (640, 320, 820, 500)

# Diagram geometry in manim units.
TILE_WIDTH = 4.2
TILE_CENTER = (-4.75, -0.9, 0)
BIG_SQUARE_SIDE = 2.4
BIG_SQUARE_CENTER = (-1.15, -0.9, 0)
INSCRIBED_SIDE = 0.85
CYLINDER_WIDTH = 2.7
SHARED_CENTER = (2.3, -0.9, 0)
DRAM_CENTER = (2.3, -3.05, 0)
RIGHT_SQUARE_SIDE = 1.4
RIGHT_SQUARE_CENTER = (5.5, -1.15, 0)
OVAL_WIDTH = 0.9
OVAL_HEIGHT = 0.5
# Oval offsets relative to the big square's center, split into the sub-groups
# that overlap the inscribed square and the three that do not (design D5).
OVALS_TOUCHING = ((0.0, 0.3), (-0.4, 0.0), (0.4, 0.0))
OVALS_OUTER = ((-1.0, 0.0), (1.0, 0.0), (0.0, -0.75))


def _build_cylinder(
    label: str,
    center: tuple[float, float, float],
    height: float,
    fill: m.ManimColor,
    stroke: m.ManimColor,
    label_color: m.ManimColor,
) -> VGroup:
    """Build one 2D-style memory cylinder: bottom cap, body, top cap, label.

    :param label: text shown centered on the body, e.g. "GPU DRAM".
    :param center: scene position of the cylinder's middle.
    :param height: total cylinder height in manim units.
    :param fill: body and cap fill color.
    :param stroke: outline color.
    :param label_color: label text color.
    :return: the cylinder and its label as one group.
    """
    cap_height = 0.3
    body_height = height - cap_height / 2
    body = Rectangle(
        width=CYLINDER_WIDTH,
        height=body_height,
        fill_color=fill,
        fill_opacity=1,
        stroke_color=stroke,
        stroke_width=3,
    ).move_to((center[0], center[1] - cap_height / 4, 0))
    bottom = Ellipse(
        width=CYLINDER_WIDTH,
        height=cap_height,
        fill_color=fill,
        fill_opacity=1,
        stroke_color=stroke,
        stroke_width=3,
    ).move_to((body.get_bottom()[0], body.get_bottom()[1], 0))
    top = Ellipse(
        width=CYLINDER_WIDTH,
        height=cap_height,
        fill_color=fill,
        fill_opacity=1,
        stroke_color=stroke,
        stroke_width=3,
    ).move_to((body.get_top()[0], body.get_top()[1], 0))
    text = Text(label, font_size=22, color=label_color)
    text.set_width(min(text.width, CYLINDER_WIDTH * 0.8))
    text.move_to(body)
    return VGroup(bottom, body, top, text)


def _build_ovals(
    offsets: tuple[tuple[float, float], ...], center: tuple[float, float, float]
) -> VGroup:
    """Build the translucent splat ovals for one sub-group.

    :param offsets: (dx, dy) offsets in manim units from ``center``.
    :param center: scene position the offsets are relative to.
    :return: the ovals as one group.
    """
    return VGroup(
        *(
            Ellipse(
                width=OVAL_WIDTH,
                height=OVAL_HEIGHT,
                fill_opacity=0.4,
                stroke_width=2,
            ).move_to((center[0] + dx, center[1] + dy, 0))
            for dx, dy in offsets
        )
    )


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
        tile.width = TILE_WIDTH
        tile.move_to(TILE_CENTER)
        tile_z = tile.get_top()[1]
        tile_left = tile.get_left()[0]
        # The selection square covers the region crop's box inside the tile.
        sel_x0 = (
            tile_left
            + (REGION_BOX[0] - TILE_BOX[0]) / (TILE_BOX[2] - TILE_BOX[0]) * TILE_WIDTH
        )
        sel_x1 = (
            tile_left
            + (REGION_BOX[2] - TILE_BOX[0]) / (TILE_BOX[2] - TILE_BOX[0]) * TILE_WIDTH
        )
        tile_bottom = tile.get_bottom()[1]
        tile_h = tile.get_top()[1] - tile_bottom
        sel_y1 = (
            tile_z
            - (REGION_BOX[1] - TILE_BOX[1]) / (TILE_BOX[3] - TILE_BOX[1]) * tile_h
        )
        sel_y0 = (
            tile_z
            - (REGION_BOX[3] - TILE_BOX[1]) / (TILE_BOX[3] - TILE_BOX[1]) * tile_h
        )
        selection = Rectangle(
            width=sel_x1 - sel_x0,
            height=sel_y1 - sel_y0,
            stroke_color=amber,
            stroke_width=5,
        ).move_to(((sel_x0 + sel_x1) / 2, (sel_y0 + sel_y1) / 2, 0))

        self.play(FadeIn(title), FadeIn(tile), FadeIn(number_9))

        # Step 2: the selection square is drawn around the chosen section.
        self.play(Create(selection))

        # Step 3: funnel lines, the enlarged square, its caption and ovals.
        big_square = Rectangle(
            width=BIG_SQUARE_SIDE,
            height=BIG_SQUARE_SIDE,
            stroke_color=amber,
            stroke_width=5,
        ).move_to(BIG_SQUARE_CENTER)
        funnel = VGroup(
            Line(
                start=selection.get_right() + UP * selection.height / 2,
                end=big_square.get_left() + UP * big_square.height / 2,
                color=amber,
                stroke_width=4,
            ),
            Line(
                start=selection.get_right() + DOWN * selection.height / 2,
                end=big_square.get_left() + DOWN * big_square.height / 2,
                color=amber,
                stroke_width=4,
            ),
        )
        big_caption = Text(
            "16 x 16 thread block is assigned\nto 16 x 16 pixel tile",
            font_size=20,
            color=foreground,
        ).next_to(big_square, UP, buff=0.55)
        ovals_touching = _build_ovals(OVALS_TOUCHING, BIG_SQUARE_CENTER)
        ovals_touching.set_color(blue)
        ovals_outer = _build_ovals(OVALS_OUTER, BIG_SQUARE_CENTER)
        ovals_outer.set_color(blue)
        self.play(
            Create(funnel),
            Create(big_square),
            FadeIn(big_caption),
            FadeIn(ovals_touching),
            FadeIn(ovals_outer),
        )

        # Step 4: the cylinders, the DRAM arrow and the Stage 1 caption.
        shared = _build_cylinder(
            "Thread Block Shared Memory",
            SHARED_CENTER,
            1.4,
            blue,
            foreground,
            background,
        )
        dram = _build_cylinder(
            "GPU DRAM", DRAM_CENTER, 1.1, blue, foreground, background
        )
        dram_arrow = m.Arrow(
            start=dram.get_top() + UP * 0.15,
            end=shared.get_bottom() + DOWN * 0.15,
            buff=0,
            stroke_width=5,
            color=foreground,
        )
        stage1 = Text(
            "Stage 1:\n16 x 16 threads collaboratively fetch\n256 splats from DRAM",
            font_size=20,
            color=foreground,
        ).next_to(shared, UP, buff=0.15)
        shared.z_index = 1
        self.play(
            FadeIn(shared),
            FadeIn(dram),
            Create(dram_arrow),
            FadeIn(stage1),
        )

        # Step 5: Stage 2 caption, inscribed square, right line and crop.
        stage2 = Text(
            "Stage 2:\nEach thread renders 1 pixel\nusing fetched splats",
            font_size=18,
            color=foreground,
        ).move_to((RIGHT_SQUARE_CENTER[0] - 0.2, 0.85, 0))
        inscribed = Rectangle(
            width=INSCRIBED_SIDE,
            height=INSCRIBED_SIDE,
            stroke_color=amber,
            stroke_width=4,
        ).move_to(BIG_SQUARE_CENTER)
        right_line = Line(
            start=inscribed.get_right(),
            end=(
                RIGHT_SQUARE_CENTER[0] - RIGHT_SQUARE_SIDE / 2,
                RIGHT_SQUARE_CENTER[1],
                0,
            ),
            color=amber,
            stroke_width=4,
        )
        right_square = Rectangle(
            width=RIGHT_SQUARE_SIDE,
            height=RIGHT_SQUARE_SIDE,
            stroke_color=amber,
            stroke_width=5,
        ).move_to(RIGHT_SQUARE_CENTER)
        region = ImageMobject(str(ASSETS_DIR / "blend_region.png"))
        region.height = RIGHT_SQUARE_SIDE - 0.15
        region.move_to(RIGHT_SQUARE_CENTER)
        self.play(
            FadeIn(stage2),
            Create(inscribed),
            Create(right_line),
            FadeIn(right_square),
            FadeIn(region),
        )
        self.next_slide()

        # Slide 10: the rejection overlay draws in over the finished diagram
        # after one presenter click (design D2).
        number_10 = Text("10", font_size=28, color=foreground)
        number_10.to_corner(DOWN + RIGHT, buff=0.35)
        overlay_text = Text(
            "Processed, but no contribution to pixel,\nso rejected.",
            font_size=30,
            color=foreground,
            t2w={"no contribution": BOLD},
        ).set_width(3.6)
        overlay_box = Rectangle(
            width=4.0,
            height=1.3,
            fill_color=background,
            fill_opacity=0,
            stroke_color=red,
            stroke_width=4,
        ).move_to((-1.35, -0.75, 0))
        overlay_text.move_to(overlay_box)
        arrows = VGroup(
            *(
                m.Arrow(
                    start=(oval.get_center()[0], overlay_box.get_bottom()[1] - 0.05, 0),
                    end=oval.get_center() + DOWN * 0.05,
                    buff=0.05,
                    stroke_width=6,
                    color=red,
                    max_tip_length_to_length_ratio=0.25,
                )
                for oval in ovals_outer
            )
        )
        self.play(FadeOut(number_9), FadeIn(number_10))
        self.play(
            Create(overlay_box),
            FadeIn(overlay_text),
            Create(arrows),
        )
        self.wait()
