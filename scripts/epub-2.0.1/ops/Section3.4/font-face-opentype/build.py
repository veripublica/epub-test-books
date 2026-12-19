# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section3.4/font-face-opentype/font-face-opentype.epub: An @font-face rule with an OpenType font in the manifest.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/ops/Section3.4/font-face-opentype/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section3.4/font-face-opentype"


def main() -> None:
    info = eb.load_set(
        SET, title='An @font-face rule with an OpenType font in the manifest',
        description='The EPUB 2 template gains style.css, linked from content.xhtml, with @font-face { font-family: "Box"; src: url(fonts/box.ttf); } and p { font-family: "Box", serif; }. fonts/box.ttf is the two-glyph TrueType font from scripts/lib/minifont.py, listed in the manifest as application/vnd.ms-opentype with no fallback. Does a validator accept it?',
        subject="EPUB 2.0.1 content documents")
    files = ov.font_face_book(epub2, info)
    out = eb.write_epub(info.book_dir / "font-face-opentype.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
