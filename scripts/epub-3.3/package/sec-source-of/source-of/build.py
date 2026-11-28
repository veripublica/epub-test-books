# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-source-of/source-of/source-of.epub: source-of pagination on a dc:source (valid).

The EPUB 3 template with a page-list nav (scripts/lib/navvariants.py) and a dc:source
refined by source-of pagination.

Run: python3 scripts/epub-3.3/package/sec-source-of/source-of/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minimedia  # noqa: E402,F401
import navvariants as nv  # noqa: E402,F401
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/package/sec-source-of/source-of"


def main() -> None:
    info = eb.load_set(
        SET, title='source-of pagination on a dc:source (valid)',
        description='The package has a dc:source with the ISBN of a print edition, refined by source-of pagination, and the navigation document has a page list. Does a validator accept the book?',
        subject="EPUB 3.3 package document")
    files = nv.page_list(epub3.package(info))
    files = rv.add_metadata(files, '<dc:source id="src">urn:isbn:9780000000002</dc:source>')
    files = rv.add_metadata(files, '<meta refines="#src" property="source-of">pagination</meta>')
    out = eb.write_epub(info.book_dir / "source-of.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
