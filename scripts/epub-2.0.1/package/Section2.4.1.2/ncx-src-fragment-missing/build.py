# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.4.1.2/ncx-src-fragment-missing/ncx-src-fragment-missing.epub: An NCX link with a fragment that does not exist.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.4.1.2/ncx-src-fragment-missing/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/package/Section2.4.1.2/ncx-src-fragment-missing"


def main() -> None:
    info = eb.load_set(
        SET, title='An NCX link with a fragment that does not exist',
        description='In toc.ncx, a content element has src="content.xhtml#nope". The file is there, and no element in it has the id nope. Does a validator reject it?',
        subject="EPUB 2.0.1 package")
    files = e2.ncx(epub2.package(info), 'src="content.xhtml"', 'src="content.xhtml#nope"')
    out = eb.write_epub(info.book_dir / "ncx-src-fragment-missing.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
