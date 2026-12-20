"""The Funniest Text Your Dog Would Send You.

Writes one line (at most 160 characters) to /output/entry.txt:
the text a dog sends after an afternoon of unauthorized
neighborhood diplomacy, in which the owner discovers he is
not even the dog's favorite family anymore.
"""

import os
import tempfile

# Lowercase, because paws. The ranking is the joke; the pool
# and the ham are the evidence; "step it up" is the demand.
TEXT = (
    "u left the gate open so i visited 14 houses. i now have 14 families "
    "and u are ranked 9th. the lady at #1 has a pool AND ham. step it up."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Return the text unchanged, or raise if it breaks the gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the line atomically so a partial file is never graded."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def main() -> None:
    text = validate(TEXT)
    write_entry(text)
    print(text)
    print(f"({len(text)} characters, written to {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
