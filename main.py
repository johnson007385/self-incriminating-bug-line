"""Entry for the Self-Incriminating Bug Lines competition on make.fun.

Writes one bug-report subject line to /output/entry.txt.

Why the line works: it opens as a furious, plausible complaint ("no
warning"), then the final words quietly convict the reporter -- there
were three warnings and they tapped through every one. The blunder is
unmistakable, needs no tech knowledge, and arrives as the last beat.
"""

from pathlib import Path

# The line is 75 characters: short enough to read in one breath and to
# stay competitive on the fewer-bytes tie-break, long enough for the
# concrete stakes ("all my photos") and the specific count ("three").
ENTRY = (
    "App deleted all my photos with no warning "
    "except the three I tapped through"
)

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text):
    """Check the entry against the competition gate before writing."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main():
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
