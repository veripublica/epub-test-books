# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/aria-label-page-break-no-role/aria-label-page-break-no-role.epub: aria-label on a page break marker with no role.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/aria-label-page-break-no-role/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import a11yvariants as av  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/aria-label-page-break-no-role"


def main() -> None:
    info = eb.load_set(
        SET, title='aria-label on a page break marker with no role',
        description='In content.xhtml, a page break marker is a span with epub:type="pagebreak", aria-label and no role. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = av.page_features(av.page_list(epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><span epub:type="pagebreak" id="page1" aria-label="1"/>The text of page 1.</p>'))), 1), "pageBreakMarkers", "pageNavigation")
    out = eb.write_epub(info.book_dir / "aria-label-page-break-no-role.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
