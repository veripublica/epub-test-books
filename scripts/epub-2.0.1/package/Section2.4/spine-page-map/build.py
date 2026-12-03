# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.4/spine-page-map/spine-page-map.epub: A spine with a page-map attribute.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.4/spine-page-map/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/package/Section2.4/spine-page-map"


def main() -> None:
    info = eb.load_set(
        SET, title='A spine with a page-map attribute',
        description='In package.opf, the spine has page-map="map", an attribute that Adobe\'s reading systems used for page numbers. Does a validator reject it?',
        subject="EPUB 2.0.1 package")
    page_map = ('<?xml version="1.0" encoding="UTF-8"?>\n<page-map xmlns="http://www.idpf.org/2007/opf">\n  <page name="1" href="content.xhtml"/>\n</page-map>\n')
    files = epub2.package(info, extra=[("map", "page-map.xml", "application/oebps-page-map+xml", page_map)])
    files = e2.opf(files, 'media-type="application/oebps-page-map+xml"', 'media-type="application/oebps-page-map+xml" fallback="content"')
    files = e2.opf(files, '<spine toc="ncx">', '<spine toc="ncx" page-map="map">')
    out = eb.write_epub(info.book_dir / "spine-page-map.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
