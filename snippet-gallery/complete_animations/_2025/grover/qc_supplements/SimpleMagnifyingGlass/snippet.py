# Auto-generated file for SimpleMagnifyingGlass from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----
def get_magnifying_glass(height=3.0, color=GREY_D):
    glass = SVGMobject("magnifying_glass2")
    glass.set_fill(GREY_D)
    glass.set_shading(0.35, 0.15, 0.5)
    circle = VMobject().set_points(glass[0].get_subpaths()[1])
    circle.set_fill(GREEN_SCREEN, 1, border_width=3)
    circle.set_stroke(width=0)
    glass.add_to_back(circle)
    glass.set_height(height)
    return glass

# ---- Class ----
class SimpleMagnifyingGlass(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        glass = get_magnifying_glass(height=3)
        glass.to_corner(UL)
        glass.target = glass.generate_target()
        glass.target.scale(1.75)
        glass.target.shift(1.5 * LEFT - glass.target[0].get_center())

        self.add(glass)
        self.wait()
        self.play(
            MoveToTarget(glass, path_arc=-45 * DEG),
            run_time=6,
            rate_func=there_and_back_with_pause,
        )
        self.wait()
