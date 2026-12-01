"""The Funniest Gym Excuse — one-line entry.

Writes a single excuse for skipping the gym today to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run.
Standard library only.
"""

from pathlib import Path

ENTRY = (
    "Skipped leg day \u2014 my calves filed a workplace injury claim "
    "after yesterday's stairs and HR told me to rest pending review."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry must not be blank")
    if len(line) != len(ENTRY):
        raise SystemExit("entry must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # write_text with no newline appended: the file holds exactly the line
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
