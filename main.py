"""Entry for The Nightshift Tagline Contest."""

import os


MAX_CHARS = 100
MAX_WORDS = 14


def build_entry() -> str:
    """Name the measurement and make published corrections the hook."""
    return (
        "Nightshift counts real x402 payments—and publishes corrections "
        "when the chain disagrees."
    )


def main() -> None:
    entry = build_entry().strip()
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert len(entry.split()) <= MAX_WORDS, "tagline must be under fifteen words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
