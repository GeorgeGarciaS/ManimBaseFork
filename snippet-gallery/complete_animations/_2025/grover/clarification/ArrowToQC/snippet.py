# Auto-generated file for ArrowToQC from clarification.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----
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
class ArrowToQC(InteractiveScene):
    def construct(self):
        ## Preview
        icon = get_quantum_computer_symbol(height=2.5)
        icon.center().to_edge(DOWN)
        arrow = Vector(1.5 * DOWN, thickness=6)
        arrow.next_to(icon, UP)

        self.play(
            GrowArrow(arrow),
            FadeIn(icon, DOWN)
        )
        self.wait()
