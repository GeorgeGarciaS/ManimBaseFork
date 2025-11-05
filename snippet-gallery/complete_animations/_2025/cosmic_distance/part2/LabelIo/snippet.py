# Auto-generated file for LabelIo from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class LabelIo(InteractiveScene):
    def construct(self):
        ## Preview
        # Background
        base_path = self.file_writer.get_output_file_rootname().parent.parent
        im = ImageMobject(str(Path(base_path, 'images/_2025/cosmic_distance/JovianSystem.png')))
        im.set_height(FRAME_HEIGHT)
        self.add(im)
        self.add(NumberPlane().set_opacity(0.25))

        # Ellipse
        orbit = Circle()
        orbit.set_shape(2.75, 0.7)
        orbit.scale(2)  # For new edit
        orbit.rotate(10 * DEG)
        point = Point()
        point.move_to(orbit.get_start())

        label = Text("Io", font_size=36)
        buff = 0.05

        def update_label(label):
            coords = point.get_center()
            dist = get_norm(coords)
            label.move_to((dist + buff) * coords / dist)
            return label

        label.add_updater(update_label)

        self.add(label)
        for _ in range(3):
            self.play(
                MoveAlongPath(point, orbit, run_time=7, rate_func=linear),
            )
