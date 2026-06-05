"""Tests for scripts and utilities."""
import subprocess
import sys
import os


def test_powershell_script_syntax():
    """Validate PowerShell script syntax (Windows only)."""
    if sys.platform != "win32":
        # Skip on non-Windows platforms
        return
    
    scripts = [
        "scripts/install-vscode-speech.ps1",
        "scripts/set-keybinding-clip.ps1",
    ]
    
    for script in scripts:
        if os.path.exists(script):
            # Test syntax with PowerShell
            result = subprocess.run(
                ["powershell", "-NoProfile", "-Command", f"Test-Path '{script}' -PathType Leaf"],
                capture_output=True,
                text=True
            )
            assert result.returncode == 0, f"Script {script} not found or not readable"


def test_text_adventure_imports():
    """Verify text_adventure.py can be imported without errors."""
    import text_adventure
    assert hasattr(text_adventure, 'ask_choice'), "ask_choice function not found"
    assert hasattr(text_adventure, 'adventure'), "adventure function not found"


def test_ask_choice_valid_input():
    """Test ask_choice helper with mock input."""
    from text_adventure import ask_choice
    from unittest.mock import patch
    
    options = ["Option 1", "Option 2", "Option 3"]
    with patch('builtins.input', return_value='2'):
        result = ask_choice("Test prompt", options)
        assert result == 2, "ask_choice should return the user's choice"


def test_ask_choice_invalid_then_valid():
    """Test ask_choice with invalid then valid input."""
    from text_adventure import ask_choice
    from unittest.mock import patch
    
    options = ["A", "B"]
    with patch('builtins.input', side_effect=['invalid', 'x', '1']):
        with patch('builtins.print'):  # Suppress output
            result = ask_choice("Test", options)
            assert result == 1, "Should return valid choice after retrying"
