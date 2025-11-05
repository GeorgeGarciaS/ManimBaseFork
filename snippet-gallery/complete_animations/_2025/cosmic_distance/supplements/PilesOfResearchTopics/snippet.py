# Auto-generated file for PilesOfResearchTopics from supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class PilesOfResearchTopics(InteractiveScene):
    def construct(self):
        ## Preview
        folder = '/Users/grant/3Blue1Brown Dropbox/3Blue1Brown/videos/2025/cosmic_distance/supplements/TerenceTaoPapers'
        images = Group()
        for n, filename in enumerate(os.listdir(folder)):
            # image = ImageMobject(os.path.join(folder, filename))
            image = Circle()  # Placeholder
            image.set_opacity(1.0)
            image.set_height(6)
            image.move_to((3 * n % 10) * 1.0 * RIGHT + n * 0.1 * DOWN)
            border = SurroundingRectangle(image, buff=0)
            border.set_stroke(GREY_C, 3)
            border.set_anti_alias_width(5)
            group = Group(image, border)

            images.add(group)

        images.center().to_edge(UP, buff=0.25)

        self.play(LaggedStartMap(FadeIn, images, shift=0.2 * UP, lag_ratio=0.5, run_time=12))
