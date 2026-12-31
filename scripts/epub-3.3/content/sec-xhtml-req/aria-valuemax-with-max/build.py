# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/aria-valuemax-with-max/aria-valuemax-with-max.epub: aria-valuemax on an input with max.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/aria-valuemax-with-max/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/aria-valuemax-with-max"


def main() -> None:
    info = eb.load_set(
        SET, title='aria-valuemax on an input with max',
        description='In content.xhtml, an input of type number has max and aria-valuemax. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><label>Page <input type="number" max="5" aria-valuemax="5"/></label></p>')))
    out = eb.write_epub(info.book_dir / "aria-valuemax-with-max.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
