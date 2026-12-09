# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section3.3/css-display-oeb-page-head/css-display-oeb-page-head.epub: An EPUB 2 stylesheet with display: oeb-page-head (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/ops/Section3.3/css-display-oeb-page-head/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section3.3/css-display-oeb-page-head"
CSS = 'div.head { display: oeb-page-head; }\n'


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 2 stylesheet with display: oeb-page-head (valid)',
        description='style.css holds div.head { display: oeb-page-head; }, and content.xhtml has a div of that class. Does a validator accept the book?',
        subject='EPUB 2.0.1 content documents')
    content = ov.doc(epub2, '    <div class="head">Header</div>\n    <p>Content.</p>', [ov.LINK])
    files = epub2.package(info, content=content, extra=[ov.css(CSS)])
    out = eb.write_epub(info.book_dir / "css-display-oeb-page-head.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
