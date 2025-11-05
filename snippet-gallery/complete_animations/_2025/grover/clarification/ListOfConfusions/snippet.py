# Auto-generated file for ListOfConfusions from clarification.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class ListOfConfusions(InteractiveScene):
    def construct(self):
        ## Preview
        items = BulletedList(
            "Insufficient detail",
            "Bad framing",
            "Glossing over linearity",
            buff=1.0
        )
        rects = VGroup(
            SurroundingRectangle(item[1:])
            for item in items
        )
        rects.set_stroke(width=0)
        rects.set_fill(GREY_D, 1)

        self.add(items)
        self.add(rects[1:])
        self.wait()
        self.play(
            items[0].animate.set_opacity(0.5),
            rects[1].animate.stretch(0, 0, about_edge=RIGHT),
        )
        self.wait()
        self.play(
            items[1].animate.set_opacity(0.5),
            rects[2].animate.stretch(0, 0, about_edge=RIGHT),
        )
        self.wait()
