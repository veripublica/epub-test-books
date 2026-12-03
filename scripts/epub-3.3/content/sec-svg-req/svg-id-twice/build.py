# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-svg-req/svg-id-twice/svg-id-twice.epub: An SVG content document with the same id twice.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-svg-req/svg-id-twice/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minijpeg  # noqa: E402,F401
import packagevariants as pv  # noqa: E402,F401
import resourcevariants as rv  # noqa: E402,F401

SET = "epub-3.3/content/sec-svg-req/svg-id-twice"


def main() -> None:
    info = eb.load_set(
        SET, title='An SVG content document with the same id twice',
        description='In picture.svg, which is in the spine, two rect elements have the same id. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = rv.add_itemref(epub3.package(info, extra=[rv.standalone_svg('<rect id="a" width="20" height="40" fill="gray"/><rect id="a" x="20" width="20" height="40" fill="silver"/>')]), '<itemref idref="picture"/>')
    out = eb.write_epub(info.book_dir / "svg-id-twice.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
