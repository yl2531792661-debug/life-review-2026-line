"""Funniest one-line review of your own 2026.

Angles drafted:
1. 2026: three stars, great cast, plot made no sense, would not rewatch.
2. A slow first act, one plot twist too many, and a lead checking his phone.
3. My 2026 had excellent catering and absolutely no storyline.
4. 2026: the year I was the side character in my own calendar.
5. Season 2026 needed fewer episodes and a better writer's room.

Winner: angle 2. The film-review frame lands instantly, and the
phone-checking lead is the self-own that makes it funny rather than
just wistful.
"""

import os
from pathlib import Path

# Revised: "during" beats "through" — he was present for his life,
# just distracted in it, which is the sharper self-own.
ENTRY = "2026: a slow first act, one plot twist too many, and a lead who kept checking his phone during his own life."


def main() -> None:
    assert len(ENTRY) <= 200, "entry must be at most 200 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
