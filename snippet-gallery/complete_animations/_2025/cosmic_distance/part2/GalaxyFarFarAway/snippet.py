# Auto-generated file for GalaxyFarFarAway from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class GalaxyFarFarAway(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        words = Text("A Galaxy Far\n Far Away", font_size=120)
        words.set_color(YELLOW)
        words.set_backstroke(BLACK, 5)
        self.add(words)

        self.frame.reorient(0, 60, 0)
        self.play(words.animate.shift(20 * UP), run_time=5)
