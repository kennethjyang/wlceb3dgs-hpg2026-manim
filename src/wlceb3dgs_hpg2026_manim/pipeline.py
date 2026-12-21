"""Pipeline-runtime slide for the HPG 2026 presentation.

Rebuilds reference slide 8 ("Blend stage takes a while"): a
cost-proportional four-block pipeline bar, the "Render pipeline runtime"
caption beneath it, and the slide number in the bottom-right corner. All
colors derive from the Karma Light HC theme.
"""

from __future__ import annotations

from pathlib import Path
from typing import NamedTuple

import manim as m
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    DrawBorderThenFill,
    ManimColor,
    Rectangle,
    Text,
    VGroup,
    config,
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

BAR_WIDTH = 13.0
"""Total width of the block bar in manim units."""
BAR_HEIGHT = 1.2
"""Height of each pipeline block in manim units."""
BLOCK_STROKE_WIDTH = 4
"""Thicker per-block stroke width (design D3)."""
BLOCK_RUN_TIME = 1.0
"""Middle-ground per-block draw-in time (design D1)."""


class PipelineSlide(NamedTuple):
    """The mobjects of the pipeline slide plus handles for animation."""

    title: Text
    """Centered slide title."""
    blocks: list[VGroup]
    """One rectangle-plus-label group per stage, left to right."""
    caption: Text
    """Static "Render pipeline runtime" caption below the bar."""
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


def build_pipeline(foreground: ManimColor, label_color: ManimColor) -> PipelineSlide:
    """Build the pipeline slide mobjects without animating them.

    :param foreground: theme foreground color for title, caption and slide
        number.
    :param label_color: theme background color for the block labels.
    :return: the slide's mobjects with handles for animation.
    """
    title = Text("Blend stage takes a while", font_size=52, color=foreground)
    title.to_edge(UP, buff=0.55)

    caption = Text("Render pipeline runtime", font_size=30, color=foreground)

    # The last stage carries the theme's gold accent rung (design D2).
    base = (m.BLUE_A, m.BLUE_E)
    accent = (m.GOLD_A, m.GOLD_E)
    blocks = []
    for index, (name, fraction) in enumerate(zip(BLOCK_NAMES, BLOCK_FRACTIONS)):
        fill, stroke = accent if index == len(BLOCK_NAMES) - 1 else base
        blocks.append(
            _build_block(
                name, BAR_WIDTH * fraction, BAR_HEIGHT, label_color, fill, stroke
            )
        )
    # Negative buff overlaps the block strokes so each boundary reads as a
    # single dark divider instead of a background seam (design D3). The bar
    # and caption sit closer together, slightly below the slide center.
    bar = VGroup(*blocks).arrange(RIGHT, buff=-0.03)
    VGroup(bar, caption).arrange(DOWN, buff=0.6).move_to(DOWN * 0.5)

    number = Text("8", font_size=28, color=foreground)
    number.to_corner(DOWN + RIGHT, buff=0.35)
    return PipelineSlide(title, blocks, caption, number)


def _build_block(
    name: str,
    width: float,
    height: float,
    label_color: ManimColor,
    fill: ManimColor,
    stroke: ManimColor,
) -> VGroup:
    """Build one pipeline block: filled rectangle with a centered label.

    :param name: the stage name shown on the block.
    :param width: block width in manim units.
    :param height: block height in manim units.
    :param label_color: theme background color for the label.
    :param fill: theme fill color for the rectangle.
    :param stroke: theme stroke color for the rectangle.
    :return: the rectangle and label as one group.
    """
    block = Rectangle(
        width=width,
        height=height,
        fill_color=fill,
        fill_opacity=1,
        stroke_color=stroke,
        stroke_width=BLOCK_STROKE_WIDTH,
    )
    label = Text(name, font_size=30, color=label_color)
    # Cap the label so narrow blocks like "Distribute" never overflow.
    label.set_width(min(label.width, width * 0.9))
    label.move_to(block)
    return VGroup(block, label)


class pipeline(Slide):
    """Present the pipeline-runtime slide with sequential draw-ins."""

    def construct(self) -> None:
        """Fade the chrome in, then draw the blocks left to right as progress."""
        foreground, label_color = apply_pipeline_theme(self)
        slide = build_pipeline(foreground, label_color)
        # Fade the chrome in after the hard cut from the recap's white page:
        # frame 0 is the same white, so the cut is invisible and the text
        # eases in instead of popping.
        self.play(m.FadeIn(slide.title, slide.caption, slide.number))
        for block in slide.blocks:
            self.play(DrawBorderThenFill(block, run_time=BLOCK_RUN_TIME))

        # Hold the finished slide, then close on a full-frame blank card in
        # the theme's background color: slightly oversized so the frame-edge
        # rasterization seam stays hidden, and auto-advanced so the player's
        # hard cut to the blend show lands on slide 9's identical blank first
        # frame (design D1 of the blend-kernel-slides change).
        self.wait()
        self.next_slide(auto_next=True)
        blank_card = Rectangle(
            width=config.frame_width + 0.1,
            height=config.frame_height + 0.1,
            fill_color=label_color,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(
            VGroup(slide.title, slide.caption, slide.number, *slide.blocks),
            blank_card,
            direction=LEFT,
        )
