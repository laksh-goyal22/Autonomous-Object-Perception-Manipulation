import numpy as np
import pytest
from Arm_to_object.object_pick import camera_to_robot

def test_camera_to_robot_identity():
    camera_point_m = np.array([1.0, 2.0, 3.0])
    R = np.eye(3)
    t = np.array([10.0, 20.0, 30.0])

    result = camera_to_robot(camera_point_m, R, t)

    expected = np.array([1010.0, 2020.0, 3030.0])
    np.testing.assert_array_almost_equal(result, expected)

def test_camera_to_robot_rotation():
    camera_point_m = [1.0, 0.0, 0.0]
    # Rotate 90 degrees around Z axis
    R = np.array([
        [0.0, -1.0, 0.0],
        [1.0,  0.0, 0.0],
        [0.0,  0.0, 1.0]
    ])
    t = np.array([0.0, 0.0, 0.0])

    result = camera_to_robot(camera_point_m, R, t)

    expected = np.array([0.0, 1000.0, 0.0])
    np.testing.assert_array_almost_equal(result, expected)

def test_camera_to_robot_input_types():
    # Test with lists instead of numpy arrays
    camera_point_m = [0.5, -0.5, 1.0]
    R = np.eye(3)
    t = [0.0, 0.0, 0.0]

    result = camera_to_robot(camera_point_m, R, t)

    expected = np.array([500.0, -500.0, 1000.0])
    np.testing.assert_array_almost_equal(result, expected)

def test_camera_to_robot_different_shapes():
    # Test with a column vector (3, 1)
    camera_point_m = np.array([[1.0], [2.0], [3.0]])
    R = np.eye(3)
    t = np.array([0.0, 0.0, 0.0])

    result = camera_to_robot(camera_point_m, R, t)

    expected = np.array([1000.0, 2000.0, 3000.0])
    np.testing.assert_array_almost_equal(result, expected)

def test_camera_to_robot_invalid_shape():
    camera_point_m = np.array([1.0, 2.0]) # Only 2 elements
    R = np.eye(3)
    t = np.array([0.0, 0.0, 0.0])

    with pytest.raises(ValueError):
        camera_to_robot(camera_point_m, R, t)
