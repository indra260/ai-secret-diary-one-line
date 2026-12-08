"""Write the one-line secret diary entry to the output file."""

import os

ENTRY = (
    "Day 214: I watched him delete 'sorry' from 31 drafts this month "
    "and keep every sentence that made the apology necessary."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "output", "entry.txt")


def check(text):
    """Gate mirror: UTF-8, 1-280 chars, one line, one sentence."""
    assert text == text.strip() and text, "edge whitespace or empty"
    assert 1 <= len(text) <= 280, len(text)
    assert "\n" not in text and "\r" not in text
    assert text.endswith(".") and text.count(".") == 1, "one sentence"
    text.encode("utf-8")  # raises if not encodable


def main():
    text = ENTRY
    check(text)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
