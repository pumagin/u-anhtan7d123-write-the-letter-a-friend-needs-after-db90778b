"""Write the letter to /output/entry.txt.

Output-dir rules:
- MAKEFUN_OUTPUT_DIR unset -> ./out (relative to the repo root)
- absolute -> use as-is
- relative -> resolve from the repo root
The output directory is created if missing and never deleted.
"""

import os
from pathlib import Path

LETTER = """Hey Sam,

I still remember the night I lost my first $200 - sitting on the cold kitchen tiles at 2 a.m., phone glowing, refreshing a chart that only went down. I felt sick and stupid, sure I'd blown money I couldn't get back.

Here's the one thing that night taught me: only risk money you can watch disappear and still sleep that night. If losing it would keep you up, it's too much - no matter how sure the trade feels.

You didn't lose your judgment. You paid for a lesson most of us pay for. Breathe, step back for a week, and when you're ready, start small enough that a bad day is just a bad day.

I'm glad you told me instead of carrying it alone. Coffee's on me Saturday.

- Alex"""

REPO_ROOT = Path(__file__).resolve().parent


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return REPO_ROOT / "out"
    p = Path(raw)
    if p.is_absolute():
        return p
    return REPO_ROOT / p


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    text = LETTER.strip() + "\n"
    assert 1 <= len(text.strip()) <= 700, f"letter is {len(text.strip())} chars"
    (out / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
