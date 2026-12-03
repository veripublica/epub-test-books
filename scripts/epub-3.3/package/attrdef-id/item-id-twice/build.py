# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/attrdef-id/item-id-twice/item-id-twice.epub: Two manifest items with the same id.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/package/attrdef-id/item-id-twice/build.py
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

SET = "epub-3.3/package/attrdef-id/item-id-twice"


def main() -> None:
    info = eb.load_set(
        SET, title='Two manifest items with the same id',
        description='In package.opf, the items of two images have the same id. Does a validator reject it?',
        subject="EPUB 3.3 package document")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><img src="image-1.jpg" alt="A small gray square."/> <img src="image-2.jpg" alt="Another small gray square."/></p>')), extra=[("image", "image-1.jpg", "image/jpeg", "", minijpeg.gray_jpeg()), ("image", "image-2.jpg", "image/jpeg", "", minijpeg.gray_jpeg())])
    out = eb.write_epub(info.book_dir / "item-id-twice.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
