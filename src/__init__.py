"""
Inclined Plane Simulation Package

This package contains modules for simulating the physics of objects on inclined planes.
"""

__version__ = "1.0.0"
__author__ = "Physics Simulation Team"

from .physics import InclinedPlanePhysics
from .visualization import InclinedPlaneVisualizer

__all__ = ['InclinedPlanePhysics', 'InclinedPlaneVisualizer']
