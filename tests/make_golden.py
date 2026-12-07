"""Regenerate the golden .ass files in tests/golden/.

Run from the repo root:  python tests/make_golden.py
Only run this when the ASS output has changed on purpose, and review
the git diff before committing.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from reel_captions_ass import build_ass, list_styles  # noqa: E402
from test_captions import SAMPLE  # noqa: E402

if __name__ == "__main__":
    golden = Path(__file__).parent / "golden"
    golden.mkdir(exist_ok=True)
    for style in list_styles():
        (golden / f"{style}.ass").write_text(
            build_ass(SAMPLE, style=style), encoding="utf-8")
        print(f"wrote {style}.ass")
