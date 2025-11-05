# Auto-generated file for MagnifyingGlassOverComputer from qc_supplements.py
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

def get_quantum_computer_symbol(height=2, color=GREY_B, symbol_tex=R"|Q\rangle", symbol_color=TEAL):
    chip = SVGMobject("computer_chip")
    chip.set_height(height)
    chip.to_edge(RIGHT)
    chip.set_fill(GREY_C)
    chip.set_shading(0.7, 0, 0)
    symbol = Tex(symbol_tex)
    symbol.set_fill(symbol_color)
    symbol.set_stroke(symbol_color, 1)
    symbol.set_height(0.4 * chip.get_height())
    symbol.move_to(chip)

    result = VGroup(chip, symbol)
    return result

# ---- Class ----
class MagnifyingGlassOverComputer(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        comp = get_quantum_computer_symbol(height=2.5)
        comp.center()
        glass = get_magnifying_glass()
        glass.next_to(comp, UL, buff=2).shift_onto_screen()

        self.add(comp, glass)
        self.play(
            glass.animate.shift(-glass[0].get_center()).set_anim_args(path_arc=-60 * DEG),
            rate_func=there_and_back_with_pause,
            run_time=6
        )
        self.wait()
