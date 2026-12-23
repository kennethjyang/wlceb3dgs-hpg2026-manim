"""Shared-memory stack diagram for the HPG 2026 presentation.

Reference slide 32 (display slide 24): six vector stacks comparing the
original shared-memory layouts against the optimized ones. Geometry,
cell counts, and colors come from the ODP source; the two off-slide
presenter-note sentences are deliberately excluded.
"""

from __future__ import annotations

import manim as m
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    FadeIn,
    LaggedStart,
    RoundedRectangle,
    Text,
    VGroup,
)
from manim_slides import Slide

from wlceb3dgs_hpg2026_manim.reference_colors import (
    INK,
    PAPER,
    PIPELINE_STROKE,
    REJECTION_RED,
    SHARED_MEMORY_GREEN,
)

# Page is 28 x 15.75 cm mapped onto the 14.22 x 8 manim frame.
_CM = 14.22 / 28.0


def _cmx(x: float) -> float:
    """Convert an ODP x coordinate (cm, page origin) to manim x."""
    return (x - 14.0) * _CM


def _cmy(y: float) -> float:
    """Convert an ODP y coordinate (cm, page origin) to manim y."""
    return (7.875 - y) * _CM


CELL_W = 1.482 * _CM
CELL_H = 1.386 * _CM
STACK_XS = (2.134, 5.716, 9.297, 14.827, 19.31, 23.793)
STACK_TOP_Y = 5.618  # cm; first cell top


def _dashed_outline(
    center: tuple[float, float, float],
    width: float,
    height: float,
    stroke: m.ManimColor,
) -> VGroup:
    """Dashed rectangle outline from dash segments (Manim has no dash API)."""
    cx, cy = center[0], center[1]
    dash, gap = 0.14, 0.10

    def segments(
        start: tuple[float, float, float],
        direction: tuple[float, float, float],
        length: float,
    ) -> list[m.Line]:
        out = []
        dist = 0.0
        while dist < length:
            end = (
                start[0] + direction[0] * min(dash, length - dist),
                start[1] + direction[1] * min(dash, length - dist),
                0,
            )
            out.append(m.Line(start=start, end=end, color=stroke, stroke_width=2.5))
            start = (
                start[0] + direction[0] * (dash + gap),
                start[1] + direction[1] * (dash + gap),
                0,
            )
            dist += dash + gap
        return out

    return VGroup(
        *segments((cx - width / 2, cy + height / 2, 0), (1.0, 0.0, 0.0), width),
        *segments((cx + width / 2, cy + height / 2, 0), (0.0, -1.0, 0.0), height),
        *segments((cx + width / 2, cy - height / 2, 0), (-1.0, 0.0, 0.0), width),
        *segments((cx - width / 2, cy - height / 2, 0), (0.0, 1.0, 0.0), height),
    )


def _cell(
    x_cm: float,
    y_cm: float,
    height_cm: float,
    *,
    stroke: m.ManimColor,
    dashed: bool = False,
) -> VGroup:
    """Build one stack cell from ODP geometry."""
    center = (_cmx(x_cm + 0.741), _cmy(y_cm + height_cm / 2), 0)
    width, height = CELL_W, height_cm * _CM
    if dashed:
        fill = m.Rectangle(
            width=width,
            height=height,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        ).move_to(center)
        return VGroup(fill, _dashed_outline(center, width, height, stroke))
    cell = RoundedRectangle(
        corner_radius=0.12 * _CM,
        width=width,
        height=height,
        fill_color=PAPER,
        fill_opacity=1,
        stroke_color=stroke,
        stroke_width=2.5,
    )
    cell.move_to(center)
    return VGroup(cell)


def _make_stack(
    x_cm: float,
    count: int,
    *,
    dashed_last: bool = False,
    half_cells_from: int | None = None,
) -> VGroup:
    """Build a stack of `count` logical rows at the given ODP x.

    Rows from `half_cells_from` on are drawn as two half-height green
    cells (the bounding-box/padding splits in the ODP).
    """
    cells: list[RoundedRectangle] = []
    y = STACK_TOP_Y
    for i in range(count):
        if half_cells_from is not None and i >= half_cells_from:
            cells.append(_cell(x_cm, y, 0.693, stroke=SHARED_MEMORY_GREEN))
            cells.append(_cell(x_cm, y + 0.693, 0.693, stroke=SHARED_MEMORY_GREEN))
            y += 1.386
        else:
            cells.append(
                _cell(
                    x_cm,
                    y,
                    1.386,
                    stroke=PIPELINE_STROKE,
                    dashed=dashed_last and i == count - 1,
                )
            )
            y += 1.386
    return VGroup(*cells)


def _label(
    text: str,
    x_cm: float,
    y_cm: float,
    *,
    font_size: int = 30,
    color: m.ManimColor = INK,
) -> Text:
    """Place a label with its top-left at ODP frame geometry."""
    label = Text(text, font_size=font_size, color=color)
    label.move_to((_cmx(x_cm), _cmy(y_cm), 0), aligned_edge=LEFT + UP)
    return label


class shared_memory(Slide):
    """Draw slide 24: original stacks, arrow, then optimized stacks."""

    def construct(self) -> None:
        """Animate the before/after stack diagram, then wipe to white."""
        self.camera.background_color = PAPER

        title = Text(
            "Optimized shared-memory structures", font_size=44, color=INK
        ).to_edge(UP, buff=0.5)
        number = Text("24", font_size=28, color=INK).to_corner(DOWN + RIGHT, buff=0.35)
        self.play(FadeIn(title), FadeIn(number))

        # Original stacks (left): four, two, three cells.
        originals = [
            _make_stack(STACK_XS[0], 4),
            _make_stack(STACK_XS[1], 2),
            _make_stack(STACK_XS[2], 3),
        ]
        original_top = VGroup(
            _label("128-bit", 1.277, 3.31),
            _label("4D float", 1.277, 4.1),
            _label("64-bit", 4.823, 3.31),
            _label("2D float", 4.823, 4.1),
            _label("96-bit", 8.44, 3.31, color=REJECTION_RED),
            _label("3D float", 8.44, 4.1, color=REJECTION_RED),
        )
        original_bottom = VGroup(
            _label("Conic +", 1.288, 11.544),
            _label("Opacity", 1.288, 12.3),
            _label("Position", 4.823, 11.544),
            _label("Color", 8.847, 11.544),
        )
        self.play(
            LaggedStart(
                *[FadeIn(group, shift=DOWN * 0.2) for group in originals],
                lag_ratio=0.4,
            )
        )
        self.play(FadeIn(original_top), FadeIn(original_bottom))

        # Transformation arrow between the two groups.
        arrow = Arrow(
            start=(_cmx(11.53), _cmy(7.87), 0),
            end=(_cmx(13.999), _cmy(7.87), 0),
            color=PIPELINE_STROKE,
            stroke_width=4,
            buff=0.0,
        )
        self.play(FadeIn(arrow))

        # Optimized stacks (right): four cells each; the middle stack
        # splits its last two rows in half, the last stack's final
        # cell is dashed.
        optimized = [
            _make_stack(STACK_XS[3], 4),
            _make_stack(STACK_XS[4], 4, half_cells_from=2),
            _make_stack(STACK_XS[5], 4, dashed_last=True),
        ]
        optimized_top = VGroup(
            _label("128-bit", 13.97, 3.31),
            _label("4D float", 13.97, 4.1),
            _label("128-bit", 18.453, 3.31),
            _label("4D float", 18.453, 4.1),
            _label("128-bit", 22.936, 3.31),
            _label("4D float", 22.936, 4.1),
        )
        optimized_bottom = VGroup(
            _label("Conic +", 13.981, 11.544),
            _label("Opacity", 13.981, 12.3),
            _label("Position +", 17.511, 11.544),
            _label("Bounding Box", 17.511, 12.3, font_size=26),
            _label("Color +", 23.15, 11.544),
            _label("Padding", 23.15, 12.3),
        )
        self.play(
            LaggedStart(
                *[FadeIn(group, shift=DOWN * 0.2) for group in optimized],
                lag_ratio=0.4,
            )
        )
        self.play(FadeIn(optimized_top), FadeIn(optimized_bottom))

        self.wait(1.5)

        white_card = m.Rectangle(
            width=m.config.frame_width + 0.1,
            height=m.config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(
            VGroup(
                title,
                number,
                *originals,
                original_top,
                original_bottom,
                arrow,
                *optimized,
                optimized_top,
                optimized_bottom,
            ),
            white_card,
            direction=LEFT,
        )
        self.next_slide(auto_next=True)
