# Auto-generated file for SimpleSampleValue from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class SimpleSampleValue(InteractiveScene):
    def construct(self):
        ## Preview
        value = Tex(R"|0011\rangle", font_size=60)
        value.set_fill(border_width=2)
        self.add(value)
