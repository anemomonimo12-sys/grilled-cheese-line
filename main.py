"""One-line recipe for the perfect grilled cheese sandwich.

Writes the single-sentence entry to /output/entry.txt, as the
competition gate requires (UTF-8, 1-200 characters, one sentence).
"""

import os

ENTRY = (
    "Mayo edge-to-edge on 2 thick sourdough outsides, dust with Parmesan, "
    "fill to edges with 35g each grated sharp cheddar and Gruyère, "
    "cook low in dry skillet 3 min/side till deep golden, rest 1 min."
)
OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def write_entry(entry: str = ENTRY, output_dir: str = OUTPUT_DIR) -> str:
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
