import pytest
import numpy as np

from Camera_Caliberation.Camera_caliberation import make_object_points

def test_make_object_points_shape():
    board_size = (7, 5)
    square_size = 0.047
    objp = make_object_points(board_size, square_size)
    assert objp.shape == (35, 3), f"Expected shape (35, 3), got {objp.shape}"
    assert objp.dtype == np.float32, f"Expected dtype np.float32, got {objp.dtype}"

def test_make_object_points_values():
    board_size = (2, 2)
    square_size = 1.0
    objp = make_object_points(board_size, square_size)

    expected_objp = np.array([
        [0., 0., 0.],
        [1., 0., 0.],
        [0., 1., 0.],
        [1., 1., 0.]
    ], dtype=np.float32)

    np.testing.assert_array_almost_equal(objp, expected_objp)

def test_make_object_points_zero_size():
    board_size = (0, 0)
    square_size = 0.047
    objp = make_object_points(board_size, square_size)
    assert objp.shape == (0, 3), f"Expected shape (0, 3), got {objp.shape}"

def test_make_object_points_single_point():
    board_size = (1, 1)
    square_size = 0.047
    objp = make_object_points(board_size, square_size)
    assert objp.shape == (1, 3), f"Expected shape (1, 3), got {objp.shape}"
    expected_objp = np.array([[0., 0., 0.]], dtype=np.float32)
    np.testing.assert_array_almost_equal(objp, expected_objp)

def test_make_object_points_different_square_size():
    board_size = (2, 2)
    square_size = 0.5
    objp = make_object_points(board_size, square_size)

    expected_objp = np.array([
        [0., 0., 0.],
        [0.5, 0., 0.],
        [0., 0.5, 0.],
        [0.5, 0.5, 0.]
    ], dtype=np.float32)

    np.testing.assert_array_almost_equal(objp, expected_objp)
