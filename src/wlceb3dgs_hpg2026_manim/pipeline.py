from __future__ import annotations

from pathlib import Path
from typing import NamedTuple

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
    Write,
    config,
)
from manim_slides import Slide

from wlceb3dgs_hpg2026_manim.reference_colors import (
    INK,
    PAPER,
    PIPELINE_BLEND_FILL,
    PIPELINE_BLEND_STROKE,
    PIPELINE_FILL,
    PIPELINE_STROKE,
)

REPO_ROOT = Path(__file__).resolve().parents[2]

BLOCK_NAMES = ("Preprocess", "Sort", "Distribute", "Blend")
BLOCK_FRACTIONS = (0.36, 0.10, 0.14, 0.40)

BAR_WIDTH = 13.0
BAR_HEIGHT = 1.2
BLOCK_STROKE_WIDTH = 4
BLOCK_RUN_TIME = 1.0


class PipelineSlide(NamedTuple):
    title: Text
    blocks: list[VGroup]
    caption: Text
    number: Text


def build_pipeline(foreground: ManimColor, label_color: ManimColor) -> PipelineSlide:
    title = Text("Blend stage takes a while", font_size=52, color=foreground)
    title.to_edge(UP, buff=0.55)

    caption = Text("Render pipeline runtime", font_size=30, color=foreground)

    base = (PIPELINE_FILL, PIPELINE_STROKE)
    accent = (PIPELINE_BLEND_FILL, PIPELINE_BLEND_STROKE)
    blocks = []
    for index, (name, fraction) in enumerate(zip(BLOCK_NAMES, BLOCK_FRACTIONS)):
        fill, stroke = accent if index == len(BLOCK_NAMES) - 1 else base
        blocks.append(
            _build_block(
                name, BAR_WIDTH * fraction, BAR_HEIGHT, label_color, fill, stroke
            )
        )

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
    block = Rectangle(
        width=width,
        height=height,
        fill_color=fill,
        fill_opacity=1,
        stroke_color=stroke,
        stroke_width=BLOCK_STROKE_WIDTH,
    )
    label = Text(name, font_size=30, color=label_color)

    label.set_width(min(label.width, width * 0.9))
    label.move_to(block)
    return VGroup(block, label)


class pipeline(Slide):
    def construct(self) -> None:
        self.camera.background_color = PAPER
        slide = build_pipeline(INK, PAPER)

        self.play(Write(slide.title), Write(slide.caption), Write(slide.number))
        for block in slide.blocks:
            shape, label = block
            self.play(DrawBorderThenFill(shape, run_time=BLOCK_RUN_TIME), Write(label))

        self.wait()
        self.next_slide(auto_next=True)
        blank_card = Rectangle(
            width=config.frame_width + 0.1,
            height=config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(
            VGroup(slide.title, slide.caption, slide.number, *slide.blocks),
            blank_card,
            direction=LEFT,
        )
