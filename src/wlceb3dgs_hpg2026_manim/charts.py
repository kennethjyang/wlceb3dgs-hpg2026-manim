"""Shared grouped-bar chart builder for the HPG 2026 presentation.

``motivation`` and ``flops`` share this builder: one dataset per category,
one bar per series inside each category group. The chart is split into
separately animatable sub-groups - axes/gridlines, labels, bars and the
legend - mirroring the phase order used by ``results.build_bar_chart``.
The results builder is intentionally left unchanged (design D1).
"""

from __future__ import annotations

from typing import NamedTuple

import manim as m
from manim import (
    RIGHT,
    UP,
    Line,
    Rectangle,
    Text,
    VGroup,
)

from wlceb3dgs_hpg2026_manim.reference_colors import (
    CHART_AXIS_GREY,
    CHART_GREY,
    INK,
)


class GroupedChart(NamedTuple):
    """One grouped-bar chart split into the sub-groups animated per phase."""

    axes: VGroup
    """Axis lines, gridlines, tick marks, and x-ticks."""

    labels: VGroup
    """Y-tick labels, category labels, axis labels, and the subtitle."""

    bars: VGroup
    """All bars, grouped per category in series order."""

    legend: VGroup
    """Series swatches and labels, drawn in the final phase."""


def build_grouped_bar_chart(
    *,
    datasets: tuple[str, ...],
    series: tuple[str, ...],
    values: tuple[tuple[float, ...], ...],
    y_ticks: tuple[float, ...],
    series_colors: tuple[m.ManimColor, ...],
    y_label: str,
    subtitle: str = "",
    plot_width: float = 11.0,
    plot_height: float = 4.6,
    bar_width: float = 0.85,
    group_gap: float = 1.4,
) -> GroupedChart:
    """Build one grouped-bar chart as separately animatable sub-groups.

    The plot area's bottom-left corner sits at the origin: the x-axis runs
    along +x, the y-axis along +y, bars grow up from the x-axis and the
    category labels sit below it. Colors come from the shared reference
    palette only.

    :param datasets: category labels, in left-to-right order.
    :param series: series labels, in legend order.
    :param values: ``values[dataset][series]`` bar heights.
    :param y_ticks: y-axis tick values, starting at 0.
    :param series_colors: fill color per series.
    :param y_label: text for the rotated y-axis label.
    :param subtitle: chart subtitle centered above the plot, or empty.
    :param plot_width: plot width in manim units.
    :param plot_height: plot height in manim units.
    :param bar_width: width of one bar.
    :param group_gap: gap between adjacent dataset groups.
    :return: the chart split into axes, labels, bars and legend.
    """
    scale = plot_height / y_ticks[-1]
    group_width = len(series) * bar_width + (len(series) - 1) * 0.12
    pitch = group_width + group_gap
    total_width = len(datasets) * group_width + (len(datasets) - 1) * group_gap
    origin_x = (plot_width - total_width) / 2

    gridlines = VGroup()
    tick_labels = VGroup()
    for tick in y_ticks:
        y = tick * scale
        if tick:
            gridlines.add(
                Line(
                    start=(0, y, 0),
                    end=(plot_width, y, 0),
                    color=CHART_GREY,
                    stroke_width=1,
                    stroke_opacity=0.4,
                )
            )
        tick_labels.add(
            Text(f"{tick:,}", font_size=24, color=INK).move_to(
                (-0.2, y, 0), aligned_edge=RIGHT
            )
        )

    category_labels = VGroup()
    x_ticks = VGroup()
    for i, dataset in enumerate(datasets):
        center = origin_x + i * pitch + group_width / 2
        category_labels.add(
            Text(dataset, font_size=24, color=INK).move_to(
                (center, -0.35, 0), aligned_edge=UP
            )
        )
        x_ticks.add(
            Line(
                start=(center, 0, 0),
                end=(center, -0.1, 0),
                color=CHART_AXIS_GREY,
                stroke_width=1.5,
            )
        )

    axis_lines = VGroup(
        Line(
            start=(0, 0, 0),
            end=(0, plot_height, 0),
            color=CHART_AXIS_GREY,
            stroke_width=1.5,
        ),
        Line(
            start=(0, 0, 0),
            end=(plot_width, 0, 0),
            color=CHART_AXIS_GREY,
            stroke_width=1.5,
        ),
    )
    y_axis_label = (
        Text(y_label, font_size=28, color=INK)
        .rotate(90 * m.DEGREES)
        .move_to((-1.25, plot_height / 2, 0))
    )
    labels_parts: list[m.Mobject] = [tick_labels, category_labels, y_axis_label]
    if subtitle:
        labels_parts.append(
            Text(subtitle, font_size=30, color=INK).move_to(
                (plot_width / 2, plot_height + 0.55, 0)
            )
        )
    axes = VGroup(axis_lines, gridlines, x_ticks)
    labels = VGroup(*labels_parts)

    bars = VGroup()
    for i, dataset_values in enumerate(values):
        group = VGroup()
        for j, value in enumerate(dataset_values):
            center = origin_x + i * pitch + j * (bar_width + 0.12) + bar_width / 2
            group.add(
                Rectangle(
                    width=bar_width,
                    height=value * scale,
                    fill_opacity=1,
                    stroke_width=0,
                    color=series_colors[j],
                ).move_to((center, value * scale / 2, 0))
            )
        bars.add(group)

    legend_items = VGroup()
    for name, color in zip(series, series_colors, strict=True):
        swatch = Rectangle(
            width=0.55,
            height=0.32,
            fill_opacity=1,
            stroke_width=0,
            color=color,
        )
        legend_items.add(
            VGroup(swatch, Text(name, font_size=26, color=INK)).arrange(RIGHT, buff=0.2)
        )
    legend = legend_items.arrange(RIGHT, buff=0.8).move_to((plot_width / 2, -1.05, 0))

    return GroupedChart(axes, labels, bars, legend)
