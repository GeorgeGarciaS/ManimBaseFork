# Auto-generated file for AngleDeviationForVenusParallax from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class AngleDeviationForVenusParallax(InteractiveScene):
    def construct(self):
        ## Preview
        title = TexText(R"Angle deviation $ = 2 \tan^{-1}(1 / 6200) \approx$ 1 arc-minute = $\displaystyle \frac{1}{60} \cdot 1^\circ$")
        title.to_edge(UP)

        self.play(Write(title))
        self.wait()
