# Auto-generated file for LineToDistantStar from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class LineToDistantStar(InteractiveScene):
    def construct(self):
        ## Preview
        # Add Galaxy
        base_path = self.file_writer.get_output_file_rootname().parent.parent
        galaxy = ImageMobject(str(Path(base_path, 'images/_2025/cosmic_distance/GalaxyStill.png')))
        galaxy.set_height(FRAME_HEIGHT)
        galaxy.center()
        self.add(galaxy)

        # Draw line
        sun_point = (-0.08, -0.74, 0.0)
        star_point = (0.6, 1.54, 0.0)
        line = Line(sun_point, star_point)
        line.set_stroke(TEAL, 4)
        line_label = TexText(R"$\sim$60,000 Light Years", font_size=36)
        line_label.next_to(line.get_center(), RIGHT)
        line_label.set_color(TEAL)
        line_label.set_backstroke(BLACK, 3)

        star = GlowDot(star_point, color=WHITE)
        star.f_always.set_radius(lambda: 0.1 * (2 + math.sin(self.time)))

        self.play(
            ShowCreation(line),
            FadeIn(line_label, lag_ratio=0.1, time_span=(1, 3)),
            galaxy.animate.set_opacity(0.75),
            FadeIn(star),
            run_time=3,
        )
        self.wait(12)
