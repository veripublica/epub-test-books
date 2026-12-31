# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/aria-label-span-button/aria-label-span-button.epub: aria-label on a span with the role button (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/aria-label-span-button/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/aria-label-span-button"


def main() -> None:
    info = eb.load_set(
        SET, title='aria-label on a span with the role button (valid)',
        description='In content.xhtml, a span has role="button", tabindex and aria-label. Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><span role="button" tabindex="0" aria-label="More text">More</span></p>')))
    out = eb.write_epub(info.book_dir / "aria-label-span-button.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
