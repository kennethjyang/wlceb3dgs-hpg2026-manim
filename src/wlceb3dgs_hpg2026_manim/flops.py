"""FLOP comparison chart for the HPG 2026 presentation.

Reference slide 27 (display slide 19) compares Faster-GS and Ours
blend-kernel GFLOPs per dataset. Data and series colors come from the
embedded chart object (``Object 7``) in ``HPG Talk.odp``; the chart
animates in the same phases as the results charts and closes on a
white card, hiding the cut into the next checklist.
"""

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

# Faster-GS / Ours GFLOP per dataset, from the embedded chart object
# "Object 7" in HPG Talk.odp (series Faster-GS #2a6099, Ours #00a933).
DATASETS = ("Mip-NeRF 360", "Tanks & Temples", "Deep Blending")
VALUES = (
    (5.249, 2.309),
    (5.616, 3.854),
    (3.514, 1.784),
)
SERIES = ("Faster-GS", "Ours")
Y_TICKS = (0, 1, 2, 3, 4, 5, 6)


class flops(Slide):
    """Present the Faster-GS-versus-Ours GFLOP chart."""

    def construct(self) -> None:
        """Draw the chart in results phases, then close on a white card."""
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
        for part in chart:
            part.shift((-2.0, -1.8, 0))
        chart_group = VGroup(*chart)

        title = Text(
            "Warp-level culling saves significant FLOPs",
            font_size=44,
            color=INK,
        ).to_edge(UP, buff=0.5)
        number = Text("19", font_size=28, color=INK).to_corner(DOWN + RIGHT, buff=0.35)

        # Phase 1: title and number first.
        self.play(Write(title), Write(number))
        # Phase 2: chart structure and text.
        self.play(FadeIn(chart.axes), Write(chart.labels))
        # Phase 3: each bar grows from its baseline.
        self.play(*(GrowFromEdge(bar, DOWN) for group in chart.bars for bar in group))
        # Phase 4: legend last.
        self.play(FadeIn(chart.legend))
        self.wait()
        self.next_slide(auto_next=True)

        # Full-frame white card, slightly oversized so the frame-edge
        # rasterization seam stays hidden; auto-advances into the next
        # contribution checklist.
        white_card = Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(VGroup(title, number, chart_group), white_card, direction=m.LEFT)
