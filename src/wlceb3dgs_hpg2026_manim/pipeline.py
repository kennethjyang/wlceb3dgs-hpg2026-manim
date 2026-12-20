"""Pipeline-runtime slide for the HPG 2026 presentation.

Rebuilds reference slide 8 ("Blend stage takes a while"): a framed,
cost-proportional four-block pipeline bar, a wide block arrow labeled
"Render pipeline runtime" beneath it, and the slide number in the
bottom-right corner. All colors derive from the Karma Light HC theme.
"""

from __future__ import annotations

from pathlib import Path
from typing import NamedTuple

import manim as m
from manim import (
    DOWN,
    RIGHT,
    UP,
    DrawBorderThenFill,
    ManimColor,
    Polygon,
    Rectangle,
    Text,
    VGroup,
)
from manim_slides import Slide
from manim_themes import apply_theme, load_iterm2_theme
from manim_themes.manim_theme import convert_colors_to_manim_colors

REPO_ROOT = Path(__file__).resolve().parents[2]
PIPELINE_MEDIA_DIR = REPO_ROOT / "media" / "pipeline"
THEME_NAME = "Karma Light HC"

BLOCK_NAMES = ("Preprocess", "Sort", "Distribute", "Blend")
"""The four pipeline stages, in runtime order."""
BLOCK_FRACTIONS = (0.36, 0.10, 0.14, 0.40)
"""Reference widths of the four stages (design D3)."""

FRAME_WIDTH = 13.0
"""Outer frame width in manim units."""
FRAME_HEIGHT = 1.3
"""Outer frame height in manim units."""
ARROW_HEAD_LENGTH = 0.9
"""Triangular head length of the block arrow."""
ARROW_HEAD_HEIGHT = 1.6
"""Full head height of the block arrow."""
ARROW_SHAFT_HEIGHT = 0.65
"""Rectangular shaft height of the block arrow."""


class PipelineSlide(NamedTuple):
    """The mobjects of the pipeline slide plus handles for animation."""

    title: Text
    """Centered slide title."""
    frame: Rectangle
    """Stroke-only outer frame around the pipeline blocks."""
    blocks: list[VGroup]
    """One rectangle-plus-label group per stage, left to right."""
    arrow: VGroup
    """The block arrow with its shaft label, drawn in after the blocks."""
    number: Text
    """Bottom-right slide number."""


def apply_pipeline_theme(scene: Slide) -> tuple[ManimColor, ManimColor]:
    """Apply the Karma Light HC theme and return its palette colors.

    :param scene: the manim-slides scene to theme.
    :return: the (foreground, background) palette colors used for text and
        block labels respectively.
    """
    apply_theme(scene, THEME_NAME, themes_dir=PIPELINE_MEDIA_DIR / "themes")
    palette = convert_colors_to_manim_colors(
        load_iterm2_theme(THEME_NAME, themes_dir=PIPELINE_MEDIA_DIR / "themes")
    )
    return palette["Foreground Color"], palette["Background Color"]


def build_arrow(foreground: ManimColor) -> VGroup:
    """Build the right-pointing block arrow with its shaft label.

    The silhouette is a PowerPoint-style block arrow (rectangular shaft
    plus triangular head), the same construction as the agenda arrows but
    mirrored to point right and spanning the frame width.

    :param foreground: theme foreground color for the shaft label.
    :return: the arrow polygon and its label as one group.
    """
    shaft = FRAME_WIDTH - ARROW_HEAD_LENGTH
    points = (
        (0, ARROW_SHAFT_HEIGHT / 2, 0),
        (shaft, ARROW_SHAFT_HEIGHT / 2, 0),
        (shaft, ARROW_HEAD_HEIGHT / 2, 0),
        (FRAME_WIDTH, 0, 0),
        (shaft, -ARROW_HEAD_HEIGHT / 2, 0),
        (shaft, -ARROW_SHAFT_HEIGHT / 2, 0),
        (0, -ARROW_SHAFT_HEIGHT / 2, 0),
    )
    arrow = Polygon(
        *points,
        fill_color=m.BLUE_A,
        fill_opacity=0.5,
        stroke_color=m.BLUE_E,
        stroke_width=2,
    )
    label = Text("Render pipeline runtime", font_size=30, color=foreground)
    label.move_to(RIGHT * (shaft / 2))
    return VGroup(arrow, label)


def build_pipeline(foreground: ManimColor, label_color: ManimColor) -> PipelineSlide:
    """Build the pipeline slide mobjects without animating them.

    :param foreground: theme foreground color for title, arrow label and
        slide number.
    :param label_color: theme background color for the block labels.
    :return: the slide's mobjects with handles for animation.
    """
    title = Text("Blend stage takes a while", font_size=52, color=foreground)
    title.to_edge(UP, buff=0.55)

    frame = Rectangle(
        width=FRAME_WIDTH,
        height=FRAME_HEIGHT,
        fill_opacity=0,
        stroke_color=m.BLUE_E,
        stroke_width=4,
    )
    frame.move_to(UP * 0.9)

    inner_width = FRAME_WIDTH - 0.12
    block_height = FRAME_HEIGHT - 0.12
    blocks = [
        _build_block(name, inner_width * fraction, block_height, label_color)
        for name, fraction in zip(BLOCK_NAMES, BLOCK_FRACTIONS)
    ]
    # Negative buff overlaps the block strokes so each boundary reads as a
    # single dark divider instead of a background seam (design D3).
    VGroup(*blocks).arrange(RIGHT, buff=-0.03).move_to(frame)

    arrow = build_arrow(foreground)
    arrow.move_to(DOWN * 1.1)

    number = Text("8", font_size=28, color=foreground)
    number.to_corner(DOWN + RIGHT, buff=0.35)
    return PipelineSlide(title, frame, blocks, arrow, number)


def _build_block(
    name: str, width: float, height: float, label_color: ManimColor
) -> VGroup:
    """Build one pipeline block: filled rectangle with a centered label.

    :param name: the stage name shown on the block.
    :param width: block width in manim units.
    :param height: block height in manim units.
    :param label_color: theme background color for the label.
    :return: the rectangle and label as one group.
    """
    block = Rectangle(
        width=width,
        height=height,
        fill_color=m.BLUE_A,
        fill_opacity=1,
        stroke_color=m.BLUE_E,
        stroke_width=2,
    )
    label = Text(name, font_size=30, color=label_color)
    # Cap the label so narrow blocks like "Distribute" never overflow.
    label.set_width(min(label.width, width * 0.9))
    label.move_to(block)
    return VGroup(block, label)


class pipeline(Slide):
    """Present the pipeline-runtime slide with sequential draw-ins."""

    def construct(self) -> None:
        """Draw the blocks in from left to right, then the arrow."""
        foreground, label_color = apply_pipeline_theme(self)
        slide = build_pipeline(foreground, label_color)
        self.add(slide.title, slide.frame, slide.number)
        for block in slide.blocks:
            self.play(DrawBorderThenFill(block))
        self.play(DrawBorderThenFill(slide.arrow))
