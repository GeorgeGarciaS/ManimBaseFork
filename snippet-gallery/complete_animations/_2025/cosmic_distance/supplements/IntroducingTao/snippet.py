# Auto-generated file for IntroducingTao from supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class IntroducingTao(InteractiveScene):
    def construct(self):
        ## Preview
        # Add images
        with_erdos = Circle()
        at_imo = Circle()
        fields_medal = Circle()
        images = Group(with_erdos, at_imo, fields_medal)
        for image in images:
            image.set_height(3)

        images.arrange(RIGHT, buff=1.5)
        images.set_width(FRAME_WIDTH - 1)
        images[1].scale(1.25, about_edge=DOWN)

        labels = VGroup(
            Text("Age 10, with Paul Erdős"),
            Text("Age 13, Gold medal at the\nInternationalMath Olympiad"),
            Text("Age 31, Receiving the\n2006 Fields Medal"),
        )
        for image, label in zip(images, labels):
            label.scale(0.6)
            label.next_to(image, DOWN)
            self.play(
                FadeIn(image, 0.25 * UP, scale=1.2),
                FadeIn(label, lag_ratio=0.1)
            )
            self.wait(0.5)
        self.wait()
