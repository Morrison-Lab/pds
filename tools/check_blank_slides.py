#!/usr/bin/env python3
"""Fail the build when a rendered slide deck has a blank slide (pds#652).

Quarto runs this after rendering and lists the files it wrote in
QUARTO_PROJECT_OUTPUT_FILES. To check decks by hand, pass their paths.
"""

import os
import re
import sys
from pathlib import Path

SLIDE = re.compile(r"<section\b[^>]*>(.*?)</section>", re.DOTALL)

# What a blank slide may hold: comments, speaker notes, and wrappers with no
# class. A classed wrapper may be drawn by CSS or a script, so it counts as
# content.
PRINTS_NOTHING = re.compile(
    r"<!--.*?-->"
    r'|<aside class="[^"]*\bnotes\b[^"]*".*?</aside>'
    r'|</?(?:p|span|div)(?: id="[^"]*")?>'
    r"|\s+",
    re.DOTALL,
)


def blank_slides(html):
    """Return the 1-based positions of the slides that show nothing."""
    slides = SLIDE.findall(html)
    return [n for n, slide in enumerate(slides, 1) if not PRINTS_NOTHING.sub("", slide)]


if __name__ == "__main__":
    # A render with no slide format lists no decks, which is fine. A missing
    # list is not, so it raises KeyError rather than passing unchecked.
    outputs = sys.argv[1:] or os.environ["QUARTO_PROJECT_OUTPUT_FILES"].splitlines()
    decks = [Path(path) for path in outputs if path.endswith("-slides.html")]
    found_any = False
    for deck in decks:
        found = blank_slides(deck.read_text(encoding="utf-8"))
        if found:
            found_any = True
            print(f"{deck.name}: blank slide at position {', '.join(map(str, found))}", file=sys.stderr)
    if found_any:
        sys.exit("Blank slides found; see _extensions/Morrison-Lab/qwx/drop-blank-slides.lua.")
    print(f"No blank slides in {len(decks)} deck(s).")
