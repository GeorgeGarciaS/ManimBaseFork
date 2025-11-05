# Auto-generated file for WriteShorName from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class WriteShorName(InteractiveScene):
    def construct(self):
        ## Preview
        name = Text("Peter Shor", font_size=72)
        name.to_corner(UR)
        self.play(Write(name, run_time=3))
        self.wait()
