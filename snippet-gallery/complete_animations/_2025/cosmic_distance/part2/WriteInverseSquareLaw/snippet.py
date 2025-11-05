# Auto-generated file for WriteInverseSquareLaw from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class WriteInverseSquareLaw(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        eq = Tex(R"\text{Apparent brightness} = \text{const} \cdot {\text{Absolute brightness} \over (\text{distance})^2}")
        eq.to_edge(UP)
        eq.set_color(GREY_B)

        self.add(eq)
        self.wait()
        words = ["Apparent brightness", "Absolute brightness", "distance"]
        colors = [YELLOW, WHITE, BLUE]
        for text, color in zip(words, colors):
            part = eq[text][0]
            self.play(
                FlashAround(part, color=color, buff=0.1),
                part.animate.set_color(color)
            )
            self.wait()
