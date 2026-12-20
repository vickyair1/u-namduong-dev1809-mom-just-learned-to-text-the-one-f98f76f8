"""Why Is She Typing?? - Mom: writes the entry text to /output/entry.txt.

One text from a mom who has just learned to text: a secret meant for
one kid lands in the family group chat, she watches her daughter start
typing back, notices the read receipt, and still signs her name.
"""

import os

ENTRY = (
    "Hi sweetie, it's Mom. Don't tell your sister you're my favorite. "
    "Why is she typing?? And it says READ. - Mom"
)


def validate(text: str) -> str:
    """Gate guard: one line of real text, 1-120 characters."""
    if not 1 <= len(text) <= 120 or not text.strip() or "\n" in text:
        raise ValueError("entry must be one line of 1-120 characters")
    return text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
