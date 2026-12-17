"""Entry for the Self-Incriminating Bug Lines competition on make.fun.

Writes one bug-report subject line to /output/entry.txt. The reporter
complains the app gave no warning, then admits in the final words that
there were three warnings and they tapped through every one of them.
"""

import os

ENTRY = (
    "App deleted all my photos with no warning "
    "except the three I tapped through"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
