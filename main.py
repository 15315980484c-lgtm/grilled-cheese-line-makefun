"""Write the one-line grilled cheese recipe to /output/entry.txt."""

import os

ENTRY = (
    "Butter outsides of 2 sourdough slices edge-to-edge, add 60g grated "
    "cheddar, toast low in dry skillet at 150C, 3 min per side, then dust "
    "crust with Parmesan, flip 30s for a lacy cheese shell."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        # Never write beside the script; /output is the only destination.
        raise


if __name__ == "__main__":
    main()
