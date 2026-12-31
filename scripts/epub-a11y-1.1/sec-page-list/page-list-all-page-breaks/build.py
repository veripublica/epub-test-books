# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-page-list/page-list-all-page-breaks/page-list-all-page-breaks.epub: A page list that links every page break marker.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-page-list/page-list-all-page-breaks/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-page-list/page-list-all-page-breaks"


def main() -> None:
    info = eb.load_set(
        SET, title='A page list that links every page break marker',
        description='content.xhtml has page break markers for pages 1 and 2, and the page list links both. The metadata names no source of the pagination. Does an accessibility check accept the book?',
        subject="EPUB Accessibility 1.1")
    files = av.page_list(epub3.package(info, content=av.paged(epub3)), 1, 2)
    files = av.page_features(files, "pageBreakMarkers", "pageNavigation")
    out = eb.write_epub(info.book_dir / "page-list-all-page-breaks.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
