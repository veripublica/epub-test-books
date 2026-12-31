# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/aria-valuemin-with-min/aria-valuemin-with-min.epub: aria-valuemin on an input with min.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/aria-valuemin-with-min/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/aria-valuemin-with-min"


def main() -> None:
    info = eb.load_set(
        SET, title='aria-valuemin on an input with min',
        description='In content.xhtml, an input of type number has min and aria-valuemin. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><label>Page <input type="number" min="5" aria-valuemin="5"/></label></p>')))
    out = eb.write_epub(info.book_dir / "aria-valuemin-with-min.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
