# Auto-generated file for TwoAU from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class TwoAU(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        braces = VGroup(
            Brace(Line(ORIGIN, 3 * RIGHT), UP),
            Brace(Line(3 * LEFT, ORIGIN), UP),
        )
        labels = VGroup(brace.get_text("A.U.") for brace in braces)

        self.play(
            LaggedStartMap(GrowFromCenter, braces, lag_ratio=0.5),
            LaggedStartMap(FadeIn, labels, shift=0.25 * UP, lag_ratio=0.5),
        )
        self.wait()
