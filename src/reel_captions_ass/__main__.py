"""Command line: reel-captions-ass words.json --style pop --out out/

``words.json`` is a JSON list of ``{"word", "start", "end"}`` dicts,
in faster-whisper format. Writes ``captions.ass`` and ``captions.srt``
into the output directory. Add ``--burn video.mp4`` to burn the .ass
into a video with ffmpeg (ffmpeg must be on PATH).
"""

import argparse
import json
import sys
from pathlib import Path

from .captions import burn_captions, list_styles, write_captions


def main(argv=None):
    p = argparse.ArgumentParser(prog="reel-captions-ass",
                                description=__doc__)
    p.add_argument("words", type=Path,
                   help="JSON file: list of {word, start, end} dicts")
    p.add_argument("--style", default="pop", choices=list_styles(),
                   help="caption style (default: pop)")
    p.add_argument("--words-per-line", type=int, default=3)
    p.add_argument("--out", type=Path, default=Path("out"),
                   help="output directory (default: out/)")
    p.add_argument("--stem", default="captions")
    p.add_argument("--burn", type=Path, default=None,
                   help="video to burn the captions into (needs ffmpeg)")
    p.add_argument("--quiet", action="store_true",
                   help="suppress success messages")
    args = p.parse_args(argv)

    words = json.loads(args.words.read_text(encoding="utf-8"))
    result = write_captions(words, args.out, style=args.style,
                            words_per_line=args.words_per_line,
                            stem=args.stem)
    if not args.quiet:
        print(f"Wrote {result['ass_path']} and {result['srt_path']} "
              f"({result['events']} events)")
    if args.burn:
        out_video = args.out / f"{args.stem}-captioned.mp4"
        burn_captions(args.burn, result["ass_path"], out_video)
        if not args.quiet:
            print(f"Burned captions into {out_video}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
