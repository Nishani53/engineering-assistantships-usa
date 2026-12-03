"""Font and text-wrapping helpers for the share pictures (pipeline/pages.py)."""
from __future__ import annotations

import math
import random
from datetime import date
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONTS = Path(__file__).resolve().parent.parent / "assets" / "fonts"
W, H = 1080, 1350
PAD = 84

SPRUCE_DEEP = "#1f4231"
SPRUCE = "#2d5a43"
LICHEN = "#e9efe2"
PAPER = "#fcfcf9"
INK = "#1e2b24"
INK_SOFT = "#55645b"
GOLD = "#e2a52a"
GOLD_WASH = "#fbefd3"
RING = "#3b6d53"


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / name), size)


def serif(size):
    return font("YoungSerif.ttf", size)


def sans(size, weight=400):
    return font(f"PublicSans-{weight}.ttf", size)


def wrap(draw: ImageDraw.ImageDraw, text: str, f, width: int, max_lines: int) -> list[str]:
    words, lines, line = text.split(), [], ""
    for w in words:
        test = (line + " " + w).strip()
        if draw.textlength(test, font=f) <= width:
            line = test
            continue
        if line:
            lines.append(line)
        line = w
        if len(lines) == max_lines:
            break
    if line and len(lines) < max_lines:
        lines.append(line)
    if len(lines) == max_lines and " ".join(lines) != " ".join(words):
        last = lines[-1]
        while last and draw.textlength(last + "…", font=f) > width:
            last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
        lines[-1] = last.rstrip(",;:–- ") + "…"
    return lines
