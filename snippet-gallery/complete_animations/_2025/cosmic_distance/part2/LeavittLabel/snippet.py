# Auto-generated file for LeavittLabel from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class LeavittLabel(InteractiveScene):
    def construct(self):
        ## Preview
        text = TexText(R"From Leavitt's\\1912 Paper")
        text.to_corner(UL)
        self.play(Write(text))
        self.wait()
