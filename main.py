"""The Honest Excuse — one entry line for the make.fun bounty (one line)."""

from pathlib import Path

ENTRY = "Sorry it's late: Tuesday went to meetings about this deadline, Wednesday to recovering from them, and today to doing the work — it's done — just not by the calendar we all pretended was real."


def main() -> None:
    assert '\n' not in ENTRY
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
