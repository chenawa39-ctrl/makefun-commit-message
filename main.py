"""Commit Message entry: writes a one-sentence git commit message to /output/entry.txt."""

import os

LINE = "fix(prod): Monday deploy died because the Friday hotfix and the Monday hotfix met in the merge queue, neither one blinked, and prod took the hit"


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
