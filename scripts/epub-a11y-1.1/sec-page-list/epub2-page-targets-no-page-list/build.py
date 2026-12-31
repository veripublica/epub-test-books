# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-page-list/epub2-page-targets-no-page-list/epub2-page-targets-no-page-list.epub: Page targets in an EPUB 2 book with no pageList.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-page-list/epub2-page-targets-no-page-list/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-page-list/epub2-page-targets-no-page-list"


def main() -> None:
    info = eb.load_set(
        SET, title='Page targets in an EPUB 2 book with no pageList',
        description='An EPUB 2 book has a span with id="page1" and one with id="page2", and no pageList in the NCX. Does an accessibility check keep from guessing that they are page break markers?',
        subject="EPUB Accessibility 1.1")
    files = av.page_features(epub2.package(info, content=av.epub2_paged(epub2)), "pageBreakMarkers")
    out = eb.write_epub(info.book_dir / "epub2-page-targets-no-page-list.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
