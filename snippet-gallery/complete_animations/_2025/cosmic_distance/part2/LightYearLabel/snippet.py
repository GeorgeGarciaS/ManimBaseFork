# Auto-generated file for LightYearLabel from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class LightYearLabel(InteractiveScene):
    def construct(self):
        ## Preview        
        label = Text("4.25 Light years")
        self.play(Write(label))
        self.wait()
        self.play(FadeOut(label))
