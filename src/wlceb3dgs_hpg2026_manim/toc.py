"""Agenda ("In this talk…") slides for the HPG 2026 presentation.

The agenda slides invert the light palette on purpose: the reference
ink (black) is the background and paper (white) is the text color, for
contrast against the light opening slides.
"""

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
    """The mobjects of one agenda slide plus handles for animation."""

    title: Text
    """The slide title at the top edge."""
    items: VGroup
    """The three numbered agenda items, left-aligned below the title."""
    number: Text
    """The bottom-right slide number, transformed on later agenda slides."""
    rule: Line
    """The full-width footer rule along the bottom edge."""
    arrow: Polygon | None
    """Block arrow pointing at an item, when the builder was asked for one."""


def block_arrow(target: m.Mobject, gap: float = 0.2) -> Polygon:
    """Build a filled block arrow pointing left at *target*.

    The silhouette is a PowerPoint-style block arrow (rectangular shaft
    plus triangular head) in the reference agenda blue.

    :param target: the mobject the arrow should point at.
    :param gap: horizontal distance between the arrow tip and *target*.
    :return: the arrow, positioned just to the right of *target*.
    """
    height = 1.1  # full head height
    shaft = 0.5  # shaft height
    head = 0.7  # triangular head length
    shaft_len = 2.15  # rectangular shaft length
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
    """Build one agenda slide: title, items, slide number and footer rule.

    :param slide_number: the number shown in the bottom-right corner.
    :param foreground: the color for all content (paper on ink).
    :param arrow_target: optional index into :data:`AGENDA_ITEMS`; when
        given, a block arrow pointing at that item is included.
    :return: the slide's mobjects with handles for animation.
    """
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
    """Present the agenda slides with the inverted palette."""

    def construct(self) -> None:
        """Draw the number-3 agenda in after the hard cut, morph into slide 4,
        then - once the presenter advances - push the agenda off to a white
        page that auto-advances into the results module."""
        self.camera.background_color = INK
        agenda = build_agenda(3, PAPER)
        # The hard cut from the intro's black slide lands on the static
        # chrome; only the title and items draw in (design D3). The Write
        # animations also keep this first slide from being dropped.
        self.add(agenda.number, agenda.rule)
        self.play(m.Write(agenda.title), m.Write(agenda.items))
        self.next_slide()

        number_4 = Text("4", font_size=28, color=PAPER).move_to(agenda.number)
        arrow = block_arrow(agenda.items[0])
        self.play(m.Transform(agenda.number, number_4), m.DrawBorderThenFill(arrow))
        self.next_slide(auto_next=True)

        # The white page auto-advances: when its video ends the player
        # hard-cuts to the results module's first slide, title and all.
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
    """Re-show the agenda after the results to re-mark the talk section.

    Reproduces reference slide 7 on the ink/paper palette: the number-7 agenda
    with the block arrow on the second item, held fully formed - the audience
    has already seen this slide - then wiped to the white page that hands the
    deck over to the pipeline module.
    """

    def construct(self) -> None:
        """Hold the static agenda, then wipe it to a white page that
        auto-advances into the pipeline presentation."""
        self.camera.background_color = INK
        agenda = build_agenda(7, PAPER, arrow_target=1)
        assert agenda.arrow is not None  # arrow_target=1 always builds one
        content = VGroup(
            agenda.title, agenda.items, agenda.number, agenda.rule, agenda.arrow
        )
        # The agenda is already fully formed on entry: the audience has
        # already seen this slide, so the text is not drawn in again.
        # The wait() holds the formed slide before the wipe.
        self.add(content)
        self.wait()
        self.next_slide(auto_next=True)

        # The white page auto-advances: when its video ends the player
        # hard-cuts to the pipeline module's first slide.
        white_page = m.Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(content, white_page, direction=LEFT)


class toc_what_did_we_do(Slide):
    """Re-show the agenda to re-mark the talk section after the chart.

    Mirrors :class:`toc_how_did_we_know`: the number-14 agenda is fully
    formed on entry from the matching black card, with the block arrow
    on the third item, holds until the presenter advances, then wipes to
    the white page that hands the deck over to the first checklist.
    """

    def construct(self) -> None:
        """Hold the static agenda, then wipe it to a white page that
        auto-advances into the three-optimizations checklist."""
        self.camera.background_color = INK
        agenda = build_agenda(14, PAPER, arrow_target=2)
        assert agenda.arrow is not None  # arrow_target=2 always builds one
        content = VGroup(
            agenda.title, agenda.items, agenda.number, agenda.rule, agenda.arrow
        )
        # Fully formed on entry: the audience has already seen this
        # slide, so the text is not drawn in again.
        self.add(content)
        self.wait()
        self.next_slide(auto_next=True)

        # The white page auto-advances: when its video ends the player
        # hard-cuts to the three-optimizations checklist.
        white_page = m.Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(content, white_page, direction=LEFT)
