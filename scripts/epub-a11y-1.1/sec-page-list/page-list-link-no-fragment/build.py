# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-page-list/page-list-link-no-fragment/page-list-link-no-fragment.epub: A page list link to a document, with the marker at its start.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-page-list/page-list-link-no-fragment/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-page-list/page-list-link-no-fragment"


def main() -> None:
    info = eb.load_set(
        SET, title='A page list link to a document, with the marker at its start',
        description='The marker of page 1 stands before everything else in content.xhtml, and the page list links page 1 with content.xhtml, without the id of the marker. Does an accessibility check leave the link alone?',
        subject="EPUB Accessibility 1.1")
    files = av.page_list(epub3.package(info, content=av.paged_from_start(epub3)), 1, 2,
                         targets={1: "content.xhtml"})
    files = av.page_features(files, "pageBreakMarkers", "pageNavigation")
    out = eb.write_epub(info.book_dir / "page-list-link-no-fragment.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
