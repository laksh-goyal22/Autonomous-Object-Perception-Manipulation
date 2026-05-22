import pytest
from Arm_to_object.object_pick import parse_data_block

def test_parse_data_block_inline():
    yaml_content = "camera_matrix: [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]"
    result = parse_data_block(yaml_content, "camera_matrix", expected=9)
    assert result == [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]

def test_parse_data_block_multiline_data():
    yaml_content = """
camera_matrix:
  rows: 3
  cols: 3
  data: [ 1.0, 0.0, 0.0,
          0.0, 1.0, 0.0,
          0.0, 0.0, 1.0 ]
"""
    result = parse_data_block(yaml_content, "camera_matrix", expected=9)
    assert result == [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]

def test_parse_data_block_scientific_notation():
    yaml_content = "dist_coeffs: [1.23e-04, -5.67E+08, 9.0e10, 0.0]"
    result = parse_data_block(yaml_content, "dist_coeffs", expected=4)
    assert result == [1.23e-4, -5.67e8, 9.0e10, 0.0]

def test_parse_data_block_missing_key():
    yaml_content = "camera_matrix: [1.0, 0.0, 0.0]"
    with pytest.raises(ValueError, match="Cannot find 'dist_coeffs' data in calibration YAML"):
        parse_data_block(yaml_content, "dist_coeffs")

def test_parse_data_block_incorrect_length():
    yaml_content = "camera_matrix: [1.0, 0.0]"
    with pytest.raises(ValueError, match="Expected 9 values for 'camera_matrix', got 2"):
        parse_data_block(yaml_content, "camera_matrix", expected=9)

def test_parse_data_block_no_expected():
    yaml_content = "some_list: [1, 2, 3]"
    result = parse_data_block(yaml_content, "some_list")
    assert result == [1.0, 2.0, 3.0]
