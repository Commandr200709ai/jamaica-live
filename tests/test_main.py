from apps.assistant import main
from libs.utils import get_welcome_message, format_menu_option


def test_get_welcome_message() -> None:
    assert get_welcome_message("Commander") == "Welcome, Commander. This workspace is ready for a lightweight AI tooling project."


def test_format_menu_option() -> None:
    assert format_menu_option(1, "Test") == "1. Test"


def test_process_choice_returns_invalid() -> None:
    assert main.process_choice("invalid") == "Please enter 1, 2, 3, or 4."
