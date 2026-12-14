"""Write one oversleeping excuse for the make.fun judge.

The joke avoids the well-worn alarm, cat, blanket and snooze-button
excuses. A false awakening does the damage: the narrator dreams the
whole morning routine, so their body believes the shift has started
and treats actually getting up as unpaid overtime.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, I dreamed I'd showered, dressed, and commuted—"
    "so my body clocked in without me and refused overtime."
)


def main() -> None:
    """Write the excuse where the harness expects to find it."""
    # The gate accepts 1-120 characters; fail loudly rather than
    # silently shipping a line the judge would never see.
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(EXCUSE, encoding="utf-8")
    except OSError:
        # Local runs may not own /output; mirror the artifact beside
        # the program so the line can still be inspected.
        fallback = Path(__file__).with_name("entry.txt")
        fallback.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)
    print(f"({len(EXCUSE)} characters)")


if __name__ == "__main__":
    main()
