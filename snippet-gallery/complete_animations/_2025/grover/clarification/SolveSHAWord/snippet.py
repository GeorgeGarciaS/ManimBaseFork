# Auto-generated file for SolveSHAWord from clarification.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class SolveSHAWord(InteractiveScene):
    def construct(self):
        ## Preview
        words = VGroup(
            TexText(R"Solve for ${x}$"),
            Tex(R"\text{SHA256}({x}) = 0"),
        )
        words.set_color(GREY_B)
        for word in words:
            word["{x}"].set_color(YELLOW)
        words.arrange(DOWN, buff=MED_LARGE_BUFF, aligned_edge=LEFT)
        self.play(Write(words))
        self.wait()
