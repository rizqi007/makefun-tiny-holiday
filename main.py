"""Invent one tiny holiday worth celebrating today."""

import os


HOLIDAY = (
    "Pocket Lint Liberation Day: empty one pocket, crown the "
    "fluffiest lint, then set it free in the nearest bin."
)


def main():
    entry = HOLIDAY.strip()
    print(entry)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(entry + "\n")
    except OSError as exc:
        print(f"Could not write /output/entry.txt: {exc}")


if __name__ == "__main__":
    main()
