# Auto-generated file for ShaInversionCounts from clarification.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----
def get_classical_computer_symbol(height=2, color=GREY_B, symbol_tex=R"\mathcal{C}", symbol_color=YELLOW):
    return get_quantum_computer_symbol(height, color, symbol_tex, symbol_color)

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
class ShaInversionCounts(InteractiveScene):
    def construct(self):
        ## Preview
        classical = VGroup(
            get_classical_computer_symbol(height=1),
            TexText("$2^{256}$ Steps"),
        )
        quantum = VGroup(
            get_quantum_computer_symbol(height=1),
            TexText(R"$\displaystyle \left\lceil \frac{\pi}{4} 2^{128} \right\rceil$ Steps"),
        )
        group = VGroup(classical, quantum)
        for elem in group:
            elem.arrange(RIGHT)
        group.arrange(DOWN, buff=2.0, aligned_edge=LEFT)
        group.to_corner(UR)

        self.play(FadeIn(classical, UP))
        self.wait()
        self.play(FadeTransformPieces(classical.copy(), quantum, lag_ratio=1e-4))
        self.wait()
