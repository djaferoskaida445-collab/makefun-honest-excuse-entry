"""make.fun bounty entry: The Honest Excuse."""

import os

ENTRY = "Sorry it's late: Tuesday went to meetings about this deadline, Wednesday to recovering from them, and today to doing the work — it's done, just not by the calendar we pretended was real."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
