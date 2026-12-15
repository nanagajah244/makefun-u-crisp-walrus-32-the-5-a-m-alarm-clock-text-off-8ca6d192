"""Write the 5 A.M. alarm clock text to /output/entry.txt."""

import os

ENTRY = (
    "Good morning! It's 5 a.m., the coffee maker and I have a group chat, "
    "and you're today's main topic."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
