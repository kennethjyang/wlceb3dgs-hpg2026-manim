"""Opening slides for the HPG 2026 presentation."""

from __future__ import annotations

from pathlib import Path

from manim import (
    BOLD,
    DOWN,
    ITALIC,
    LEFT,
    RIGHT,
    UP,
    Group,
    ImageMobject,
    Rectangle,
    Text,
    VGroup,
    config,
)
from manim_slides import Slide

from wlceb3dgs_hpg2026_manim.reference_colors import INK, PAPER

REPO_ROOT = Path(__file__).resolve().parents[2]
ASSETS_DIR = REPO_ROOT / "assets"


class intro(Slide):
    """Present the title slide, its three-line follow-up, and a black transition."""

    flush_cache = True

    def construct(self) -> None:
        """Build the opening slides and the black transition, wiping between them."""
        self.camera.background_color = PAPER

        title = VGroup(
            Text("Warp-Level Culling for Efficient Blending", font_size=38, color=INK),
            Text("in 3D Gaussian Splatting", font_size=38, color=INK),
        ).arrange(DOWN, buff=0.4)
        authors = Text(
            "Kenneth J. Yang¹, George Drettakis²,³, Gilbert Bernstein¹",
            font_size=24,
            color=INK,
            t2w={"Kenneth J. Yang": BOLD},
        )
        affiliations = Text(
            "University of Washington¹, Inria², Université Côte d’Azur³",
            font_size=22,
            color=INK,
        )
        authors_affiliations = VGroup(authors, affiliations).arrange(DOWN, buff=0.3)
        title_text = VGroup(title, authors_affiliations).arrange(DOWN, buff=1.0)
        title_text.move_to(UP * 0.1)

        logos = Group(
            *(
                ImageMobject(str(ASSETS_DIR / filename))
                for filename in (
                    "hpg.png",
                    "uw.png",
                    "inria.png",
                    "universite-cote-dazur.png",
                )
            )
        )
        for logo in logos:
            logo.height = 0.65
        logos.arrange(RIGHT, buff=0.4).scale_to_fit_width(11)
        logos.to_edge(DOWN, buff=0.35)
        title_group = Group(title_text, logos)

        second_lines = VGroup(
            Text("3DGS is important", font_size=44, color=INK),
            Text("We made rendering faster", font_size=36, weight=BOLD, color=INK),
            Text("Without changing the output.", font_size=36, slant=ITALIC, color=INK),
        ).arrange(DOWN, buff=0.55)
        second_lines.move_to(UP * 0.5)
        slide_number = Text("2", font_size=28, color=INK).to_corner(
            DOWN + RIGHT, buff=0.35
        )
        second_group = VGroup(second_lines, slide_number)

        # manim-slides drops slide boundaries with no animations, so hold
        # briefly to make the static title slide a real first slide.
        self.add(title_group)
        self.wait()
        self.next_slide()
        self.wipe(title_group, second_group, direction=LEFT)
        # auto_next on the black slide: when its video ends the player
        # hard-cuts to the agenda automatically, so the agenda text draws
        # in without a key press.
        self.next_slide(auto_next=True)
        # Full-frame black rectangle, slightly oversized so the frame-edge
        # rasterization seam stays hidden. Wiping it in keeps the final
        # frame fully black (design D1).
        black_slide = Rectangle(
            width=config.frame_width + 0.1,
            height=config.frame_height + 0.1,
            fill_color=INK,
            fill_opacity=1,
            stroke_width=0,
        )
        self.wipe(second_group, black_slide, direction=LEFT)
