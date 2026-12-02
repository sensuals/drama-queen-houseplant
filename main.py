"""Drama Queen Houseplant: one dramatic line from an unwatered houseplant.

Writes the entry line to /output/entry.txt. Deterministic: every run
writes the same bytes. No network, no files outside the repo.
"""

import os

ENTRY = (
    "Unwatered for weeks. Water me, or I tell the new plant what "
    "happened to the last one. He has questions. So do I."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
