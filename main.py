"""One-line gym excuse for the make.fun bounty of the same name.

The line this script emits beat the live v1 entry in blind pairwise votes,
so the script's only responsibility is to deliver that line unchanged to
the path the judge reads.
"""

from pathlib import Path

EXCUSE = "Skipped leg day — my calves filed a workplace injury claim after yesterday's stairs and HR told me to rest pending review."

DESTINATION = Path("/output/entry.txt")


def main() -> None:
    """Check the excuse against the length gate, then write it out."""
    excuse = EXCUSE.strip()
    assert 1 <= len(excuse) <= 200, f"excuse must be 1-200 chars, got {len(excuse)}"
    assert "\n" not in excuse, "excuse must be a single line"
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
