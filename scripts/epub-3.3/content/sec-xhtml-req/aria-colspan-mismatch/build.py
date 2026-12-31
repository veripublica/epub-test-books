# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/aria-colspan-mismatch/aria-colspan-mismatch.epub: aria-colspan that does not match colspan.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/aria-colspan-mismatch/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/aria-colspan-mismatch"


def main() -> None:
    info = eb.load_set(
        SET, title='aria-colspan that does not match colspan',
        description='In content.xhtml, a td has colspan="2" and aria-colspan="3". Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <table><tr><th>Year</th><th>Month</th></tr><tr><td colspan="2" aria-colspan="3">2026</td></tr></table>')))
    out = eb.write_epub(info.book_dir / "aria-colspan-mismatch.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
