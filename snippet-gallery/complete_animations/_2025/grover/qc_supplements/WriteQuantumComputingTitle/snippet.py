# Auto-generated file for WriteQuantumComputingTitle from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class WriteQuantumComputingTitle(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        title = Text("Quantum Computing", font_size=120)
        title.move_to(UP)
        subtitle = Tex(R"\frac{1}{\sqrt{2}}\big(|0\rangle + |1\rangle \big)", font_size=90)
        subtitle.next_to(title, DOWN, LARGE_BUFF)
        title.set_color(TEAL)

        self.add(title, subtitle)
        self.play(LaggedStart(
            Flash(letter, color=TEAL, flash_radius=1.0, line_stroke_width=2)
            for letter in title
        ))
