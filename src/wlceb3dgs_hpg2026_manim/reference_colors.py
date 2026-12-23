"""Shared reference palette for the HPG 2026 presentation.

Every hex here is extracted from the reference deck ``HPG Talk.odp``
(styles, shapes, and embedded chart objects) or, where the ODP carries
no explicit color, from the vector fill/stroke operators of the
rendered ``HPG Talk.pdf``. No value comes from a terminal color theme.
Scene modules import only these role-named constants; no scene module
contains a hex literal.
"""

from __future__ import annotations

from manim import ManimColor

INK = ManimColor("#000000")
"""Black: text on light slides and closing black cards (ODP text runs)."""

PAPER = ManimColor("#ffffff")
"""White: background of light slides and text on dark slides (ODP)."""

REJECTION_RED = ManimColor("#c9211e")
"""Slide-13 rejection overlay box, text, and arrows (ODP gr43/gr44)."""

AGENDA_BLUE = ManimColor("#729fcf")
"""Agenda block-arrow fill; slide-4/7 arrow style (ODP ``standard``)."""

CHART_NAVY = ManimColor("#004586")
"""Baseline series fill in the embedded results charts (Object 8/9 ch8)."""

CHART_GREEN = ManimColor("#00a933")
"""Ours series fill in the embedded results charts (Object 8/9 ch10)."""

CHART_ORANGE = ManimColor("#ff420e")
"""Second series in the embedded throughput charts (Object 4/10)."""

CHART_YELLOW = ManimColor("#ffd320")
"""Third series in the embedded throughput charts (Object 10/6)."""

CHART_GREY = ManimColor("#cccccc")
"""Gridline fill in the embedded charts (Object 8/9 ch12)."""

CHART_GREY_LIGHT = ManimColor("#e6e6e6")
"""Plot-area fill in the embedded charts (Object 8/9 ch11)."""

CHART_AXIS_GREY = ManimColor("#b3b3b3")
"""Axis and gridline stroke in the embedded charts (Object 8/9)."""

DIAGRAM_YELLOW = ManimColor("#ff8000")
"""Slide-9 selection/funnel/inscribed/right squares (ODP gr21/gr28)."""

DIAGRAM_BLUE = ManimColor("#729fcf")
"""Blue splat ovals (PDF page 9 fill operator 0.447, 0.624, 0.812)."""

DIAGRAM_GREEN = ManimColor("#81aca6")
"""Green splat ovals and cylinder fills (PDF page 9 / ODP gr23)."""

PIPELINE_FILL = ManimColor("#729fcf")
"""Slide-8 pipeline bar fill for all four stages (ODP ``standard``)."""

PIPELINE_STROKE = ManimColor("#3465a4")
"""Slide-8 pipeline bar stroke for all four stages (ODP ``standard``)."""

PIPELINE_BLEND_FILL = ManimColor("#ff420e")
"""Blend-stage highlight: the reference chart orange, distinct from the
blue pipeline rungs (the reference bar itself uses one fill for all
stages, so the accent is taken from the reference chart palette)."""

PIPELINE_BLEND_STROKE = ManimColor("#ff420e")
"""Blend-stage highlight stroke, matching its fill."""

PIPELINE_CAPTION_FILL = ManimColor("#b4c7dc")
"""Slide-8 caption arrow fill (ODP gr19)."""

FASTER_GS_STEEL_BLUE = ManimColor("#2a6099")
"""Faster-GS series fill in the embedded FLOP chart (Object 7 ch9)."""

SHARED_MEMORY_GREEN = ManimColor("#127622")
"""Bounding-box/padding addition cells on reference slide 32 (ODP gr92–gr94)."""

REJECTION_GREEN = ManimColor("#127622")
"""Slide-26 rejection box and arrows (ODP gr78/gr79)."""
