"""Simple utilities for My Draft App."""

def analyze_text(text: str) -> dict:
    """Analyze the provided text and return simple metrics.

    Returns a dict with `words`, `chars`, and `reversed` sample.
    """
    if text is None:
        text = ""
    words = text.split()
    return {
        "words": len(words),
        "chars": len(text),
        "reversed": " ".join(reversed(words))
    }


def main():
    """CLI entrypoint for manual testing."""
    import sys

    if len(sys.argv) > 1:
        input_text = " ".join(sys.argv[1:])
    else:
        input_text = input("Enter text to analyze: ")

    result = analyze_text(input_text)
    print("Analysis:")
    print(result)


if __name__ == "__main__":
    main()
