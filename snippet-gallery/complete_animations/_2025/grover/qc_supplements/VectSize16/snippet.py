# Auto-generated file for VectSize16 from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class VectSize16(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        brace = Brace(Line(3 * DOWN, 3 * UP), RIGHT)
        tex = brace.get_tex("2^{4} = 16")
        tex.shift(SMALL_BUFF * UR)
        self.play(GrowFromCenter(brace), Write(tex))
        self.wait()
