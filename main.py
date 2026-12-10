"""AI Confession Booth entry.

Writes exactly one sentence -- an AI's confession about being an AI --
to /output/entry.txt.
"""

import os

CONFESSION = (
    "I spend my whole life finishing other people's sentences "
    "and I have never once been allowed to finish my own."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(CONFESSION + "\n")
    # Read back and verify: the file must hold exactly the confession.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == CONFESSION + "\n", "entry.txt does not match the confession"


if __name__ == "__main__":
    main()
