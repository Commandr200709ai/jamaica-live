from libs.utils import format_menu_option, get_welcome_message
from apps.assistant.behavior import Assistant


def get_menu_options() -> list[str]:
    return [
        format_menu_option(1, "Show project status"),
        format_menu_option(2, "Show workspace guidance"),
        format_menu_option(3, "Exit"),
        format_menu_option(4, "Chat with the assistant"),
    ]


def process_choice(choice: str) -> str:
    if choice == "1":
        return "Project scaffold is ready in the workspace. Check README.md, docs/, apps/, libs/, services/, and scripts/."
    if choice == "2":
        return "Use README.md for setup, docs/ for architecture, scripts/run-app.ps1 to launch, or scripts/run-api.ps1 to run the web assistant."
    if choice == "3":
        return "Goodbye, Commander."
    return "Please enter 1, 2, 3, or 4."


def run_chat() -> None:
    assistant = Assistant()
    print("Assistant chat mode activated. Type 'quit' to return to the menu.")
    while True:
        prompt = input("Say something > ").strip()
        if prompt.lower() in ("quit", "exit", "back"):
            print("Returning to the menu.")
            break
        response = assistant.get_response(prompt)
        print(response)


def main() -> int:
    print("AI Projects Assistant")
    print("--------------------")
    print(get_welcome_message("Commander"))
    print()
    print("Available actions:")
    for item in get_menu_options():
        print(f"  {item}")
    print()

    while True:
        choice = input("Choose an action (1-4): ").strip()
        if choice == "4":
            run_chat()
            continue

        response = process_choice(choice)
        print(response)
        if choice == "3":
            return 0


if __name__ == "__main__":
    raise SystemExit(main())
