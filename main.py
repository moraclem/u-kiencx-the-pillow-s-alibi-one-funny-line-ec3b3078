"""The Pillow's Alibi: one funny line, spoken by the pillow itself.

The pillow does not deny holding its owner down past the alarm.
It argues seniority: six hundred nights of cheek against dent
outrank a boss who only borrows the man by day.
"""

import os

LINE = (
    "I pressed your cheek flat through the 7:00 alarm till 7:37 "
    "so your boss learns what 600 nights taught me: "
    "he rents you, I keep the head."
)


def write_entry():
    """Write the line to /output/entry.txt, falling back to ./output."""
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(LINE)}")
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main():
    path = write_entry()
    print(LINE)
    print(f"{len(LINE)} characters -> {path}")


if __name__ == "__main__":
    main()
