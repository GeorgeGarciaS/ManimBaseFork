# Auto-generated file for WriteGroversAlgorithm from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class WriteGroversAlgorithm(InteractiveScene):
    def construct(self):
        ## Preview
        text = TexText("Grover's Algorithm", font_size=60)
        self.play(Write(text))
        self.wait()
