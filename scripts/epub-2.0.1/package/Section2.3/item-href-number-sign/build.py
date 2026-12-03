# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.3/item-href-number-sign/item-href-number-sign.epub: A manifest href with a # that belongs to the file name.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.3/item-href-number-sign/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/package/Section2.3/item-href-number-sign"


def main() -> None:
    info = eb.load_set(
        SET, title='A manifest href with a # that belongs to the file name',
        description='The container holds OEBPS/extra#1.xhtml, and its manifest item has href="extra#1.xhtml". Does a validator reject it?',
        subject="EPUB 2.0.1 package")
    page = e2.extra_page(epub2)
    files = epub2.package(info) + [("OEBPS/extra#1.xhtml", page)]
    files = e2.add_item(files, '<item id="extra" href="extra#1.xhtml" media-type="application/xhtml+xml"/>')
    files = e2.add_itemref(files, '<itemref idref="extra"/>')
    out = eb.write_epub(info.book_dir / "item-href-number-sign.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
