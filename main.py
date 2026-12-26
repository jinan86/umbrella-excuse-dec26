#!/usr/bin/env python3
"""Write the umbrella excuse entry."""

import os

ENTRY = (
    "I flipped inside out because you bought me for three dollars at a gas "
    "station, then expected me to fight sideways rain and ankle-deep puddles "
    "while you sprinted to a meeting you were already late for."
)


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry length must be between 1 and 200 characters")
    if not text[0].isupper():
        raise ValueError("entry must start with a capital letter")
    if not text.endswith(".") or text.endswith(".."):
        raise ValueError("entry must end with exactly one period")
    if "  " in text:
        raise ValueError("entry must use single spaces")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    text.encode("utf-8", errors="strict")
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError("entry must not contain control characters")
    if text.count(".") != 1:
        raise ValueError("entry must contain exactly one period")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    if not text[0].isalpha():
        raise ValueError("entry must start with a letter")


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
