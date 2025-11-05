# Auto-generated file for DotsAndArrow from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class DotsAndArrow(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        dots = Tex(R"\cdots", font_size=160)
        dots.space_out_submobjects(0.8)
        arrow = Vector(2.0 * RIGHT, thickness=8)
        arrow.next_to(dots, RIGHT, MED_LARGE_BUFF)
        self.play(LaggedStart(
            FadeIn(dots, lag_ratio=0.5),
            GrowArrow(arrow),
            lag_ratio=0.7
        ))
        self.wait()
