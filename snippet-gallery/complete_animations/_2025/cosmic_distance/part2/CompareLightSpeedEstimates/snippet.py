# Auto-generated file for CompareLightSpeedEstimates from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class CompareLightSpeedEstimates(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        words = VGroup(
            TexText("Huygens' Estimate: 212,000 km/s"),
            TexText("True speed: 299,792 km/s"),
        )
        words.arrange(DOWN, aligned_edge=RIGHT)
        words.to_corner(UL)
        for word in words:
            self.play(Write(word))
            self.wait()
