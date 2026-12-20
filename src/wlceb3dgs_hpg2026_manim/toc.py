"""Agenda ("In this talk…") slides for the HPG 2026 presentation.

The agenda slides invert the Karma Light HC palette on purpose: the
theme's foreground (black) becomes the background and the theme's
background (white) becomes the text color, for contrast against the
light opening slides.
"""

from __future__ import annotations

from pathlib import Path
from typing import NamedTuple

import manim as m
from manim import DOWN, LEFT, RIGHT, UP, Line, ManimColor, Polygon, Text, VGroup
from manim_slides import Slide
from manim_themes import apply_theme, load_iterm2_theme
from manim_themes.manim_theme import convert_colors_to_manim_colors

REPO_ROOT = Path(__file__).resolve().parents[2]
TOC_MEDIA_DIR = REPO_ROOT / "media" / "toc"
THEME_NAME = "Karma Light HC"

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


def apply_inverted_theme(scene: Slide) -> ManimColor:
    """Apply the Karma Light HC theme to *scene* and invert its palette.

    The scene background becomes the theme's foreground and the returned
    color (the theme's background) is the color agenda content should use,
    so the slides read as a deliberate dark counterpart of the intro.

    :param scene: the manim-slides scene to theme.
    :return: the color to render agenda content in.
    """
    apply_theme(scene, THEME_NAME, themes_dir=TOC_MEDIA_DIR / "themes")
    palette = convert_colors_to_manim_colors(
        load_iterm2_theme(THEME_NAME, themes_dir=TOC_MEDIA_DIR / "themes")
    )
    scene.camera.background_color = palette["Foreground Color"]  # pyrefly: ignore
    return palette["Background Color"]


def block_arrow(target: m.Mobject, gap: float = 0.2) -> Polygon:
    """Build a filled block arrow pointing left at *target*.

    The silhouette is a PowerPoint-style block arrow (rectangular shaft
    plus triangular head) in the applied theme's primary blue.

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
    arrow = Polygon(*points, stroke_width=0, fill_opacity=1, color=m.BLUE_A)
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
    :param foreground: the color for all content, from
        :func:`apply_inverted_theme`.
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
        foreground = apply_inverted_theme(self)
        agenda = build_agenda(3, foreground)
        # The hard cut from the intro's black slide lands on the static
        # chrome; only the title and items draw in (design D3). The Write
        # animations also keep this first slide from being dropped.
        self.add(agenda.number, agenda.rule)
        self.play(m.Write(agenda.title), m.Write(agenda.items))
        self.next_slide()

        number_4 = Text("4", font_size=28, color=foreground).move_to(agenda.number)
        arrow = block_arrow(agenda.items[0])
        self.play(m.Transform(agenda.number, number_4), m.DrawBorderThenFill(arrow))
        self.next_slide(auto_next=True)

        # The white page auto-advances: when its video ends the player
        # hard-cuts to the results module's first slide, title and all.
        white_page = m.Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=foreground,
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

    Reproduces reference slide 7 on the inverted palette: the number-7 agenda
    with the block arrow on the second item, held fully formed - the audience
    has already seen this slide - then wiped to the white page that hands the
    deck over to the pipeline module.
    """

    def construct(self) -> None:
        """Hold the static agenda, then wipe it to a white page that
        auto-advances into the pipeline presentation."""
        foreground = apply_inverted_theme(self)
        agenda = build_agenda(7, foreground, arrow_target=1)
        assert agenda.arrow is not None  # arrow_target=1 always builds one
        content = VGroup(
            agenda.title, agenda.items, agenda.number, agenda.rule, agenda.arrow
        )
        # Fade in after the hard cut from the black card: frame 0 is the
        # same pure black, so the cut is invisible and the agenda eases in
        # instead of popping. The wait() then holds the formed slide for
        # the presenter.
        self.play(m.FadeIn(content))
        self.wait()
        self.next_slide(auto_next=True)

        # The white page auto-advances: when its video ends the player
        # hard-cuts to the pipeline module's first slide.
        white_page = m.Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=foreground,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(content, white_page, direction=LEFT)
