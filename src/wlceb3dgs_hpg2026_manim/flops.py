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
    CHART_GREEN,
    FASTER_GS_STEEL_BLUE,
    INK,
    PAPER,
)

DATASETS = ("Mip-NeRF 360", "Tanks & Temples", "Deep Blending")
VALUES = (
    (5.249, 2.309),
    (5.616, 3.854),
    (3.514, 1.784),
)
SERIES = ("Faster-GS", "Ours")
Y_TICKS = (0, 1, 2, 3, 4, 5, 6)


class flops(Slide):
    def construct(self) -> None:
        self.camera.background_color = PAPER

        chart = build_grouped_bar_chart(
            datasets=DATASETS,
            series=SERIES,
            values=VALUES,
            y_ticks=Y_TICKS,
            series_colors=(FASTER_GS_STEEL_BLUE, CHART_GREEN),
            y_label="GFLOP (lower is better)",
            plot_width=8.6,
            plot_height=3.8,
            bar_width=0.8,
            group_gap=1.3,
        )
        body = VGroup(chart.axes, chart.bars)
        body_midpoint_x = (body.get_left()[0] + body.get_right()[0]) / 2
        for part in chart:
            part.shift((-body_midpoint_x, 0, 0))
        chart_group = VGroup(*chart)
        chart_group.shift((0, -0.5 - chart_group.get_center()[1], 0))

        title = Text(
            "Warp-level culling saves significant FLOPs",
            font_size=44,
            color=INK,
        ).to_edge(UP, buff=0.5)
        number = Text("19", font_size=28, color=INK).to_corner(DOWN + RIGHT, buff=0.35)

        self.play(Write(title), Write(number))

        self.play(FadeIn(chart.axes), Write(chart.labels))

        self.play(*(GrowFromEdge(bar, DOWN) for group in chart.bars for bar in group))

        self.play(FadeIn(chart.legend))
        self.wait()
        self.next_slide()

        white_card = Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(VGroup(title, number, chart_group), white_card, direction=m.LEFT)
