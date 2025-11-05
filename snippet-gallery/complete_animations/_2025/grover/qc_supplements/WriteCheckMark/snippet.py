# Auto-generated file for WriteCheckMark from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class WriteCheckMark(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        check = Checkmark()
        check.set_color(GREEN)
        check.set_height(0.75)
        self.play(
            Write(check),
            Flash(check.get_left() + 1.0 * LEFT, flash_radius=0.8, line_length=0.2, color=GREEN)
        )
        self.wait()
