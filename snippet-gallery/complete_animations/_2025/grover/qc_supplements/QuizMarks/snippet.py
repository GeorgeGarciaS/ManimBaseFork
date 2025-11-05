# Auto-generated file for QuizMarks from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class QuizMarks(InteractiveScene):
    def construct(self):
        ## Preview
        marks = VGroup(
            Exmark().set_color(RED),
            Exmark().set_color(RED),
            Checkmark().set_color(GREEN),
            Exmark().set_color(RED),
        )
        marks.arrange(DOWN).scale(2)
        self.add(marks)
