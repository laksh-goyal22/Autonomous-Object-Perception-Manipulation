import pytest
from Arm_to_object.object_pick import clamp

def test_clamp():
    # Value inside range
    assert clamp(5, 1, 10) == 5

    # Value below range
    assert clamp(0, 1, 10) == 1

    # Value above range
    assert clamp(15, 1, 10) == 10

    # Value equals low
    assert clamp(1, 1, 10) == 1

    # Value equals high
    assert clamp(10, 1, 10) == 10

    # Negative numbers
    assert clamp(-5, -10, 0) == -5
    assert clamp(-15, -10, 0) == -10
    assert clamp(5, -10, 0) == 0

    # Float values
    assert clamp(5.5, 1.1, 10.1) == 5.5
    assert clamp(0.5, 1.1, 10.1) == 1.1
    assert clamp(15.5, 1.1, 10.1) == 10.1
