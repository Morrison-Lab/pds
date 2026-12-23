#!/usr/bin/env python3
"""Self-test for check_blank_slides.py.

Pins that an empty slide counts as blank, as does one that holds only comments,
an empty anchor or speaker notes, and that a slide with a heading, text, an
image or a classed wrapper does not.

Run it directly with ``python3`` (from the repository root, giving its path). Needs no pytest.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from check_blank_slides import blank_slides  # noqa: E402

BLANK = [
    "",
    "\n\n",
    "<!-- a comment\n on two lines -->",
    '<p><span id="sec-mvn"></span></p>',
    '<aside class="notes proof remark"><p>For the presenter.</p></aside>',
]
NOT_BLANK = [
    "<h2>Tail bounds</h2>",
    "<p>Text</p>",
    '<img src="figure.png">',
    '<div class="html-widget" id="widget-1"></div>',
    '<aside class="notes"><p>Notes.</p></aside><p>Text</p>',
]

if __name__ == "__main__":
    slides = BLANK + NOT_BLANK
    deck = "".join(f'<section class="slide level2">{slide}</section>' for slide in slides)
    found = blank_slides(deck)
    expected = list(range(1, len(BLANK) + 1))
    if found != expected:
        sys.exit(f"FAIL: expected blank slides {expected}, found {found}")
    print("PASS")
