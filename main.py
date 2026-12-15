"""Write the one-line entry for The Honest Excuse bounty."""

from pathlib import Path

ENTRY = (
    "Sorry it's late: Tuesday went to meetings about this deadline, "
    "Wednesday to recovering from them, and today to doing the work "
    "— it's done, just not by the calendar we pretended was real."
)

# One line, and short enough to read in a single breath.
MAX_CHARS = 200
MAX_WORDS = 40


def write_entry() -> Path:
    """Write ENTRY to /output/entry.txt, falling back to ./output/."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, over {MAX_CHARS}"
    words = len(ENTRY.split())
    assert words <= MAX_WORDS, f"entry is {words} words, over {MAX_WORDS}"
    written = write_entry()
    # Round-trip check: what landed on disk is exactly the entry line.
    assert written.read_text(encoding="utf-8") == ENTRY + "\n"
    print(ENTRY)


if __name__ == "__main__":
    main()
