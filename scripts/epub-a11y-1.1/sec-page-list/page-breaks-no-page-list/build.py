# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-page-list/page-breaks-no-page-list/page-breaks-no-page-list.epub: Page break markers and no page list.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-page-list/page-breaks-no-page-list/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-page-list/page-breaks-no-page-list"


def main() -> None:
    info = eb.load_set(
        SET, title='Page break markers and no page list',
        description='content.xhtml has page break markers for pages 1 and 2, and the navigation document has no page list. Does an accessibility check report that the page list is missing?',
        subject="EPUB Accessibility 1.1")
    files = epub3.package(info, content=av.paged(epub3))
    files = av.page_features(files, "pageBreakMarkers")
    out = eb.write_epub(info.book_dir / "page-breaks-no-page-list.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
