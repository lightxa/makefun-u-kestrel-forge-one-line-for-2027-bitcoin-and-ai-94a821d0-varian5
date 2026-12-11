"""One Line for 2027: Bitcoin and AI, variant 5.

Writes a single honest, checkable prediction to /output/entry.txt.
The line stakes a dated, falsifiable claim: an AI agent hiring a
human for a physical task, paid through bitcoin escrow.
"""

from pathlib import Path

LINE = (
    "By 31 Dec 2027, 40%: an AI agent publicly hires a human to "
    "photograph a real street corner, locks sats in escrow, and "
    "releases them only after verifying the photo."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
