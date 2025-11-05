# Auto-generated file for BigCross from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class BigCross(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        cross = Cross(Rectangle(4, 7))
        max_width = 15
        cross.set_stroke(RED, width=[0, max_width, max_width, max_width, 1])
        self.play(ShowCreation(cross))
        self.wait()
