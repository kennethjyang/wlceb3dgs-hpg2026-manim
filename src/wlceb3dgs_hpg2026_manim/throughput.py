"""Peak-throughput slides for the HPG 2026 presentation.

Slides 11 and 12 rebuild reference pages 14–16. The equation and its
annotations remain on screen while the presenter moves from the profiling
explanation to the two blend-kernel stages.
"""

from __future__ import annotations

from pathlib import Path

import typst
from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    Create,
    FadeIn,
    FadeOut,
    ImageMobject,
    Rectangle,
    ReplacementTransform,
    SVGMobject,
    Text,
    Transform,
    VGroup,
    Write,
    config,
)
from manim_slides import Slide

from wlceb3dgs_hpg2026_manim.blend import (
    ARROW_STROKE_WIDTH,
    ASSETS_DIR,
    CAPTION_FONT,
    TEXT_LINE_SPACING,
    _build_cylinder,
    _build_square,
)
from wlceb3dgs_hpg2026_manim.reference_colors import (
    AGENDA_BLUE,
    DIAGRAM_BLUE,
    INK,
    PAPER,
)

EQUATION_TYPST = b"""#set page(width: auto, height: auto, margin: 0pt)
#set text(size: 18pt)
$ "Duration" = frac("Memory load (TB)", "Memory throughput (TB/s)") + frac("Floating point operations", "FLOPS (TFLOPS)") $
"""

TITLE = "Peak theoretical throughput"
STAGE_ONE = "Stage 1:\n16 x 16 threads\ncollaboratively fetch\n256 splats from DRAM"
STAGE_TWO = "Stage 2:\nEach thread\nrenders 1 pixel\nusing the fetched splats"
RENDERED_SQUARE_SIDE = 0.94


def _build_equation() -> SVGMobject:
    """Compile the duration equation with Typst and import its vector artwork.

    :return: the equation as a Manim SVG mobject.
    """
    output = Path(config.media_dir) / "texts" / "throughput-duration.svg"
    output.parent.mkdir(parents=True, exist_ok=True)
    typst.compile(EQUATION_TYPST, output=output, format="svg")
    return SVGMobject(output, width=12, color=INK)


def _slide_number(value: int) -> Text:
    """Build a bottom-right presentation slide number."""
    number = Text(str(value), font_size=28, color=INK)
    number.to_corner(DOWN + RIGHT, buff=0.35)
    return number


def _caption(text: str, center: tuple[float, float]) -> Text:
    """Build a stage caption with a bold stage heading."""
    heading = text.splitlines()[0]
    return Text(
        text,
        font_size=CAPTION_FONT,
        color=INK,
        t2w={heading: BOLD},
        line_spacing=TEXT_LINE_SPACING,
    ).move_to((*center, 0))


def _annotation_arrow(
    start: tuple[float, float, float], end: tuple[float, float, float]
) -> Arrow:
    """Build one blue annotation arrow."""
    return Arrow(
        start=start,
        end=end,
        buff=0,
        color=AGENDA_BLUE,
        stroke_width=ARROW_STROKE_WIDTH,
    )


class throughput(Slide):
    """Present the throughput equation and its two processing stages."""

    def construct(self) -> None:
        """Build slide 11, then transform it into slide 12 on one click."""
        self.camera.background_color = PAPER

        title = Text(TITLE, font_size=44, color=INK).move_to((0, 2.95, 0))
        number_11 = _slide_number(11)
        equation = _build_equation().move_to((0.5, 0.3, 0))

        self.play(Write(title), Write(number_11))
        self.play(Write(equation))

        memory_x = equation.get_left()[0] + 4.25
        flops_x = equation.get_right()[0] - 2.25
        profiling = Text("Counting / Profiling", font_size=32, color=INK).move_to(
            (0.5, 2.0, 0)
        )
        spec_sheets = Text("Spec sheets", font_size=32, color=INK).move_to(
            (0.5, -1.5, 0)
        )
        profiling_origin = (0.5, profiling.get_bottom()[1] - 0.12, 0)
        spec_origin = (0.5, spec_sheets.get_top()[1] + 0.12, 0)
        memory_arrow = _annotation_arrow(
            profiling_origin, (memory_x, equation.get_top()[1] + 0.2, 0)
        )
        flops_arrow = _annotation_arrow(
            profiling_origin, (flops_x, equation.get_top()[1] + 0.2, 0)
        )
        memory_spec_arrow = _annotation_arrow(
            spec_origin, (memory_x, equation.get_bottom()[1] - 0.2, 0)
        )
        flops_spec_arrow = _annotation_arrow(
            spec_origin, (flops_x, equation.get_bottom()[1] - 0.2, 0)
        )
        self.play(
            Create(memory_arrow),
            Create(flops_arrow),
            Write(profiling),
        )
        self.play(
            Create(memory_spec_arrow),
            Create(flops_spec_arrow),
            Write(spec_sheets),
        )
        self.wait()

        self.next_slide()
        number_12 = _slide_number(12)
        profiling_target = _caption(STAGE_ONE, (-1.2, -2.15))
        spec_target = _caption(STAGE_TWO, (3.0, -2.15))
        memory_stage_arrow = _annotation_arrow((-1.0, -1.15, 0), (-1.0, 0.15, 0))
        flops_stage_arrow = _annotation_arrow((3.1, -1.15, 0), (3.1, 0.15, 0))
        self.play(
            FadeOut(profiling),
            FadeOut(spec_sheets),
            run_time=0.5,
        )
        self.play(
            equation.animate.move_to((0, 0.65, 0)),
            ReplacementTransform(
                VGroup(memory_arrow, memory_spec_arrow),
                VGroup(memory_stage_arrow),
            ),
            ReplacementTransform(
                VGroup(flops_arrow, flops_spec_arrow), VGroup(flops_stage_arrow)
            ),
            Transform(number_11, number_12),
        )
        self.play(Write(profiling_target), Write(spec_target))

        shared = _build_cylinder(
            "Thread Block\nShared Memory",
            (-4.85, -0.70),
            (3.5, 1.5),
            DIAGRAM_BLUE,
            INK,
            PAPER,
            22,
        )
        dram = _build_cylinder(
            "GPU DRAM",
            (-4.85, -2.90),
            (3.5, 1.1),
            DIAGRAM_BLUE,
            INK,
            PAPER,
            28,
        )
        dram_arrow = Arrow(
            start=dram.get_top() + UP * 0.1,
            end=shared.get_bottom() + DOWN * 0.1,
            buff=0,
            color=INK,
            stroke_width=ARROW_STROKE_WIDTH,
        )
        region = ImageMobject(str(ASSETS_DIR / "blend_region.png"))
        region.height = RENDERED_SQUARE_SIDE - 0.08
        region.move_to((5.4, -1.83, 0))
        rendered_square = _build_square((5.4, -1.83, 0), RENDERED_SQUARE_SIDE)
        self.play(
            FadeIn(shared[:-1]),
            FadeIn(dram[:-1]),
            Create(dram_arrow),
            Write(shared[-1]),
            Write(dram[-1]),
            FadeIn(region),
            Create(rendered_square),
        )
        self.wait()
        self.wait()
        self.next_slide(auto_next=True)

        # Hand off to the motivation show on the same blank white frame:
        # wipe to a full-frame paper card and auto-advance, so the cut
        # into the chart is hidden.
        blank_card = Rectangle(
            width=config.frame_width + 0.1,
            height=config.frame_height + 0.1,
            fill_color=PAPER,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(self.mobjects, blank_card, direction=LEFT)
