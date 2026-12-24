from __future__ import annotations

import manim as m
from manim import (
    DOWN,
    RIGHT,
    UP,
    FadeIn,
    GrowFromEdge,
    Rectangle,
    Text,
    VGroup,
    Write,
)
from manim_slides import Slide

from wlceb3dgs_hpg2026_manim.charts import build_grouped_bar_chart
from wlceb3dgs_hpg2026_manim.reference_colors import (
    CHART_NAVY,
    CHART_ORANGE,
    INK,
    PAPER,
)

DATASETS = ("Mip-NeRF 360", "Tanks & Temples", "Deep Blending")
VALUES = (
    (1314.06, 530.79),
    (1262.63, 533.33),
    (1795.33, 656.17),
)
SERIES = ("Theoretical", "Actual")
Y_TICKS = (0, 500, 1000, 1500, 2000)


class motivation(Slide):
    def construct(self) -> None:
        self.camera.background_color = PAPER

        chart = build_grouped_bar_chart(
            datasets=DATASETS,
            series=SERIES,
            values=VALUES,
            y_ticks=Y_TICKS,
            series_colors=(CHART_NAVY, CHART_ORANGE),
            y_label="Hz (higher is better)",
            subtitle="RTX 2070 Super",
            plot_width=8.6,
            plot_height=3.8,
            bar_width=0.8,
            group_gap=1.3,
        )
        chart_group = VGroup(*chart).move_to((0, -0.5, 0))

        chart_group.shift((-chart.axes.get_center()[0], 0, 0))

        title = Text(
            "Blend kernel has ≥2x less throughput than theoretical",
            font_size=34,
            color=INK,
        ).to_edge(UP, buff=0.45)
        number = Text("13", font_size=28, color=INK).to_corner(DOWN + RIGHT, buff=0.35)

        self.play(Write(title), Write(number))

        self.play(
            FadeIn(chart.axes),
            Write(chart.labels),
        )

        self.play(*(GrowFromEdge(bar, DOWN) for group in chart.bars for bar in group))

        self.play(FadeIn(chart.legend))
        self.wait()
        self.next_slide(auto_next=True)

        black_card = Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=INK,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(VGroup(title, number, chart_group), black_card, direction=m.LEFT)
