"""Batch-size line chart for the HPG 2026 presentation.

Reference slides 29-30 (display slides 21-22): frame-time improvement
over Faster-GS versus the number of splats processed per batch. Data
comes from the embedded chart object (``Object 6``; ``Object 10``
holds the same values) in ``HPG Talk.odp``. The first click zooms the
same data into the 14-16% range by transforming the axes and line
geometry in place, then the module closes on a white card.
"""

from __future__ import annotations

import manim as m
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Create,
    FadeIn,
    Line,
    Polygon,
    Rectangle,
    ReplacementTransform,
    Square,
    Text,
    Transform,
    VGroup,
    Write,
    config,
)
from manim_slides import Slide

from wlceb3dgs_hpg2026_manim.reference_colors import (
    CHART_AXIS_GREY,
    CHART_GREY,
    CHART_NAVY,
    CHART_ORANGE,
    CHART_YELLOW,
    INK,
    PAPER,
)

# % improvement over Faster-GS at each batch size, from the embedded
# chart object "Object 6" in HPG Talk.odp (series navy/orange/yellow,
# markers square/diamond/arrow-down in dataset order).
BATCH_SIZES = (32, 64, 96, 128, 160, 192, 224, 256)
DATASETS = ("Mip-NeRF 360", "Tanks & Temples", "Deep Blending")
VALUES = (
    (10.07, 13.13, 13.97, 14.61, 15.61, 15.78, 15.53, 15.62),
    (9.58, 12.33, 13.18, 13.80, 14.80, 15.00, 14.81, 14.96),
    (10.08, 13.09, 13.81, 14.34, 15.31, 15.22, 14.96, 15.05),
)
SERIES_COLORS = (CHART_NAVY, CHART_ORANGE, CHART_YELLOW)

PLOT_WIDTH = 9.0
PLOT_HEIGHT = 3.2
PLOT_SHIFT = (-4.5, -1.6, 0)


def _tick_text(tick: float) -> str:
    """Format a y-axis tick without a trailing ``.0``."""
    return str(int(tick)) if tick == int(tick) else str(tick)


def _marker(
    kind: int, point: tuple[float, float, float], color: m.ManimColor
) -> m.Mobject:
    """Build one dataset marker at *point*: square, diamond, down-arrow."""
    if kind == 0:
        return Square(
            side_length=0.18, fill_opacity=1, stroke_width=0, color=color
        ).move_to(point)
    if kind == 1:
        return (
            Square(side_length=0.18, fill_opacity=1, stroke_width=0, color=color)
            .rotate(45 * m.DEGREES)
            .move_to(point)
        )
    # Down-pointing triangle, matching the reference arrow-down marker.
    return Polygon(
        *[
            (point[0] - 0.11, point[1] + 0.09, 0),
            (point[0] + 0.11, point[1] + 0.09, 0),
            (point[0], point[1] - 0.11, 0),
        ],
        fill_opacity=1,
        stroke_width=0,
        color=color,
    )


def build_line_chart(
    y_min: float,
    y_max: float,
    y_ticks: tuple[float, ...],
    clip_below: float | None = None,
) -> tuple[VGroup, VGroup, VGroup, VGroup]:
    """Build the batch chart at one y-scale.

    :param y_min: bottom of the y-axis.
    :param y_max: top of the y-axis.
    :param y_ticks: tick values to draw, in ascending order.
    :param clip_below: when given, drop points below this value and
        start each series at its first kept point.
    :return: ``(axes, labels, series, legend)`` groups, positioned at
        the origin before the caller shifts them.
    """

    def to_xy(batch: int, value: float) -> tuple[float, float, float]:
        x = (batch - BATCH_SIZES[0]) / (BATCH_SIZES[-1] - BATCH_SIZES[0]) * PLOT_WIDTH
        y = (value - y_min) / (y_max - y_min) * PLOT_HEIGHT
        return (x, y, 0)

    gridlines = VGroup()
    tick_labels = VGroup()
    for tick in y_ticks:
        y = (tick - y_min) / (y_max - y_min) * PLOT_HEIGHT
        if tick != y_min:
            gridlines.add(
                Line(
                    start=(0, y, 0),
                    end=(PLOT_WIDTH, y, 0),
                    color=CHART_GREY,
                    stroke_width=1,
                    stroke_opacity=0.4,
                )
            )
        tick_labels.add(
            Text(_tick_text(tick), font_size=24, color=INK).move_to(
                (-0.2, y, 0), aligned_edge=RIGHT
            )
        )

    x_labels = VGroup()
    x_ticks = VGroup()
    for batch in BATCH_SIZES:
        x = (batch - BATCH_SIZES[0]) / (BATCH_SIZES[-1] - BATCH_SIZES[0]) * PLOT_WIDTH
        x_ticks.add(
            Line(
                start=(x, 0, 0),
                end=(x, -0.1, 0),
                color=CHART_AXIS_GREY,
                stroke_width=1.5,
            )
        )
        x_labels.add(Text(str(batch), font_size=20, color=INK).move_to((x, -0.35, 0)))

    axis_lines = VGroup(
        Line(
            start=(0, 0, 0),
            end=(0, PLOT_HEIGHT, 0),
            color=CHART_AXIS_GREY,
            stroke_width=1.5,
        ),
        Line(
            start=(0, 0, 0),
            end=(PLOT_WIDTH, 0, 0),
            color=CHART_AXIS_GREY,
            stroke_width=1.5,
        ),
    )
    axes = VGroup(axis_lines, gridlines, x_ticks)

    y_label = (
        Text(
            "% improvement over Faster-GS (higher is better)",
            font_size=20,
            color=INK,
        )
        .rotate(90 * m.DEGREES)
        .move_to((-1.45, PLOT_HEIGHT / 2, 0))
    )
    x_label = Text(
        "Number of splats processed per batch", font_size=24, color=INK
    ).move_to((PLOT_WIDTH / 2, -0.85, 0))
    labels = VGroup(tick_labels, x_labels, y_label, x_label)

    series = VGroup()
    for kind, (dataset, values, color) in enumerate(
        zip(DATASETS, VALUES, SERIES_COLORS, strict=True)
    ):
        points = [
            to_xy(batch, value)
            for batch, value in zip(BATCH_SIZES, values, strict=True)
            if clip_below is None or value >= clip_below
        ]
        line = m.VMobject()
        line.set_points_as_corners(points)
        line.set_stroke(color=color, width=4)
        markers = VGroup(*(_marker(kind, point, color) for point in points))
        series.add(VGroup(line, markers))

    legend_items = VGroup()
    for dataset, color in zip(DATASETS, SERIES_COLORS, strict=True):
        legend_items.add(
            VGroup(
                Line(
                    start=(-0.35, 0, 0),
                    end=(0.35, 0, 0),
                    color=color,
                    stroke_width=4,
                ),
                Text(dataset, font_size=26, color=INK),
            ).arrange(RIGHT, buff=0.25)
        )
    legend = VGroup(
        VGroup(*legend_items[:2]).arrange(RIGHT, buff=1.0),
        legend_items[2],
    ).arrange(DOWN, buff=0.25)
    legend.move_to((PLOT_WIDTH / 2, -1.45, 0))

    return axes, labels, series, legend


class batch(Slide):
    """Present the batch-size chart, then zoom into the plateau."""

    def construct(self) -> None:
        """Draw slide 21, transform to the zoomed slide 22 on one click."""
        self.camera.background_color = PAPER

        title = Text(
            "% improved frame time over Faster-GS", font_size=44, color=INK
        ).to_edge(UP, buff=0.5)
        number_21 = Text("21", font_size=28, color=INK).to_corner(
            DOWN + RIGHT, buff=0.35
        )

        chart = build_line_chart(0, 18, (0, 3, 6, 9, 12, 15, 18))
        for part in chart:
            part.shift(PLOT_SHIFT)
        axes, labels, series, legend = chart

        self.play(Write(title), Write(number_21))
        self.play(FadeIn(axes))
        self.play(Write(labels), FadeIn(legend))
        for group in series:
            self.play(Create(group[0]), FadeIn(group[1]))
        self.wait()
        self.next_slide()

        # Slide 22: same data, zoomed y-axis. Transform corresponding
        # groups together so line geometry and labels move as a unit.
        number_22 = Text("22", font_size=28, color=INK).to_corner(
            DOWN + RIGHT, buff=0.35
        )
        zoomed = build_line_chart(14, 16, (14, 14.5, 15, 15.5, 16), clip_below=14)
        for part in zoomed:
            part.shift(PLOT_SHIFT)
        zoom_axes, zoom_labels, zoom_series, zoom_legend = zoomed

        self.play(
            Transform(number_21, number_22),
            ReplacementTransform(axes, zoom_axes),
            ReplacementTransform(labels, zoom_labels),
            ReplacementTransform(series, zoom_series),
            ReplacementTransform(legend, zoom_legend),
        )
        self.wait()
        self.next_slide(auto_next=True)

        # Full-frame white card, slightly oversized so the frame-edge
        # rasterization seam stays hidden; auto-advances into the next
        # contribution checklist.
        white_card = Rectangle(
            width=config.frame_width + 0.1,
            height=config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(
            VGroup(title, number_21, axes, labels, series, legend),
            white_card,
            direction=LEFT,
        )
