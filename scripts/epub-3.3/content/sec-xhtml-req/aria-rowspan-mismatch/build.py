# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/aria-rowspan-mismatch/aria-rowspan-mismatch.epub: aria-rowspan that does not match rowspan.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/aria-rowspan-mismatch/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/aria-rowspan-mismatch"


def main() -> None:
    info = eb.load_set(
        SET, title='aria-rowspan that does not match rowspan',
        description='In content.xhtml, a td has rowspan="2" and aria-rowspan="3". Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <table><tr><td rowspan="2" aria-rowspan="3">2026</td><td>January</td></tr><tr><td>February</td></tr></table>')))
    out = eb.write_epub(info.book_dir / "aria-rowspan-mismatch.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
