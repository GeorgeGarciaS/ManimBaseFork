from math import radians
from tracemalloc import start
from manimlib import *

import sys
import os
# Add current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from manim_imports_ext import *

import numpy as np

class RotatingPrism(ThreeDScene):
    def construct(self):
        ## Render rotating prism with arrow
        # Create a prism
        prism = Prism(
            
            *[10, 1, 1],
            opacity=0.2,
        )
        
        # Create the custom arrow
        start = np.array([5.0, 0.0, 0.0], dtype=np.float64)
        end = np.array([-5.0, 0.0, 0.0], dtype=np.float64)
        
        arrow1 = CustomArrow3D(start=start, end=end)
        print(type(arrow1))
        # Add objects to the scene
        # arrow1.add_to_scene(self)
        self.add(arrow1)
        self.add(prism)

        all_objects = [prism]

        # Rotate all objects together
        self.play(
            Rotate(prism, angle=6 * PI, axis=IN, run_time=3),
            rate_func=linear
        )
        
        

        self.wait(1)
        

class CustomArrow3D(VGroup):
    def __init__(self, start, end, width=0.03, cone_height=0.2, cone_radius=0.1, **kwargs):
        super().__init__(**kwargs)
        self.start = start
        self.end = end
        self.width = width
        self.cone_height = cone_height
        self.cone_radius = cone_radius
        mob= Ellipse(height=10, width=10, color= YELLOW) 
        self.add(mob)
        
        # # Create the components
        # self._create_components()
    
    def _create_components(self):
        """Create the line, cone, and endpoint components"""
        # Create the line part of the arrow
        direction = self.get_direction(self.start, self.end)
        line = self.line = Line3D(
            start=self.start,
            end=self.end - self.cone_height * direction,
            width=self.width,
        )
        self.add(line)
        
        # Create the cone (arrowhead)
        self.cone = Cone(
            axis=direction,
            height=self.cone_height,
            radius=self.cone_radius,
        )
        # self.add(self.cone)
        # Position the cone at the end
        self.cone.shift(self.end - (self.cone_height * 3) * direction)
        
        # Create the endpoint
        self.end_point = VectorizedPoint(self.end)
    
    def get_direction(self, start, end):
        """Calculate the normalized direction vector from start to end"""
        direction = np.array(end) - np.array(start)
        return direction / np.linalg.norm(direction)
    
    def get_components(self):
        """Return all components as a tuple"""
        return (self.line, self.cone, self.end_point)
    
    def add_to_scene(self, scene):
        """Add all components to a scene"""
        scene.add(self.line, self.cone, self.end_point)
