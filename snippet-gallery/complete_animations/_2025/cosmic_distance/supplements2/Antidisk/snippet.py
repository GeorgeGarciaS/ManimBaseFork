# Auto-generated file for Antidisk from supplements2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class Antidisk(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        rect = FullScreenRectangle()
        disk = Dot(radius=3)
        rect = Exclusion(rect, disk)
        rect.set_fill(GREEN_SCREEN, 1)
        rect.set_stroke(width=0)
        self.add(rect)
