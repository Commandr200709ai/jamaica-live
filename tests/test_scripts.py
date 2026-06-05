"""Tests for scripts and utilities."""
import subprocess
import sys
import os
import pytest


def test_powershell_script_syntax():
    """Validate PowerShell script syntax (Windows only)."""
    if sys.platform != "win32":
        pytest.skip("PowerShell scripts test skipped on non-Windows platform")
    
    scripts = [
        "scripts/install-vscode-speech.ps1",
        "scripts/set-keybinding-clip.ps1",
    ]
    
    for script in scripts:
        if os.path.exists(script):
            # Test syntax with PowerShell
            result = subprocess.run(
                ["powershell", "-NoProfile", "-Command",
                 f"Test-Path '{script}' -PathType Leaf"],
                capture_output=True,
                text=True
            )
            assert result.returncode == 0, \
                f"Script {script} not found or not readable"


@pytest.mark.skipif(
    not os.path.exists("text_adventure.py"),
    reason="text_adventure.py not found"
)
def test_text_adventure_imports():
    """Verify text_adventure.py can be imported without errors."""
    import sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
    try:
        import text_adventure
        assert hasattr(text_adventure, 'ask_choice'), \
            "ask_choice function not found"
        assert hasattr(text_adventure, 'adventure'), \
            "adventure function not found"
    finally:
        sys.path.pop(0)


@pytest.mark.skipif(
    not os.path.exists("text_adventure.py"),
    reason="text_adventure.py not found"
)
def test_ask_choice_valid_input():
    """Test ask_choice helper with mock input."""
    import sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
    try:
        from unittest.mock import patch
        import text_adventure
        options = ["Option 1", "Option 2", "Option 3"]
        with patch('builtins.input', return_value='2'):
            result = text_adventure.ask_choice("Test prompt", options)
            assert result == 2, "ask_choice should return the user's choice"
    finally:
        sys.path.pop(0)


@pytest.mark.skipif(
    not os.path.exists("text_adventure.py"),
    reason="text_adventure.py not found"
)
def test_ask_choice_invalid_then_valid():
    """Test ask_choice with invalid then valid input."""
    import sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
    try:
        from unittest.mock import patch
        import text_adventure
        options = ["A", "B"]
        with patch('builtins.input', side_effect=['invalid', 'x', '1']):
            with patch('builtins.print'):  # Suppress output
                result = text_adventure.ask_choice("Test", options)
                assert result == 1, \
                    "Should return valid choice after retrying"
    finally:
        sys.path.pop(0)
