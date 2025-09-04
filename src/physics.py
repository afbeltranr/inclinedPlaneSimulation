"""
Physics calculations for the inclined plane simulation.
"""

import numpy as np
from typing import Dict, Tuple


class InclinedPlanePhysics:
    """Class to handle all physics calculations for the inclined plane simulation."""
    
    def __init__(self, gravity: float = 9.81):
        """
        Initialize the physics calculator.
        
        Args:
            gravity (float): Gravitational acceleration in m/s²
        """
        self.gravity = gravity
    
    def calculate_forces(self, mass: float, angle_degrees: float, 
                        external_force_magnitude: float = 0.0,
                        external_force_angle: float = 0.0,
                        friction_coefficient: float = 0.0) -> Dict[str, float]:
        """
        Calculate all forces acting on the object on the inclined plane.
        
        Args:
            mass (float): Mass of the object in kg
            angle_degrees (float): Inclination angle in degrees
            external_force_magnitude (float): Magnitude of external force in N
            external_force_angle (float): Angle of external force relative to horizontal (degrees)
            friction_coefficient (float): Coefficient of friction
            
        Returns:
            Dict containing all calculated forces and accelerations
        """
        # Convert angles to radians
        angle_rad = np.radians(angle_degrees)
        ext_force_rad = np.radians(external_force_angle)
        
        # Gravitational force components
        weight = mass * self.gravity
        force_parallel_gravity = weight * np.sin(angle_rad)
        force_perpendicular_gravity = weight * np.cos(angle_rad)
        
        # External force components
        # Convert external force to components relative to the inclined plane
        external_force_x = external_force_magnitude * np.cos(ext_force_rad)
        external_force_y = external_force_magnitude * np.sin(ext_force_rad)
        
        # Project external force onto inclined plane coordinates
        external_force_parallel = (external_force_x * np.cos(angle_rad) + 
                                 external_force_y * np.sin(angle_rad))
        external_force_perpendicular = (-external_force_x * np.sin(angle_rad) + 
                                       external_force_y * np.cos(angle_rad))
        
        # Normal force (includes external perpendicular force)
        normal_force = force_perpendicular_gravity - external_force_perpendicular
        
        # Friction force (opposes motion)
        friction_force = friction_coefficient * normal_force
        
        # Net force parallel to the plane
        net_force_parallel = force_parallel_gravity + external_force_parallel - friction_force
        
        # Acceleration down the plane
        acceleration = net_force_parallel / mass if mass > 0 else 0
        
        return {
            'weight': weight,
            'force_parallel_gravity': force_parallel_gravity,
            'force_perpendicular_gravity': force_perpendicular_gravity,
            'normal_force': normal_force,
            'friction_force': friction_force,
            'external_force_magnitude': external_force_magnitude,
            'external_force_angle': external_force_angle,
            'external_force_parallel': external_force_parallel,
            'external_force_perpendicular': external_force_perpendicular,
            'net_force_parallel': net_force_parallel,
            'acceleration': acceleration,
            'angle_rad': angle_rad,
            'angle_degrees': angle_degrees
        }
    
    def calculate_motion(self, mass: float, angle_degrees: float, plane_length: float,
                        external_force_magnitude: float = 0.0,
                        external_force_angle: float = 0.0,
                        friction_coefficient: float = 0.0,
                        initial_velocity: float = 0.0,
                        time_steps: int = 100) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Calculate motion of the object over time.
        
        Args:
            mass, angle_degrees, plane_length: Object and plane parameters
            external_force_magnitude, external_force_angle: External force magnitude and angle
            friction_coefficient: Coefficient of friction
            initial_velocity: Initial velocity down the plane in m/s
            time_steps: Number of time steps for simulation
            
        Returns:
            Tuple of (time_array, position_array, velocity_array)
        """
        forces = self.calculate_forces(mass, angle_degrees, external_force_magnitude,
                                     external_force_angle, friction_coefficient)
        
        acceleration = forces['acceleration']
        
        # Calculate time to reach end of plane (if acceleration > 0)
        if acceleration > 0:
            # Using kinematic equation: s = ut + (1/2)at²
            # Solving for t when s = plane_length
            discriminant = initial_velocity**2 + 2 * acceleration * plane_length
            if discriminant >= 0:
                max_time = (-initial_velocity + np.sqrt(discriminant)) / acceleration
            else:
                max_time = 10.0  # Default fallback time
        else:
            max_time = 10.0  # Default time for zero or negative acceleration
        
        # Create time array
        time_array = np.linspace(0, max_time, time_steps)
        
        # Calculate position and velocity arrays
        position_array = initial_velocity * time_array + 0.5 * acceleration * time_array**2
        velocity_array = initial_velocity + acceleration * time_array
        
        # Clip position to plane length
        position_array = np.clip(position_array, 0, plane_length)
        
        return time_array, position_array, velocity_array
    
    def get_object_coordinates(self, position_along_plane: float, angle_degrees: float,
                             plane_length: float) -> Tuple[float, float]:
        """
        Get x, y coordinates of the object on the inclined plane.
        
        Args:
            position_along_plane (float): Position along the plane from top
            angle_degrees (float): Inclination angle in degrees
            plane_length (float): Length of the plane
            
        Returns:
            Tuple of (x, y) coordinates
        """
        angle_rad = np.radians(angle_degrees)
        
        # Calculate coordinates relative to top of plane
        x = position_along_plane * np.cos(angle_rad)
        y = -position_along_plane * np.sin(angle_rad)  # Negative because y increases downward
        
        return x, y
    
    def get_plane_coordinates(self, angle_degrees: float, plane_length: float) -> Tuple[np.ndarray, np.ndarray]:
        """
        Get coordinates for drawing the inclined plane.
        
        Args:
            angle_degrees (float): Inclination angle in degrees
            plane_length (float): Length of the plane
            
        Returns:
            Tuple of (x_coords, y_coords) for the plane
        """
        angle_rad = np.radians(angle_degrees)
        
        # Plane coordinates (from top to bottom)
        x_coords = np.array([0, plane_length * np.cos(angle_rad)])
        y_coords = np.array([0, -plane_length * np.sin(angle_rad)])
        
        return x_coords, y_coords
