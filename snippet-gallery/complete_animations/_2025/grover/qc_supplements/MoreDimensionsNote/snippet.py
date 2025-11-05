# Auto-generated file for MoreDimensionsNote from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class MoreDimensionsNote(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        words = TexText(R"(Except $2^k$ dimensions instead of 3)")
        words.set_color(GREY_B)
        self.play(FadeIn(words, lag_ratio=1))
        self.wait()
