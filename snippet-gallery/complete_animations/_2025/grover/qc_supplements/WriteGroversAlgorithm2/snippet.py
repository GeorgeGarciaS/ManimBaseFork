# Auto-generated file for WriteGroversAlgorithm2 from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class WriteGroversAlgorithm2(InteractiveScene):
    def construct(self):
        ## Preview
        text = TexText("Grover's Algorithm", font_size=72)
        text.to_edge(UP)
        self.play(Write(text))
        self.wait()
