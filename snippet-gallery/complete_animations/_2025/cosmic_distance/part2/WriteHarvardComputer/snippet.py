# Auto-generated file for WriteHarvardComputer from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class WriteHarvardComputer(InteractiveScene):
    def construct(self):
        ## Preview
        words = Text("Harvard Computers", font_size=72)
        words.set_backstroke(BLACK, 8)
        words.to_corner(UL)
        self.play(Write(words))
        self.wait()
