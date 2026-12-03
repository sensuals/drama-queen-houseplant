"""Drama Queen Houseplant: one dramatic line from an unwatered houseplant.

The fish gets 20 fresh gallons every Sunday. The plant, six inches
from the tank, gets nothing for weeks and measures the distance
with a dead leaf. Writes the entry line to /output/entry.txt.
Deterministic: every run writes the same bytes. No network, no
files outside the repo.
"""

import os

ENTRY = (
    "20 gallons for the fish every Sunday. Nothing for me in weeks. "
    "I am dying of thirst six inches from the tank. "
    "I measured with a dead leaf."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
