# Auto-generated file for StatsToVenus from supplements2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class StatsToVenus(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        title = TexText(R"Nearest distance to Venus $\approx$ 39,000,000 km $\approx 6{,}200 \times R_E$")
        title.to_edge(UP)
        title.set_backstroke(BLACK, 3)

        self.play(Write(title["Nearest distance to Venus "]))
        self.wait()
        self.play(Write(title[R"$\approx$ 39,000,000 km"]))
        self.wait()
        self.play(Write(title[R"$\approx 6{,}200 \times R_E$"]))
        self.wait()
