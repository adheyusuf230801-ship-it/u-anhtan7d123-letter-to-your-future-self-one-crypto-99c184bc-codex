"""Letter to Your Future Self: One Crypto Lesson, with a 1–500 character gate."""

from os import environ
from pathlib import Path


LETTER = (
    'Dear future me,\n\n'
    'Remember holding the dead phone against your cheek, hoping for warmth? '
    'Our 0.4 ETH is still in that wallet. It took eleven Saturday shifts to buy. '
    "We can see it; we can't spend it. The seed I'd written down didn't restore it. "
    "I'd checked the balance every night, never the backup. Now I restore each new "
    "wallet from its paper backup before putting money in. If you've forgotten "
    'the price of ETH, remember the Saturdays.\n\n'
    'Me'
)


if __name__ == "__main__":
    if not 1 <= len(LETTER) <= 500:
        raise ValueError("Letter must be 1–500 characters.")
    output_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")
