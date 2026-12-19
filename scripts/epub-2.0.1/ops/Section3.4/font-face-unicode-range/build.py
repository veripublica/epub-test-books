# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section3.4/font-face-unicode-range/font-face-unicode-range.epub: An @font-face rule with unicode-range, a descriptor OPS does not list.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/ops/Section3.4/font-face-unicode-range/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section3.4/font-face-unicode-range"


def main() -> None:
    info = eb.load_set(
        SET, title='An @font-face rule with unicode-range, a descriptor OPS does not list',
        description='The book of font-face-opentype (@font-face { font-family: "Box"; src: url(fonts/box.ttf); }), with unicode-range: U+0020; added to the rule. unicode-range is a CSS2 descriptor ([CSS2 Recommendation, 12 May 1998, section 15.3.3](https://www.w3.org/TR/1998/REC-CSS2-19980512/fonts.html#dataqual)) and covers the one character the font maps. Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    files = ov.font_face_book(epub2, info, ' unicode-range: U+0020;')
    out = eb.write_epub(info.book_dir / "font-face-unicode-range.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
