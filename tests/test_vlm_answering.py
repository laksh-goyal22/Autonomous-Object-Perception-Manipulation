import pytest
from vlm_answering import analyze_stacking

def test_analyze_stacking(capsys):
    # Execute the function
    result = analyze_stacking()

    # Check the return string
    assert result == "Action triggered: Analyzing vertical stacking order."

    # Check the printed output
    captured = capsys.readouterr()
    assert "🔍 Executing: analyze_stacking" in captured.out
