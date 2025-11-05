# Auto-generated file for GalacticSurveyData from part2.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from matplotlib import colormaps
from manim_imports_ext import *


# ---- Dependent classes ----


# ---- Dependent functions ----


# ---- Class ----
class GalacticSurveyData(InteractiveScene):
    def construct(self):
        ## Preview
        # Gather data 
        frame = self.frame
        base_path = self.file_writer.get_output_file_rootname().parent.parent
        data_file = str(Path(base_path, 'data/_2025/cosmic_distance/galactic_data.csv')) # https://skyserver.sdss.org/dr18/SearchTools/sql
        self.spectral_cmap = colormaps.get_cmap("Spectral")
        # Columns are 'objID, ra, dec, redshift, distance_mpc'
        data = np.loadtxt(data_file, delimiter=',', skiprows=2)
        right_ascension = data[:, 1]
        declination = data[:, 2]
        distance = data[:, 4]

        cos_ra = np.cos(right_ascension * DEG)
        sin_ra = np.sin(right_ascension * DEG)
        cos_dec = np.cos(90 * DEG - declination * DEG)
        sin_dec = np.sin(90 * DEG - declination * DEG)

        cartesian = np.array([cos_dec * sin_ra, sin_dec * sin_ra, cos_ra]).T
        cartesian *= distance[:, np.newaxis]

        # Add dots
        dots = DotCloud(cartesian)
        dots.get_width()
        dots.get_height()
        dots.set_color(WHITE)
        dots.set_glow_factor(0.5)

        dots.clear_updaters()
        radii = np.random.random(len(distance))**2
        rad_factor = ValueTracker(0.003)
        dots.f_always.set_radii(lambda: max((rad_factor.get_value() * frame.get_height()**0.9), 0.1) * radii)

        self.add(dots)

        # Zoom out
        # frame.rleorient(-30, 146, 0, (1.89, 0.98, -10.17), 10.71)
        height_tracker = ValueTracker(10)
        angle_tracker = ValueTracker(np.array([-30, 146, 0]))
        center_tracker = ValueTracker(np.array([1.89, 0.98, -10.17]))

        frame.reorient(-22, 151, 0, (0.73, 0.79, -2.36), 13.45)
        self.play(
            frame.animate.reorient(-12, 129, 0, (-18.76, 7.73, -104.01), 439.75),
            rad_factor.animate.set_value(0.0025),
            run_time=12
        )
        self.wait()
        self.play(
            frame.animate.reorient(-115, 86, 0, ORIGIN, 1200),
            rad_factor.animate.set_value(0.002),
            run_time=10
        )
        self.play(
            frame.animate.reorient(107, 87, 0),
            run_time=15,
        )
        self.play(
            frame.animate.reorient(17, 100, 0, (-69.76, -40.26, -81.8), 186.35),
            rad_factor.animate.set_value(0.003),
            run_time=10,
        )
        self.play(
            frame.animate.reorient(-84, 85, 0, ORIGIN, 1100),
            rad_factor.animate.set_value(0.002),
            run_time=10,
        )
