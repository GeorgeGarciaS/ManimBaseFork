# Auto-generated file for ReferenceSummary from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class ReferenceSummary(InteractiveScene):
    def construct(self):
        ## Preview
        # Laptop
        laptop = Laptop()
        self.frame.reorient(85, 79, 0, (-1.04, -1.42, 0.47), 6.97)
        self.add(laptop)

        # # Randy
        # randy = Randolph(mode="thinking", height=4)
        # randy.body.insert_n_curves(100)
        # randy.fix_in_frame()
        # randy.next_to(ORIGIN, LEFT)
        # randy.look_at(2 * RIGHT)

        # self.add(randy)
        # self.play(Blink(randy))
        # self.wait()
        # self.play(Blink(randy))
        # self.play(randy.change("confused").fix_in_frame())
        # self.wait(2)
        # self.play(Blink(randy))
        self.wait(2)
