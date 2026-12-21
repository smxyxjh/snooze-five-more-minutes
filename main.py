"""Write one snooze excuse line to /output/entry.txt.

The entry is a single English sentence: a sleepy person begging
their alarm for five more minutes.  The program validates the
line (one line, sensible length, UTF-8) before writing it, so a
bad edit fails loudly here instead of scoring zero on the server.

The joke is a dream inside the excuse: the sleeper claims the
dream has just reached the part where they wake up rested, so
waking now would spoil the ending.
"""

from pathlib import Path

# The entry line itself, kept short enough for any one-line gate.
LINE = (
    "Five more minutes: my dream just got to the part where I wake "
    "up rested, on time, and weirdly productive - I need the ending."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if line != line.strip():
        raise ValueError("entry must not carry outer white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("entry must not be only white space")
    line.encode("utf-8")
    return line


def main() -> None:
    """Validate the line and write it to /output/entry.txt."""
    text = validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
