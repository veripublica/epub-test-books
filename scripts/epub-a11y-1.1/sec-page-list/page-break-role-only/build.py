# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-page-list/page-break-role-only/page-break-role-only.epub: Page break markers with only a role, and no page list.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-page-list/page-break-role-only/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-page-list/page-break-role-only"


def main() -> None:
    info = eb.load_set(
        SET, title='Page break markers with only a role, and no page list',
        description='content.xhtml has two page break markers with role="doc-pagebreak" and no epub:type, and there is no page list. Does an accessibility check recognize the markers and report that the page list is missing?',
        subject="EPUB Accessibility 1.1")
    role = 'role="doc-pagebreak" id="page{n}"'
    content = av.paged(epub3, av.page_break(1, role), av.page_break(2, role))
    files = av.page_features(epub3.package(info, content=content), "pageBreakMarkers")
    out = eb.write_epub(info.book_dir / "page-break-role-only.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
