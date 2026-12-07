# Changelog — reel-captions-ass

All notable changes to this project are documented here. Dates are in
UTC as recorded in the commit history on `main`.

## [0.1.0] — 2026-12-07

First release.

### Added

- Word-level karaoke captions from Whisper word timestamps
  (`{"word", "start", "end"}` dicts, faster-whisper format): `build_ass`,
  `build_srt`, and `write_captions` write a `.ass` file with karaoke
  `\k` timing and a matching `.srt` file. Pure Python, no dependencies.
- Five caption styles: `pop`, `karaoke`, `hormozi`, `clean`, `dead-deeds`.
- CLI `reel-captions-ass`: `reel-captions-ass words.json --style pop
  --out out/` writes `captions.ass` and `captions.srt`; supports
  `--words-per-line`, `--stem`, and `--burn video.mp4` to burn the
  `.ass` into a video with ffmpeg.
- `burn_captions` helper for burning captions into a video with ffmpeg.
- Caption checker (`check_caption`) in `checker.py`.
- `--quiet` flag on the CLI to suppress success messages
  (pull request #9, by @suirindo).
- Validation that `words_per_line` is positive: values below 1 raise
  `ValueError("words_per_line must be at least 1")`, with tests for
  invalid values (pull request #10, by @Yaswanth-15).
- Tests: `tests/test_captions.py`, `tests/make_golden.py`, and five
  golden `.ass` files (`pop`, `karaoke`, `hormozi`, `clean`,
  `dead-deeds`).
- GitHub Actions CI workflow running the tests.
- Documentation: README, CONTRIBUTING, CODE_OF_CONDUCT,
  GOOD_FIRST_ISSUES, bug-report and feature-request issue templates,
  MIT LICENSE.
- README and keywords expanded for search discoverability.

### Fixed

- CI: use `ubuntu-22.04` so Python 3.9 is available.
