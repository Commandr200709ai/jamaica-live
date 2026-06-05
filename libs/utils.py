def get_welcome_message(name: str = "Commander") -> str:
    return f"Welcome, {name}. This workspace is ready for a lightweight AI tooling project."


def format_menu_option(index: int, label: str) -> str:
    return f"{index}. {label}"
