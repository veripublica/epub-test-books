# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/aria-label-caption/aria-label-caption.epub: aria-label on a caption with no role.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/aria-label-caption/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/aria-label-caption"


def main() -> None:
    info = eb.load_set(
        SET, title='aria-label on a caption with no role',
        description='In content.xhtml, a caption with no role has aria-label. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <table><caption aria-label="A name">Years</caption><tr><th>Year</th></tr><tr><td>2026</td></tr></table>')))
    out = eb.write_epub(info.book_dir / "aria-label-caption.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
