# Auto-generated file for TwoThirdsDivision from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class TwoThirdsDivision(InteractiveScene):
    def construct(self):
        ## Preview
        # Add a small wait at the start
        self.wait(2)
        
        self.add(FullScreenRectangle().set_fill(GREY_E, 0.5))

        rects = Rectangle(3, 0.5).replicate(2)
        rects.arrange(RIGHT, buff=0)
        rects.set_fill(BLUE_E, 1)
        rects.set_submobject_colors_by_gradient(BLUE_E, BLUE_D)
        rects.set_stroke(WHITE, 1)
        rects.stretch_to_fit_width(12)
        rects.move_to(2 * DOWN)

        self.add(rects)
        self.wait()
        self.play(
            rects[0].animate.stretch_to_fit_width(8, about_edge=LEFT),
            rects[1].animate.stretch_to_fit_width(4, about_edge=RIGHT),
            run_time=2
        )
        self.wait()
