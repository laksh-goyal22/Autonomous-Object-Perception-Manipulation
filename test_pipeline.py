import sys
from unittest.mock import MagicMock

# Mock dependencies
sys.modules['cv2'] = MagicMock()
sys.modules['cv2.aruco'] = MagicMock()
sys.modules['numpy'] = MagicMock()
sys.modules['yaml'] = MagicMock()
sys.modules['requests'] = MagicMock()
sys.modules['pyttsx3'] = MagicMock()
sys.modules['base64'] = MagicMock()
sys.modules['ollama'] = MagicMock()
sys.modules['ultralytics'] = MagicMock()
sys.modules['xarm.wrapper'] = MagicMock()
sys.modules['pyrealsense2'] = MagicMock()

import automated_pipeline_v5 as pl

def test_load_calibration_corrupt_file(tmp_path, monkeypatch):
    import os
    calib_file = tmp_path / "workspace_calibration.yaml"
    calib_file.write_text("corrupt: [ yaml }")
    monkeypatch.setattr(pl, 'CALIB_FILE', str(calib_file))

    import yaml
    yaml.safe_load.side_effect = Exception("Parse Error")

    state = pl.PipelineState()
    import logging
    # Test that loading calibration doesn't raise an exception silently but returns {}
    res = state.load_calibration()
    assert res == {}

if __name__ == "__main__":
    import pytest
    sys.exit(pytest.main(["-v", "test_pipeline.py"]))
