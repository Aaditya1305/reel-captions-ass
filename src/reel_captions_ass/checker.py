"""Optional caption-text checker.

A plain style check for the *words* on screen: no numbered lists,
no colon headings, at most one hashtag, and none of a short list of
AI-sounding phrases. This is a style opinion, not a fact — pass your
own ``banned`` list to :func:`check_caption` if you disagree with it.
"""

import re

BANNED_WORDS = ["reset", "transform", "unlock", "discipline journey",
                "consistency is key", "here's how", "save this", "step 1"]


def check_caption(text, banned=None):
    """Return a list of failures (empty = passes).

    ``banned`` is an optional list of phrases to reject instead of
    :data:`BANNED_WORDS`; pass ``[]`` to skip the phrase check.
    """
    fails = []
    if re.search(r"(?m)^\s*\d+[.)]\s", text):
        fails.append("caption has a numbered list")
    if re.search(r"(?m)^[A-Za-z][A-Za-z ]+:\s*$", text):
        fails.append("caption has a colon heading")
    if text.count("#") > 1:
        fails.append("caption has more than 1 hashtag")
    low = text.lower()
    for w in (BANNED_WORDS if banned is None else banned):
        if w in low:
            fails.append(f"caption uses banned AI-sounding phrase: '{w}'")
    return fails
