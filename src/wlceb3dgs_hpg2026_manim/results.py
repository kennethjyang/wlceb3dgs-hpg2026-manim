"""Results slides for the HPG 2026 presentation.

Slide 5 compares rendering throughput across two GPUs; slide 6 shows the
bit-identical-output proof. Chart colors come from the applied Karma Light
HC theme (design D2): the theme's primary blue for the baseline bars and
the theme's secondary green for the Ours bar, arrows and percentage
labels. The named color constants are read at call time so they resolve
to the theme palette, never to manim's defaults.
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
    FadeIn,
    Group,
    GrowFromEdge,
    ImageMobject,
    Line,
    Rectangle,
    Text,
    VGroup,
    Write,
)
from manim_slides import Slide
from manim_themes import apply_theme, load_iterm2_theme
from manim_themes.manim_theme import convert_colors_to_manim_colors

REPO_ROOT = Path(__file__).resolve().parents[2]
ASSETS_DIR = REPO_ROOT / "assets"
RESULTS_MEDIA_DIR = REPO_ROOT / "media" / "results"
THEME_NAME = "Karma Light HC"

# Rendering throughput in FPS, read from the "Teaser" sheet of
# "SCEB3DGS paper metrics.ods" (columns "RTX 4090" and "RTX 2070 Super"),
# rounded to the precision published in the deck.
FPS_RTX_4090 = (189.0, 285.0, 774.2, 937.4, 1111.6)
FPS_RTX_2070_SUPER = (88.0, 133.0, 334.1, 390.5, 513.8)
METHODS = ("3DGS", "TC-GS", "FlashGS", "Faster-GS", "Ours")

# Gain of Ours over Faster-GS, derived from the constants above (D1).
PCT_RTX_4090 = round((FPS_RTX_4090[-1] / FPS_RTX_4090[-2] - 1) * 100)
PCT_RTX_2070_SUPER = round((FPS_RTX_2070_SUPER[-1] / FPS_RTX_2070_SUPER[-2] - 1) * 100)

# PSNR printed in the label boxes of reference slide 6.
PSNR = "27.52"

PLOT_WIDTH = 5.0
PLOT_HEIGHT = 3.4
BAR_WIDTH = 0.5


class ChartGroup(NamedTuple):
    """One bar chart split into the sub-groups animated per phase (D3)."""

    axes: VGroup
    """Axis lines, gridlines, tick and category labels, and the subtitle."""
    bars: VGroup
    """The five method bars; the last (Ours) is the theme's secondary."""
    annotations: VGroup
    """The percentage label and the arrow pointing at the Ours bar."""


def build_bar_chart(
    subtitle: str,
    values: tuple[float, ...],
    y_ticks: tuple[float, ...],
    *,
    percentage: int,
) -> ChartGroup:
    """Build one bar chart as separately animatable sub-groups.

    The plot area's bottom-left corner sits at the origin: the x-axis runs
    along +x, the y-axis along +y, bars grow up from the x-axis and the
    category labels sit below it. Colors are read from the applied theme
    at call time.

    :param subtitle: chart subtitle, e.g. the GPU name.
    :param values: FPS per :data:`METHODS`, in order.
    :param y_ticks: y-axis tick values, starting at 0.
    :param percentage: Ours-over-Faster-GS gain shown next to the arrow.
    :return: the chart split into axes, bars and annotations.
    """
    scale = PLOT_HEIGHT / y_ticks[-1]
    slot = PLOT_WIDTH / len(values)

    gridlines = VGroup()
    tick_labels = VGroup()
    for tick in y_ticks:
        y = tick * scale
        if tick:
            gridlines.add(
                Line(
                    start=(0, y, 0),
                    end=(PLOT_WIDTH, y, 0),
                    color=m.GREY_C,
                    stroke_width=1,
                    stroke_opacity=0.4,
                )
            )
        tick_labels.add(
            Text(f"{tick:,}", font_size=24).move_to((-0.2, y, 0), aligned_edge=RIGHT)
        )

    category_labels = VGroup()
    x_ticks = VGroup()
    for i, method in enumerate(METHODS):
        center = (i + 0.5) * slot
        label = Text(method, font_size=24).rotate(45 * m.DEGREES)
        # Anchor the text's tail (its upper-right end) at the bar base so
        # the label hangs down-left instead of drifting right of the bar.
        label.move_to((center, -0.12, 0), aligned_edge=UP + RIGHT)
        category_labels.add(label)
        x_ticks.add(
            Line(
                start=(center, 0, 0),
                end=(center, -0.1, 0),
                color=m.GREY_E,
                stroke_width=1.5,
            )
        )

    axis_lines = VGroup(
        Line(
            start=(0, 0, 0), end=(0, PLOT_HEIGHT, 0), color=m.GREY_E, stroke_width=1.5
        ),
        Line(
            start=(0, 0, 0),
            end=(PLOT_WIDTH, 0, 0),
            color=m.GREY_E,
            stroke_width=1.5,
        ),
    )
    subtitle_text = Text(subtitle, font_size=30).move_to(
        (PLOT_WIDTH / 2, PLOT_HEIGHT + 0.55, 0)
    )
    axes = VGroup(
        axis_lines, gridlines, tick_labels, category_labels, x_ticks, subtitle_text
    )

    bars = VGroup(
        *(
            Rectangle(
                width=BAR_WIDTH,
                height=value * scale,
                fill_opacity=1,
                stroke_width=0,
                color=m.GREEN if i == len(values) - 1 else m.BLUE,
            ).move_to(((i + 0.5) * slot, value * scale / 2, 0))
            for i, value in enumerate(values)
        )
    )

    arrow_y = (values[-2] + values[-1]) / 2 * scale
    percentage_text = Text(
        f"+{percentage}%",
        font_size=36,
        weight=m.BOLD,
        color=m.GREEN,
    ).move_to((PLOT_WIDTH - 3.15, arrow_y, 0), aligned_edge=RIGHT)
    arrow = m.Arrow(
        start=(PLOT_WIDTH - 2.95, arrow_y, 0),
        end=(PLOT_WIDTH - 0.8, arrow_y, 0),
        buff=0,
        stroke_width=10,
        color=m.GREEN,
    )
    annotations = VGroup(percentage_text, arrow)

    return ChartGroup(axes, bars, annotations)


class results(Slide):
    """Present the FPS comparison, then the bit-identical proof."""

    def construct(self) -> None:
        """Animate the two charts, wipe to slide 6, and close on a black card."""
        apply_theme(self, THEME_NAME, themes_dir=RESULTS_MEDIA_DIR / "themes")
        palette = convert_colors_to_manim_colors(
            load_iterm2_theme(THEME_NAME, themes_dir=RESULTS_MEDIA_DIR / "themes")
        )
        on_image = palette["Background Color"]

        chart_4090 = build_bar_chart(
            "RTX 4090", FPS_RTX_4090, (0, 300, 600, 900, 1200), percentage=PCT_RTX_4090
        )
        chart_2070 = build_bar_chart(
            "RTX 2070 Super",
            FPS_RTX_2070_SUPER,
            (0, 200, 400, 600),
            percentage=PCT_RTX_2070_SUPER,
        )
        chart_4090_group = VGroup(*chart_4090).shift((-5.4, -1.9, 0))
        chart_2070_group = VGroup(*chart_2070).shift((0.9, -1.9, 0))
        charts = VGroup(chart_4090_group, chart_2070_group)

        title_5 = Text("Faster rendering FPS", font_size=48).to_edge(UP, buff=0.5)
        number_5 = Text("5", font_size=28).to_corner(DOWN + RIGHT, buff=0.35)
        slide_5 = VGroup(number_5, title_5, charts)

        # Phase 1: axes in. Phase 2: bars grow from the x-axis. Phase 3:
        # arrow and percentages drawn in. Both charts together per phase.
        self.add(number_5)
        # Slide 5 opens on the hard cut from the agenda's white page: the
        # title draws in first, then the chart phases follow.
        self.play(Write(title_5))
        self.play(FadeIn(chart_4090.axes), FadeIn(chart_2070.axes))
        # Each bar grows on its own baseline-anchored animation; the group
        # is never scaled as a unit. Both charts stay synchronized.
        self.play(
            *(GrowFromEdge(bar, DOWN) for bar in chart_4090.bars),
            *(GrowFromEdge(bar, DOWN) for bar in chart_2070.bars),
        )
        self.play(
            DrawBorderThenFill(chart_4090.annotations[1]),
            DrawBorderThenFill(chart_2070.annotations[1]),
            FadeIn(chart_4090.annotations[0]),
            FadeIn(chart_2070.annotations[0]),
        )
        self.next_slide()

        # Slide 6: static proof slide, held after the wipe (D4).
        photo = ImageMobject(str(ASSETS_DIR / "bicycle.png"))
        photo.width = 7.57
        photo.height = 5.29
        photo.move_to(DOWN * 0.35)
        title = Text("Bit-identical output!", font_size=48).to_edge(UP, buff=0.55)
        split = Line(
            start=photo.get_top(),
            end=photo.get_bottom(),
            color=on_image,
            stroke_width=4,
        )
        box_height = 1.05
        box_top = photo.get_bottom()[1] + 0.05 + box_height
        box_left = Rectangle(
            width=3.48,
            height=box_height,
            fill_color=palette["Foreground Color"],
            fill_opacity=0.55,
            stroke_width=0,
        ).move_to((-1.86, box_top - box_height / 2, 0))
        box_right = Rectangle(
            width=3.48,
            height=box_height,
            fill_color=palette["Foreground Color"],
            fill_opacity=0.55,
            stroke_width=0,
        ).move_to((1.86, box_top - box_height / 2, 0))

        def label(method: str) -> VGroup:
            """Two left-aligned theme-background lines for one PSNR box."""
            return VGroup(
                Text(method, font_size=32, weight=m.BOLD, color=on_image),
                Text(f"PSNR:  {PSNR}", font_size=32, weight=m.BOLD, color=on_image),
            ).arrange(DOWN, buff=0.18, aligned_edge=LEFT)

        labels = VGroup(label("Faster-GS"), label("Ours"))
        for box, text in zip((box_left, box_right), labels):
            text.move_to(box.get_left() + RIGHT * 0.3, aligned_edge=LEFT)
        number_6 = Text("6", font_size=28).to_corner(DOWN + RIGHT, buff=0.35)
        slide_6 = Group(title, photo, split, box_left, box_right, labels, number_6)

        self.wipe(slide_5, slide_6, direction=LEFT)
        self.wait()
        self.next_slide(auto_next=True)

        # Full-frame black card - the inverted agenda palette's background -
        # slightly oversized so the frame-edge rasterization seam stays
        # hidden. Wiping it in keeps the final frame fully black, hiding the
        # cut into the agenda-return slide.
        black_card = Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=palette["Foreground Color"],
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(slide_6, black_card, direction=LEFT)
