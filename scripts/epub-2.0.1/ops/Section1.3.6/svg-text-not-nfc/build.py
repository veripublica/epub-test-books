# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section1.3.6/svg-text-not-nfc/svg-text-not-nfc.epub: An EPUB 2 SVG file with a decomposed letter in its title.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/ops/Section1.3.6/svg-text-not-nfc/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/ops/Section1.3.6/svg-text-not-nfc"


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 2 SVG file with a decomposed letter in its title',
        description='In image.svg, the title element holds Cafe and U+0301 COMBINING ACUTE ACCENT. Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    svg = ('<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="20" height="20" viewBox="0 0 20 20">\n'
           '  <title>Café</title>\n  <rect width="20" height="20" fill="gray"/>\n</svg>\n')
    files = epub2.package(info, content=ov.doc(epub2, '    <p><img src="image.svg" alt="A gray square."/></p>'), extra=[("image", "image.svg", "image/svg+xml", svg)])
    out = eb.write_epub(info.book_dir / "svg-text-not-nfc.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
