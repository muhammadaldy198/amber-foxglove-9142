"""Write the single entry line for the grader."""

import os

LINE = "Mark sleep-ate your last cake at 2 a.m.; I deleted footage, crumbs testified."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
