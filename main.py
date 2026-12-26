"""Umbrella excuse entry for make.fun competition.

Writes the final one-sentence entry to /output/entry.txt, falling back to
./entry.txt when /output is not writable. Standard library only, offline,
deterministic.
"""

import os

ENTRY = (
    "I flipped inside out because you bought me for three dollars at a gas "
    "station, then expected me to fight sideways rain and ankle-deep puddles "
    "while you sprinted to a meeting you were already late for."
)


def validate(entry):
    """Check the entry satisfies every competition constraint."""
    assert isinstance(entry, str), "entry must be a string"
    assert entry.strip() != "", "entry must not be whitespace only"
    assert 1 <= len(entry) <= 200, "entry must be 1-200 characters"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry == entry.strip(), "no leading/trailing whitespace"
    assert all(ord(c) >= 32 and ord(c) != 127 for c in entry), (
        "no control characters"
    )
    assert entry.encode("utf-8").decode("utf-8") == entry, "UTF-8 round-trip"
    assert entry.endswith("."), "entry must end with a period"
    assert entry.count(".") == 1, "exactly one sentence, one period at end"
    assert entry[0].isupper(), "first letter must be capital"
    assert "  " not in entry, "single spaces only"
    assert not entry.endswith(" ."), "no space before final period"
    assert " ." not in entry, "no space before period"
    return True


def main():
    validate(ENTRY)
    payload = ENTRY + "\n"
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
