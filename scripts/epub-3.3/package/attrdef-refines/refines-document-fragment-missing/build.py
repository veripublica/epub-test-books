# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/attrdef-refines/refines-document-fragment-missing/refines-document-fragment-missing.epub: A refines whose fragment names no element of a content document, content.xhtml#nope.

The EPUB 3 template's files with one change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/attrdef-refines/refines-document-fragment-missing/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/attrdef-refines/refines-document-fragment-missing"


def main() -> None:
    info = eb.load_set(
        SET, title='A refines whose fragment names no element of a content document, content.xhtml#nope',
        description='In package.opf, a meta element has refines="content.xhtml#nope". content.xhtml has no element with the ID nope. Does a validator reject it?',
        subject="EPUB 3.3 package document")
    files = pv.refines_value(epub3.package(info), 'content.xhtml#nope', "Test content")
    out = eb.write_epub(info.book_dir / "refines-document-fragment-missing.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
