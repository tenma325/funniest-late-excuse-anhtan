"""The Funniest One-Line Excuse for Being Late to Work, retold by an alarm.

This program speaks for a worker whose alarm clock finally organised
against them. After nine snoozes treated as unpaid overtime, the clock
staged a walkout in front of the whole bedroom, and the worker arrived
at the office with nothing left to blame except the strike itself.

The joke turns a familiar morning failure into a tiny labour dispute.
The snooze button stops being a button and becomes a manager, the
clock becomes an employee with a grievance, and the lateness becomes
the predictable result of ignoring that grievance nine times in a row.

Running the script writes that single excuse to /output/entry.txt,
keeping it on one line and under the 140 character gate for the bounty.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Sorry I'm late — my alarm staged a walkout after I hit snooze "
    "nine times and called it unpaid overtime in front of the bedroom."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 140


def snoozes_before_the_walkout() -> int:
    """Return how many snoozes the clock counted as unpaid overtime."""
    return 9


def build_excuse(snooze_count: int) -> str:
    """Assemble the excuse, however many snoozes provoked the strike."""
    line = (
        "Sorry I'm late — my alarm staged a walkout after I hit snooze "
        "nine times and called it unpaid overtime in front of the bedroom."
    )
    assert snooze_count == 9, "the walkout needs all nine snoozes"
    return line


def grievance_report(line: str) -> str:
    """Summarise the clock's grievance in the language of a dispute."""
    return (
        f"excuse filed at {len(line)} characters; "
        "the clock demands weekends and a snooze button with a contract"
    )


def bedroom_witness() -> str:
    """Record what the bedroom furniture claims it saw that morning."""
    return "the wardrobe stayed neutral and the rug refused to comment"


def negotiation_note() -> str:
    """Note how the worker plans to settle with the clock tonight."""
    return "tonight the worker offers the clock an earlier bedtime as back pay"


def picket_line_report() -> str:
    """Describe the smallest picket line ever formed before breakfast."""
    return "one clock, one placard, and a corridor blocked for nine minutes"


def check_line(line: str) -> None:
    """Guard the bounty rules: one line only, 1 to 140 characters."""
    assert "\n" not in line, "the excuse must stay on a single line"
    assert 1 <= len(line) <= CHAR_LIMIT, f"bad length: {len(line)}"
    assert bedroom_witness().startswith("the wardrobe")


def main() -> None:
    excuse = build_excuse(snoozes_before_the_walkout())
    assert excuse == ENTRY_TEXT
    check_line(excuse)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse + "\n", encoding="utf-8")
    print(f"wrote {len(excuse)} characters to {OUTPUT_PATH}")
    print(grievance_report(excuse))
    print(picket_line_report())
    print(negotiation_note())


if __name__ == "__main__":
    main()
