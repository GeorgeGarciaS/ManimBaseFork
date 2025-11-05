from manimlib import *
from manimlib.mobject.svg.old_tex_mobject import *

from custom.backdrops import *
from custom.banner import *
from custom.characters.pi_creature import *
from custom.characters.pi_creature_animations import *
from custom.characters.pi_creature_scene import *
from custom.deprecated import *
from custom.drawings import *
from custom.end_screen import *
from custom.filler import *
from custom.logo import *
from custom.opening_quote import *
from manim_imports_ext import *

# --- Add this fallback if LineBrace is missing ---
class LineBrace(VGroup):
    def __init__(self, line, direction=None, buff=0.1, text=None, **kwargs):
        super().__init__(**kwargs)
        self.line = line

        # Determine brace direction
        if direction is None:
            # Auto-detect: perpendicular to the line
            direction = UP if abs(line.get_slope()) < 1 else RIGHT
        
        self.brace = Brace(line, direction, buff=buff)
        self.add(self.brace)

        # Optional label
        if text is not None:
            label = self.brace.get_text(text)
            self.add(label)
            self.label = label

    def get_tex(self, *tex, **kwargs):
        tex_mob = self.brace.get_tex(*tex, **kwargs)
        self.add(tex_mob)
        self.label = tex_mob
        return tex_mob
    
    def get_text(self, *text, **kwargs):
        text_mob = self.brace.get_text(*text, **kwargs)
        self.add(text_mob)
        self.label = text_mob
        return text_mob


# Fix issue with VFadeIn
# Patch Mobject.set_rgba_array_by_color to fix NumPy scalar issue
# happens when calling TimeVaryingVectorField
import numpy as np
from manimlib.mobject.mobject import Mobject

if not hasattr(Mobject, "_rgba_patch_applied"):
    _old_set_rgba = Mobject.set_rgba_array_by_color

    def _patched_set_rgba_array_by_color(self, color=None, opacity=None, name='fill_rgba', recurse=True):
        # Fix NumPy scalar -> float
        if opacity is not None and isinstance(opacity, np.generic):
            opacity = float(opacity)

        # 🛡️ Guard: skip if data doesn’t have the field yet (e.g., CameraFrame)
        data = getattr(self, "data", None)
        if data is not None and name not in data.dtype.names:
            # Just ignore color setting for this special case
            return self

        # Safe call into original method
        return _old_set_rgba(self, color=color, opacity=opacity, name=name, recurse=recurse)

    Mobject.set_rgba_array_by_color = _patched_set_rgba_array_by_color
    Mobject._rgba_patch_applied = True