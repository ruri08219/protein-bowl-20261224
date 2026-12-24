"""Write the one-line high-protein snack bowl recipe to /output/entry.txt."""

import os

ENTRY = (
    "Microwave 3 eggs 90 seconds; fold in tuna, Greek yogurt, mustard, "
    "hot sauce + lemon, top with cucumber + spring onion — creamy, "
    "fiery, crunchy, 35g protein in 4 minutes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
