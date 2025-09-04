"""
Unit tests for the physics calculations.
"""

import unittest
import numpy as np
import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from physics import InclinedPlanePhysics


class TestInclinedPlanePhysics(unittest.TestCase):
    """Test cases for the InclinedPlanePhysics class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.physics = InclinedPlanePhysics()
    
    def test_initialization(self):
        """Test proper initialization of the physics class."""
        self.assertEqual(self.physics.gravity, 9.81)
        
        # Test with custom gravity
        custom_physics = InclinedPlanePhysics(gravity=10.0)
        self.assertEqual(custom_physics.gravity, 10.0)
    
    def test_horizontal_plane(self):
        """Test calculations for a horizontal plane (0 degrees)."""
        forces = self.physics.calculate_forces(mass=2.0, angle_degrees=0.0)
        
        self.assertAlmostEqual(forces['weight'], 2.0 * 9.81, places=3)
        self.assertAlmostEqual(forces['force_parallel_gravity'], 0.0, places=3)
        self.assertAlmostEqual(forces['force_perpendicular_gravity'], 2.0 * 9.81, places=3)
        self.assertAlmostEqual(forces['normal_force'], 2.0 * 9.81, places=3)
        self.assertAlmostEqual(forces['acceleration'], 0.0, places=3)
    
    def test_vertical_plane(self):
        """Test calculations for a vertical plane (90 degrees)."""
        forces = self.physics.calculate_forces(mass=2.0, angle_degrees=90.0)
        
        self.assertAlmostEqual(forces['weight'], 2.0 * 9.81, places=3)
        self.assertAlmostEqual(forces['force_parallel_gravity'], 2.0 * 9.81, places=3)
        self.assertAlmostEqual(forces['force_perpendicular_gravity'], 0.0, places=3)
        self.assertAlmostEqual(forces['normal_force'], 0.0, places=3)
        self.assertAlmostEqual(forces['acceleration'], 9.81, places=3)
    
    def test_45_degree_plane(self):
        """Test calculations for a 45-degree plane."""
        forces = self.physics.calculate_forces(mass=2.0, angle_degrees=45.0)
        
        expected_parallel = 2.0 * 9.81 * np.sin(np.radians(45))
        expected_perpendicular = 2.0 * 9.81 * np.cos(np.radians(45))
        expected_acceleration = expected_parallel / 2.0
        
        self.assertAlmostEqual(forces['force_parallel_gravity'], expected_parallel, places=3)
        self.assertAlmostEqual(forces['force_perpendicular_gravity'], expected_perpendicular, places=3)
        self.assertAlmostEqual(forces['acceleration'], expected_acceleration, places=3)
    
    def test_external_forces(self):
        """Test calculations with external forces."""
        forces = self.physics.calculate_forces(
            mass=2.0, 
            angle_degrees=30.0,
            external_force_parallel=10.0,
            external_force_perpendicular=5.0
        )
        
        # Check that external forces are properly included
        self.assertEqual(forces['external_force_parallel'], 10.0)
        self.assertEqual(forces['external_force_perpendicular'], 5.0)
        
        # Normal force should be reduced by perpendicular external force
        expected_normal = 2.0 * 9.81 * np.cos(np.radians(30)) - 5.0
        self.assertAlmostEqual(forces['normal_force'], expected_normal, places=3)
        
        # Net parallel force should include external force
        expected_net_parallel = (2.0 * 9.81 * np.sin(np.radians(30)) + 10.0)
        self.assertAlmostEqual(forces['net_force_parallel'], expected_net_parallel, places=3)
    
    def test_friction(self):
        """Test friction calculations."""
        forces = self.physics.calculate_forces(
            mass=2.0,
            angle_degrees=30.0,
            friction_coefficient=0.2
        )
        
        normal_force = 2.0 * 9.81 * np.cos(np.radians(30))
        expected_friction = 0.2 * normal_force
        
        self.assertAlmostEqual(forces['friction_force'], expected_friction, places=3)
        
        # Net force should be reduced by friction
        gravity_parallel = 2.0 * 9.81 * np.sin(np.radians(30))
        expected_net = gravity_parallel - expected_friction
        self.assertAlmostEqual(forces['net_force_parallel'], expected_net, places=3)
    
    def test_zero_mass(self):
        """Test behavior with zero mass."""
        forces = self.physics.calculate_forces(mass=0.0, angle_degrees=30.0)
        
        self.assertEqual(forces['weight'], 0.0)
        self.assertEqual(forces['acceleration'], 0.0)
    
    def test_motion_calculation(self):
        """Test motion calculation over time."""
        time_array, position_array, velocity_array = self.physics.calculate_motion(
            mass=2.0,
            angle_degrees=30.0,
            plane_length=10.0,
            time_steps=100
        )
        
        # Check array lengths
        self.assertEqual(len(time_array), 100)
        self.assertEqual(len(position_array), 100)
        self.assertEqual(len(velocity_array), 100)
        
        # Position should start at 0
        self.assertEqual(position_array[0], 0.0)
        
        # Position should not exceed plane length
        self.assertTrue(np.all(position_array <= 10.0))
        
        # Position should be non-decreasing
        self.assertTrue(np.all(np.diff(position_array) >= 0))
    
    def test_object_coordinates(self):
        """Test object coordinate calculation."""
        x, y = self.physics.get_object_coordinates(
            position_along_plane=5.0,
            angle_degrees=30.0,
            plane_length=10.0
        )
        
        expected_x = 5.0 * np.cos(np.radians(30))
        expected_y = -5.0 * np.sin(np.radians(30))
        
        self.assertAlmostEqual(x, expected_x, places=3)
        self.assertAlmostEqual(y, expected_y, places=3)
    
    def test_plane_coordinates(self):
        """Test plane coordinate calculation."""
        x_coords, y_coords = self.physics.get_plane_coordinates(
            angle_degrees=30.0,
            plane_length=10.0
        )
        
        # Should have two points (top and bottom of plane)
        self.assertEqual(len(x_coords), 2)
        self.assertEqual(len(y_coords), 2)
        
        # Top point should be at origin
        self.assertEqual(x_coords[0], 0.0)
        self.assertEqual(y_coords[0], 0.0)
        
        # Bottom point should be calculated correctly
        expected_x = 10.0 * np.cos(np.radians(30))
        expected_y = -10.0 * np.sin(np.radians(30))
        
        self.assertAlmostEqual(x_coords[1], expected_x, places=3)
        self.assertAlmostEqual(y_coords[1], expected_y, places=3)
    
    def test_negative_angle(self):
        """Test that negative angles are handled properly."""
        forces = self.physics.calculate_forces(mass=2.0, angle_degrees=-30.0)
        
        # Force parallel should be negative (up the plane)
        self.assertLess(forces['force_parallel_gravity'], 0)
        
        # Perpendicular force should still be positive
        self.assertGreater(forces['force_perpendicular_gravity'], 0)


if __name__ == '__main__':
    unittest.main()
