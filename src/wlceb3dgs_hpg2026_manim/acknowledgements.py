"""Acknowledgements (final slide) for the HPG 2026 presentation.

Reference slide 35 (display slide 26): names, funding note, and the
two intentionally blank labels, with the source-extracted QR images
in their reference positions. No destination is invented for the
blank fields, and the final slide holds without a closing transition.
"""

from __future__ import annotations

from pathlib import Path

import manim as m
from manim import DOWN, RIGHT, Text, VGroup
from manim_slides import Slide

from wlceb3dgs_hpg2026_manim.reference_colors import INK, PAPER

_ASSETS = Path(__file__).resolve().parents[2] / "assets"

# Page is 28 x 15.75 cm mapped onto the 14.22 x 8 manim frame.
_CM = 14.22 / 28.0


def _cmx(x: float) -> float:
    """Convert an ODP x coordinate (cm, page origin) to manim x."""
    return (x - 14.0) * _CM


def _cmy(y: float) -> float:
    """Convert an ODP y coordinate (cm, page origin) to manim y."""
    return (7.875 - y) * _CM


class acknowledgements(Slide):
    """Present the final acknowledgements slide and hold it."""

    def construct(self) -> None:
        """Fade in the acknowledgements, QR images, and slide number."""
        self.camera.background_color = PAPER

        title = Text("Acknowledgements", font_size=48, color=INK).to_edge(
            m.UP, buff=0.5
        )
        body = VGroup(
            Text("Professor Gilbert Bernstein", font_size=32, color=INK),
            Text("Dr. George Drettakis", font_size=32, color=INK),
            Text(
                "Is funded by the European Union, European Research Council",
                font_size=32,
                color=INK,
            ),
            Text("(ERC) Advanced Grant NERPHYS", font_size=32, color=INK),
        ).arrange(DOWN, buff=0.35, aligned_edge=m.LEFT)
        body.move_to((_cmx(1.4), _cmy(3.685), 0), aligned_edge=m.LEFT + m.UP)

        labels = VGroup(
            Text("Project source code and contact:", font_size=24, color=INK),
            Text("Conference info:", font_size=28, color=INK),
        ).arrange(DOWN, buff=0.35, aligned_edge=m.LEFT)
        labels.move_to((-6.5, -1.2, 0), aligned_edge=m.LEFT + m.UP)
        # Larger source QR beside the source/contact area, smaller
        # HPG-logo QR near the conference area (ODP frame geometry).
        source_qr = m.ImageMobject(str(_ASSETS / "acknowledgements-qr-source.png"))
        source_qr.width = 6.45 * _CM
        source_qr.height = 6.45 * _CM
        source_qr.move_to((_cmx(19.385 + 6.45 / 2), _cmy(8.12 + 6.45 / 2), 0))

        hpg_qr = m.ImageMobject(str(_ASSETS / "acknowledgements-qr-hpg.png"))
        hpg_qr.width = 4.445 * _CM
        hpg_qr.height = 4.445 * _CM
        hpg_qr.move_to((_cmx(11.43 + 4.445 / 2), _cmy(10.36 + 4.445 / 2), 0))

        number = Text("26", font_size=28, color=INK).to_corner(DOWN + RIGHT, buff=0.35)

        self.play(m.FadeIn(title))
        self.play(m.FadeIn(body), m.FadeIn(labels))
        self.play(m.FadeIn(source_qr), m.FadeIn(hpg_qr), m.FadeIn(number))
        self.wait(1.5)
