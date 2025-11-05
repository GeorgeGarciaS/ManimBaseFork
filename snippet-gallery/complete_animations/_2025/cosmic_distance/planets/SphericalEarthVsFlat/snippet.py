# Auto-generated file for SphericalEarthVsFlat from planets.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *
# ---- Global variables ----
EARTH_TILT_ANGLE = 23.3 * DEG


# ---- Dependent classes ----


# ---- Dependent functions ----
def get_earth(radius=1.0, day_texture="EarthTextureMap", night_texture="NightEarthTextureMap"):
    sphere = Sphere(radius=radius)
    earth = TexturedSurface(sphere, day_texture, night_texture)
    return earth

# ---- Class ----
class SphericalEarthVsFlat(InteractiveScene):
    def construct(self):
        ## Preview
        # Add earth
        light = self.camera.light_source
        light.move_to(50 * LEFT)
        frame = self.frame
        frame.set_field_of_view(25 * DEG)
        earth = get_earth(radius=3)
        earth.rotate(-EARTH_TILT_ANGLE, UP)
        earth_axis = rotate_vector(OUT, -EARTH_TILT_ANGLE, UP)
        self.add(earth)

        frame.reorient(160, 75, 0, (-0.53, -0.33, 1.91), 1.84)
        self.play(
            frame.animate.reorient(166, 63, 0, ORIGIN, FRAME_HEIGHT),
            run_time=2
        )
        self.wait()
        self.play(frame.animate.to_default_state(), run_time=2)
        self.wait()

        # Look around
        self.look_from_various_angles()

        # Squish
        day_earth = get_earth(radius=earth.get_height() / 2, night_texture="EarthTextureMap")
        flat_earth = day_earth.copy().set_depth(1e-2, stretch=True)
        flat_earth.data["point"] = flat_earth.data["point"] + 1e-3 * OUT
        self.play(FadeOut(earth, scale=0.99), FadeIn(day_earth, scale=0.99))
        self.play(
            Transform(day_earth, flat_earth),
            light.animate.set_z(10),
            run_time=2
        )

        # Ellipse
        circle = Circle(radius=3)
        circle.set_stroke(TEAL, 3)
        self.play(frame.animate.reorient(10, 80, 0), run_time=2)
        self.play(ShowCreation(circle))
        self.wait()

    def look_from_various_angles(self, run_time=1.5):
        frame = self.frame
        orientations = [
            (10, 80, 0),
            (-150, 129, 0),
            (97, 55, 0),
            (0, 0, 0)
        ]
        for orientation in orientations:
            self.play(frame.animate.reorient(*orientation), run_time=run_time)
            self.wait()
