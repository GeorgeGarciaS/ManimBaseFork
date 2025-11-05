# Auto-generated file for ConnectingLine from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class ConnectingLine(InteractiveScene):
    def construct(self):
        ## Preview
        line = Line(2 * UP, 2 * DOWN)
        line.set_stroke(GREEN, 8)
        self.play(ShowCreation(line))
        self.play(line.animate.set_stroke(width=0), run_time=2)
