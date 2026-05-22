import numpy as np
import pytest
import sys
import os

# Add the project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Arm_to_object.object_pick import inside_xy_limits

def test_inside_xy_limits_inside():
    """Test coordinates strictly inside the limits."""
    robot_xyz = np.array([5.0, 5.0, 0.0])
    limits = (0.0, 10.0, 0.0, 10.0)
    assert inside_xy_limits(robot_xyz, limits) is True

def test_inside_xy_limits_on_boundary():
    """Test coordinates exactly on the min and max boundaries."""
    robot_xyz = np.array([0.0, 10.0, 0.0])
    limits = (0.0, 10.0, 0.0, 10.0)
    assert inside_xy_limits(robot_xyz, limits) is True

    robot_xyz_2 = np.array([10.0, 0.0, 0.0])
    assert inside_xy_limits(robot_xyz_2, limits) is True

    robot_xyz_3 = np.array([10.0, 10.0, 0.0])
    assert inside_xy_limits(robot_xyz_3, limits) is True

    robot_xyz_4 = np.array([0.0, 0.0, 0.0])
    assert inside_xy_limits(robot_xyz_4, limits) is True

def test_inside_xy_limits_outside_x():
    """Test coordinates outside the x limits."""
    # X too small
    robot_xyz = np.array([-1.0, 5.0, 0.0])
    limits = (0.0, 10.0, 0.0, 10.0)
    assert inside_xy_limits(robot_xyz, limits) is False

    # X too large
    robot_xyz_2 = np.array([11.0, 5.0, 0.0])
    assert inside_xy_limits(robot_xyz_2, limits) is False

def test_inside_xy_limits_outside_y():
    """Test coordinates outside the y limits."""
    # Y too small
    robot_xyz = np.array([5.0, -1.0, 0.0])
    limits = (0.0, 10.0, 0.0, 10.0)
    assert inside_xy_limits(robot_xyz, limits) is False

    # Y too large
    robot_xyz_2 = np.array([5.0, 11.0, 0.0])
    assert inside_xy_limits(robot_xyz_2, limits) is False

def test_inside_xy_limits_outside_both():
    """Test coordinates outside both x and y limits."""
    robot_xyz = np.array([-5.0, 15.0, 0.0])
    limits = (0.0, 10.0, 0.0, 10.0)
    assert inside_xy_limits(robot_xyz, limits) is False

    robot_xyz_2 = np.array([15.0, -5.0, 0.0])
    assert inside_xy_limits(robot_xyz_2, limits) is False

def test_inside_xy_limits_negative_limits():
    """Test with negative coordinate bounds."""
    robot_xyz = np.array([-5.0, -5.0, 0.0])
    limits = (-10.0, 0.0, -10.0, 0.0)
    assert inside_xy_limits(robot_xyz, limits) is True

    robot_xyz_out = np.array([1.0, -5.0, 0.0])
    assert inside_xy_limits(robot_xyz_out, limits) is False

    robot_xyz_out_2 = np.array([-5.0, 1.0, 0.0])
    assert inside_xy_limits(robot_xyz_out_2, limits) is False
