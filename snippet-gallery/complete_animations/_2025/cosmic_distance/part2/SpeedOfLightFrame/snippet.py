# Auto-generated file for SpeedOfLightFrame from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class SpeedOfLightFrame(InteractiveScene):
    def construct(self):
        ## Preview
        # Test
        # title = Text("Real-time\ndepiction\nof the\nspeed of\nlight", alignment="LEFT", font_size=60)
        title = Text("The speed\nof light in\nreal time", alignment="LEFT", font_size=60)
        title.to_edge(LEFT, buff=0.25)

        h_lines = Line(LEFT, RIGHT).set_width(11).replicate(2)
        h_lines.arrange(DOWN, buff=FRAME_HEIGHT / 3)
        h_lines.to_edge(RIGHT, buff=0)
        v_line = Line(UP, DOWN).set_height(FRAME_HEIGHT)
        v_line.move_to(h_lines, LEFT)

        lines = VGroup(v_line, h_lines)
        lines.set_stroke(WHITE, 2)

        self.add(title)
        self.add(lines)
