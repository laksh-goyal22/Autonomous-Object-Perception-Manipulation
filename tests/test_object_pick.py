import pytest
from Arm_to_object.object_pick import parse_tag_map

def test_parse_tag_map_valid():
    # Basic happy path
    assert parse_tag_map("16:0,17:1,18:2,19:3") == {16: 0, 17: 1, 18: 2, 19: 3}

    # Happy path with spaces
    assert parse_tag_map(" 16 : 0 , 17:1 ,  18: 2 ") == {16: 0, 17: 1, 18: 2}

    # Trailing commas and empty segments
    assert parse_tag_map("16:0,,17:1,") == {16: 0, 17: 1}

    # Empty string
    assert parse_tag_map("") == {}
    assert parse_tag_map("   ") == {}

def test_parse_tag_map_invalid():
    # Missing colon
    with pytest.raises(ValueError):
        parse_tag_map("16:0,171")

    # Too many colons
    with pytest.raises(ValueError):
        parse_tag_map("16:0:1")

    # Non-integer values
    with pytest.raises(ValueError):
        parse_tag_map("16:A")

    with pytest.raises(ValueError):
        parse_tag_map("B:1")

    # Empty string before or after colon
    with pytest.raises(ValueError):
        parse_tag_map("16:")

    with pytest.raises(ValueError):
        parse_tag_map(":1")
