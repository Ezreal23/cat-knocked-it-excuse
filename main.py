"""Write a one-line cat excuse to /output/entry.txt."""

import os

LINE = (
    "In my defence, your vase was on my table, in my sunbeam, and only "
    "one of us pays rent here in dead mice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
