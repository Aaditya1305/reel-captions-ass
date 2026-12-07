# Seeded good-first-issues for reel-captions-ass

These are real, small, scoped issues to file on GitHub once the repo
exists. File them one at a time (not all at once), label each
`good first issue`, and keep each one finishable in a single PR.
Do not file fake issues — each of these is a genuine gap in the
package as shipped in v0.1.0.

1. **Add a `neon` caption style** — a new entry in `STYLES` in
   `src/reel_captions_ass/captions.py` (bright highlight colour, bold),
   plus a golden `.ass` file in `tests/golden/neon.ass`, a
   parametrised test case, and a README row. Labels: `good first issue`, `enhancement`.
2. **Words-per-line option on the CLI is undocumented** — `--words-per-line`
   exists but is not shown in the README example. Add a short README
   section with an example (`--words-per-line 5`) and a CLI test.
   Labels: `good first issue`, `documentation`.
3. **SRT output drops `{` / `}` / `\` handling** — `build_srt` does not
   escape ASS control characters the way `build_ass` does. Decide
   whether SRT text should keep them as-is or strip them, add a test
   with a word like `a{b}c`, and document the choice.
   Labels: `good first issue`, `bug`.
4. **Empty word list produces an .ass with no Dialogue lines** — that is
   correct, but `write_captions` reports `events: 0` with no warning.
   Add a clear case: either raise a helpful `ValueError` for an empty
   list, or document that empty input is allowed. Add a test either way.
   Labels: `good first issue`.
5. **Add a `words_per_line` validation** — `group_words(words, 0)` or a
   negative value today loops oddly / returns the whole list as one
   group. Raise `ValueError` for values below 1, with a test.
   Labels: `good first issue`, `bug`.
6. **Example words.json in the repo** — add `examples/words.json`
   (10–15 words with timestamps) and a README note pointing at it, so
   a new user can run the CLI without making their own file first.
   Labels: `good first issue`, `documentation`.
7. **New edit preset: `documentary`** — a fifth entry in `EDIT_PRESETS`
   (serif heading, muted colours, `clean` caption style, slow pacing),
   with a test that every preset names a valid caption style.
   Labels: `good first issue`, `enhancement`.
8. **CLI: print the style name and event count on `--quiet`** — add a
   `--quiet` flag that suppresses the "Wrote ..." line (useful in
   scripts), with a test that it prints nothing on success.
   Labels: `good first issue`, `enhancement`.
