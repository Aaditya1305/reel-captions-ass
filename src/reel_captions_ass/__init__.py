"""reel-captions-ass — word-level karaoke captions for short-form video.

Turns word timestamps (the ``{"word", "start", "end"}`` dicts that
faster-whisper produces) into ``.ass`` karaoke files and ``.srt`` files,
in five ready-made styles. Pure Python, no dependencies, no network,
no API keys. ffmpeg is only needed if you burn the .ass into a video.
"""

from .captions import (
    STYLES,
    build_ass,
    build_srt,
    burn_captions,
    group_words,
    list_styles,
    write_captions,
)
from .checker import BANNED_WORDS, check_caption
from .styles import EDIT_PRESETS, describe_style

__all__ = [
    "BANNED_WORDS",
    "EDIT_PRESETS",
    "STYLES",
    "build_ass",
    "build_srt",
    "burn_captions",
    "check_caption",
    "describe_style",
    "group_words",
    "list_styles",
    "write_captions",
]

__version__ = "0.1.0"
