from __future__ import annotations

import manim as m
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Rectangle,
    Text,
    VGroup,
)
from manim_slides import Slide

from wlceb3dgs_hpg2026_manim.reference_colors import CHART_GREEN, INK, PAPER

ITEMS = (
    "Warp-level culling.",
    "Adjusted render batch size.",
    "Rearrange data in shared memory.",
)


def build_contributions(
    slide_number: int,
    *,
    title: str,
    states: tuple[tuple[bool, str], ...],
) -> VGroup:
    heading = Text(title, font_size=48, color=INK).to_edge(UP, buff=0.5)

    rows = VGroup()
    for index, (text, (checked, gain)) in enumerate(zip(ITEMS, states, strict=True)):
        row = VGroup(
            Text(f"{index + 1}. {text}", font_size=32, color=INK),
        )
        if checked:
            extras = VGroup(
                Text("✓", font_size=32, color=CHART_GREEN),
                Text(f" ({gain})", font_size=32, color=INK),
            ).arrange(RIGHT, buff=0.15, aligned_edge=m.ORIGIN)
            row.add(extras)
        row.arrange(RIGHT, buff=0.3, aligned_edge=m.ORIGIN)
        rows.add(row)
    rows.arrange(DOWN, buff=1.05, aligned_edge=LEFT)
    rows.to_edge(LEFT, buff=0.7)
    rows.shift(DOWN * 0.2)

    number = Text(str(slide_number), font_size=28, color=INK).to_corner(
        DOWN + RIGHT, buff=0.35
    )
    return VGroup(heading, rows, number)


class _ChecklistScene(Slide):
    SLIDE_NUMBER: int
    TITLE: str
    STATES: tuple[tuple[bool, str], ...]
    DRAW_IN: bool = False

    def construct(self) -> None:
        self.camera.background_color = PAPER
        checklist = build_contributions(
            self.SLIDE_NUMBER, title=self.TITLE, states=self.STATES
        )
        if self.DRAW_IN:
            heading, rows, number = checklist
            self.add(number)
            self.play(m.Write(heading), m.Write(rows))
        else:
            self.add(checklist)
        self.wait()
        self.next_slide(auto_next=True)

        white_card = Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(checklist, white_card, direction=LEFT)


class three_optimizations(_ChecklistScene):
    SLIDE_NUMBER = 15
    TITLE = "Three optimizations"
    STATES = ((False, ""), (False, ""), (False, ""))
    DRAW_IN = True


class contributions_warp(_ChecklistScene):
    SLIDE_NUMBER = 20
    TITLE = "Three contributions"
    STATES = (
        (True, "+13.57% frame time improvement"),
        (False, ""),
        (False, ""),
    )


class contributions_batch(_ChecklistScene):
    SLIDE_NUMBER = 23
    TITLE = "Three contributions"
    STATES = (
        (True, "+13.57% frame time improvement"),
        (True, "+8.75%"),
        (False, ""),
    )


class contributions_all(_ChecklistScene):
    SLIDE_NUMBER = 25
    TITLE = "Three contributions"
    STATES = (
        (True, "+13.57% frame time improvement"),
        (True, "+8.75%"),
        (True, "+5.44%"),
    )
