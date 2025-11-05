# Auto-generated file for Intro from clarification.py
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
class Intro(InteractiveScene):
    random_seed = 1

    def construct(self):
        ## Preview
        self.wait(2)
        background = FullScreenRectangle().set_fill(GREY_E)
        background.set_fill(GREY_E, 0.5)
        self.add(background)

        icon = get_quantum_computer_symbol(height=3)
        icon.center()
        self.play(Write(icon, run_time=3, lag_ratio=1e-2, stroke_color=TEAL))
        self.wait()
        self.play(icon.animate.to_edge(LEFT))
        self.wait()

        # Comments
        # folder = Path('/Users/grant/3Blue1Brown Dropbox/3Blue1Brown/videos/2025/blocks_and_grover/Comments')
        base_path = self.file_writer.get_output_file_rootname().parent.parent
        
        comments = Group(ImageMobject(str(Path(base_path, 'images/_2025/grover/commentBlock.png'))))
        for comment in comments:
            comment.add_to_back(SurroundingRectangle(comment, buff=0).set_stroke(WHITE, 1))
            comment.set_width(4)
            comment.move_to(4 * LEFT)
            comment.shift(np.random.uniform(-1, 1) * RIGHT + np.random.uniform(-3, 3) * UP)

        self.play(
            FadeOut(icon, time_span=(0, 2)),
            LaggedStartMap(FadeIn, comments, lag_ratio=0.6, shift=0.25 * UP, run_time=8)
        )
        self.wait()
