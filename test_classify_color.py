import cv2
import numpy as np
import pytest
from visualize_and_pick import classify_color

def test_classify_color_none():
    """Test when input is None."""
    color, score = classify_color(None)
    assert color == "unknown"
    assert score == 0.0

def test_classify_color_empty_array():
    """Test when input is an empty array."""
    img = np.array([])
    color, score = classify_color(img)
    assert color == "unknown"
    assert score == 0.0

def test_classify_color_yellow():
    """Test with a purely yellow image block."""
    # BGR for yellow is (0, 255, 255)
    img = np.full((10, 10, 3), (0, 255, 255), dtype=np.uint8)
    color, score = classify_color(img)
    assert color == "yellow"
    assert score == 1.0

def test_classify_color_green():
    """Test with a purely green image block."""
    # BGR for green is (0, 255, 0)
    img = np.full((10, 10, 3), (0, 255, 0), dtype=np.uint8)
    color, score = classify_color(img)
    assert color == "green"
    assert score == 1.0

def test_classify_color_blue():
    """Test with a purely blue image block."""
    # BGR for blue is (255, 0, 0)
    img = np.full((10, 10, 3), (255, 0, 0), dtype=np.uint8)
    color, score = classify_color(img)
    assert color == "blue"
    assert score == 1.0

def test_classify_color_unknown():
    """Test with a color not in COLOR_RANGES (e.g., pure red)."""
    # BGR for red is (0, 0, 255)
    img = np.full((10, 10, 3), (0, 0, 255), dtype=np.uint8)
    color, score = classify_color(img)
    assert color == "unknown"
    assert score == 0.0

def test_classify_color_low_confidence():
    """Test when a color is detected but the score is below the 0.1 threshold."""
    # Create an image that is 95% red (unknown) and 5% yellow
    img = np.full((100, 100, 3), (0, 0, 255), dtype=np.uint8) # pure red
    img[0:5, 0:100] = (0, 255, 255) # 500 pixels of yellow out of 10000 = 5% = 0.05

    color, score = classify_color(img)
    assert color == "unknown"
    assert score == 0.05
