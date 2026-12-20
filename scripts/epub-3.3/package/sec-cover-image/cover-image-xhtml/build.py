# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-cover-image/cover-image-xhtml/cover-image-xhtml.epub: The cover-image property on an XHTML content document.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-cover-image/cover-image-xhtml/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-cover-image/cover-image-xhtml"


def main() -> None:
    info = eb.load_set(
        SET, title='The cover-image property on an XHTML content document',
        description='The template\'s content manifest item, content.xhtml, gets properties="cover-image". Nothing else changes. Does a validator reject it?',
        subject="EPUB 3.3 package document")
    files = pv._replace(epub3.package(info),
                        '<item id="content" href="content.xhtml" media-type="application/xhtml+xml"/>',
                        '<item id="content" href="content.xhtml" media-type="application/xhtml+xml" properties="cover-image"/>')
    out = eb.write_epub(info.book_dir / "cover-image-xhtml.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
