# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/resources/sec-xml-constraints/stray-end-tag-in-cell/stray-end-tag-in-cell.epub: An EPUB 3 content document with an end tag that closes nothing, inside a table cell.

The EPUB 3 template's files, with the body of content.xhtml replaced.

Run: python3 scripts/epub-3.3/resources/sec-xml-constraints/stray-end-tag-in-cell/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/resources/sec-xml-constraints/stray-end-tag-in-cell"
BODY = '    <table><tr><td>a</span></td></tr></table>'


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 3 content document with an end tag that closes nothing, inside a table cell',
        description='In content.xhtml, the body holds <table><tr><td>a</span></td></tr></table>. Does a validator reject it?',
        subject='EPUB 3.3 publication resources')
    files = epub3.package(info, content=epub3.xhtml("Content", BODY))
    out = eb.write_epub(info.book_dir / "stray-end-tag-in-cell.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
