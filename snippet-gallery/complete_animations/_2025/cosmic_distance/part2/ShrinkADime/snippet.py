# Auto-generated file for ShrinkADime from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class ShrinkADime(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        frame = self.frame
        plane = NumberPlane(
            (0, 1000, 1),
            (-4, 4),
            background_line_style=dict(stroke_color=BLUE, stroke_width=1),
            faded_line_style=dict(stroke_color=BLUE, stroke_width=0.5, stroke_opacity=0.25),
            faded_line_ratio=0,
        )
        plane.move_to(5 * LEFT, LEFT)
        base_path = self.file_writer.get_output_file_rootname().parent.parent
        dime = ImageMobject(str(Path(base_path, 'images/_2025/cosmic_distance/Dime.png')))
        dime.set_height(1)
        dime.rotate(90 * DEG, RIGHT).rotate(90 * DEG, IN)
        dime.next_to(5 * LEFT, OUT)

        self.add(plane)
        self.play(
            frame.animate.reorient(-90, 84, 0, (-0.04, 0.01, -0.01), 8.00),
            run_time=2
        )
        self.play(FadeIn(dime, OUT))
        self.wait()
        self.play(dime.animate.next_to(1000 * RIGHT, OUT), run_time=8)
