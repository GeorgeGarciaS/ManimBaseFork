# Auto-generated file for SevenHourMarker from supplements2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class SevenHourMarker(InteractiveScene):
    def construct(self):
        ## Preview
        brace = Brace(Line(2 * LEFT, 2 * RIGHT))
        label = Tex(R"\sim 7 \text{ hours}")
        label[0].next_to(label[1], LEFT, buff=0.025)
        label.next_to(brace, DOWN)
        VGroup(brace, label).set_fill(BLACK)

        self.play(GrowFromCenter(brace), Write(label))
        self.wait()
