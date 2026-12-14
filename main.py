"""Five extra minutes is never really five extra minutes.

This entry treats the snooze bargain as paperwork: a short
negotiation, fine print nobody reads, and a signature that
only becomes visible two hours too late.
"""

import os

LINE = "I heard the 6:30 alarm, negotiated five more minutes with myself, and woke to find I'd signed a two-hour contract."


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    # Read the fine print before snoozing; the term is two hours.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
