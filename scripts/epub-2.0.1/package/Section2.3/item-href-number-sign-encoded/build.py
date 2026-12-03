# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.3/item-href-number-sign-encoded/item-href-number-sign-encoded.epub: A manifest href that writes the # of a file name as %23 (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.3/item-href-number-sign-encoded/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/package/Section2.3/item-href-number-sign-encoded"


def main() -> None:
    info = eb.load_set(
        SET, title='A manifest href that writes the # of a file name as %23 (valid)',
        description='The container holds OEBPS/extra#1.xhtml, and its manifest item has href="extra%231.xhtml". Does a validator accept it?',
        subject="EPUB 2.0.1 package")
    page = e2.extra_page(epub2)
    files = epub2.package(info) + [("OEBPS/extra#1.xhtml", page)]
    files = e2.add_item(files, '<item id="extra" href="extra%231.xhtml" media-type="application/xhtml+xml"/>')
    files = e2.add_itemref(files, '<itemref idref="extra"/>')
    out = eb.write_epub(info.book_dir / "item-href-number-sign-encoded.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
