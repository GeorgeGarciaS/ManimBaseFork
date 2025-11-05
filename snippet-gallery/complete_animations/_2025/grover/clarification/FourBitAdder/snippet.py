# Auto-generated file for FourBitAdder from clarification.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class FourBitAdder(InteractiveScene):
    def construct(self):
        ## Preview
        circuit = SVGMobject("Four_bit_adder_with_carry_lookahead")
        circuit.set_height(7.0)
        circuit.set_stroke(WHITE, 1)
        circuit.set_fill(BLACK, 0)
        circuit.sort(lambda p: np.dot(p, DR))

        self.play(Write(circuit, lag_ratio=1e-2, run_time=3))
        self.wait()
