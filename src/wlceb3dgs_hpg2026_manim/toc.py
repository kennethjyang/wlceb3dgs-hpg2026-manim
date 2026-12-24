from __future__ import annotations

from pathlib import Path
from typing import NamedTuple

import manim as m
from manim import DOWN, LEFT, RIGHT, UP, Line, ManimColor, Polygon, Text, VGroup
from manim_slides import Slide

from wlceb3dgs_hpg2026_manim.reference_colors import AGENDA_BLUE, INK, PAPER

REPO_ROOT = Path(__file__).resolve().parents[2]

AGENDA_ITEMS = (
    "1. How much faster?",
    "2. How did we know we could do that?",
    "3. What did we do?",
)


class AgendaGroup(NamedTuple):
    title: Text
    items: VGroup
    number: Text
    rule: Line
    arrow: Polygon | None


def block_arrow(target: m.Mobject, gap: float = 0.2) -> Polygon:
    height = 1.1
    shaft = 0.5
    head = 0.7
    shaft_len = 2.15
    points = (
        (0, 0, 0),
        (head, height / 2, 0),
        (head, shaft / 2, 0),
        (head + shaft_len, shaft / 2, 0),
        (head + shaft_len, -shaft / 2, 0),
        (head, -shaft / 2, 0),
        (head, -height / 2, 0),
    )
    arrow = Polygon(*points, stroke_width=0, fill_opacity=1, color=AGENDA_BLUE)
    arrow.next_to(target, RIGHT, buff=gap)
    return arrow


def build_agenda(
    slide_number: int,
    foreground: ManimColor,
    *,
    arrow_target: int | None = None,
) -> AgendaGroup:
    title = Text("In this talk…", font_size=56, color=foreground)
    items = VGroup(
        *(Text(text, font_size=38, color=foreground) for text in AGENDA_ITEMS)
    ).arrange(DOWN, buff=1.12, aligned_edge=LEFT)
    number = Text(str(slide_number), font_size=28, color=foreground).to_corner(
        DOWN + RIGHT, buff=0.35
    )
    half_width = m.config.frame_width / 2
    half_height = m.config.frame_height / 2
    rule = m.Line(
        start=(-half_width, -half_height, 0),
        end=(half_width, -half_height, 0),
        stroke_width=2,
        color=foreground,
    )
    title.to_edge(UP, buff=0.65)
    items.move_to(DOWN * 0.35)
    items.to_edge(LEFT, buff=0.9)

    arrow = None if arrow_target is None else block_arrow(items[arrow_target])
    return AgendaGroup(title, items, number, rule, arrow)


class toc(Slide):
    def construct(self) -> None:
        self.camera.background_color = INK
        agenda = build_agenda(3, PAPER)

        self.add(agenda.number, agenda.rule)
        self.play(m.Write(agenda.title), m.Write(agenda.items))
        self.next_slide()

        number_4 = Text("4", font_size=28, color=PAPER).move_to(agenda.number)
        arrow = block_arrow(agenda.items[0])
        self.play(m.Transform(agenda.number, number_4), m.DrawBorderThenFill(arrow))
        self.next_slide(auto_next=True)

        white_page = m.Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(
            VGroup(agenda.title, agenda.items, agenda.number, agenda.rule, arrow),
            white_page,
            direction=LEFT,
        )


class toc_how_did_we_know(Slide):
    def construct(self) -> None:
        self.camera.background_color = INK
        agenda = build_agenda(7, PAPER, arrow_target=1)
        assert agenda.arrow is not None
        content = VGroup(
            agenda.title, agenda.items, agenda.number, agenda.rule, agenda.arrow
        )

        self.add(content)
        self.wait()
        self.next_slide(auto_next=True)

        white_page = m.Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(content, white_page, direction=LEFT)


class toc_what_did_we_do(Slide):
    def construct(self) -> None:
        self.camera.background_color = INK
        agenda = build_agenda(14, PAPER, arrow_target=2)
        assert agenda.arrow is not None
        content = VGroup(
            agenda.title, agenda.items, agenda.number, agenda.rule, agenda.arrow
        )

        self.add(content)
        self.wait()
        self.next_slide(auto_next=True)

        white_page = m.Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(content, white_page, direction=LEFT)
