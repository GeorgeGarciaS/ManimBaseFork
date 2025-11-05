# Auto-generated file for ShowAbstractionArrows from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class ShowAbstractionArrows(InteractiveScene):
    def construct(self):
        ## Preview
        arrows = VGroup(
            Arrow(point + 4 * LEFT, ORIGIN + 0.35 * point, buff=1.0, thickness=5)
            for point in np.linspace(2.5 * DOWN, 2.5 * UP, 3)
        )
        arrows.set_fill(border_width=2)
        self.play(LaggedStartMap(GrowArrow, arrows, lag_ratio=0.1))
