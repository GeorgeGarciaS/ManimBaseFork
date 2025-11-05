# Auto-generated file for HLine from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class HLine(InteractiveScene):
    def construct(self):
        ## Preview
        line = Line(UP, DOWN).set_height(FRAME_HEIGHT)
        line.set_stroke(GREY_B, 2)
        self.play(ShowCreation(line))
        self.wait()
