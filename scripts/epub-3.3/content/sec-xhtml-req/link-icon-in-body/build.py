# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/link-icon-in-body/link-icon-in-body.epub: A link with rel="icon" in the body.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/link-icon-in-body/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minijpeg  # noqa: E402,F401
import packagevariants as pv  # noqa: E402,F401
import resourcevariants as rv  # noqa: E402,F401

SET = "epub-3.3/content/sec-xhtml-req/link-icon-in-body"


def main() -> None:
    info = eb.load_set(
        SET, title='A link with rel="icon" in the body',
        description='In content.xhtml, a link with rel="icon" stands in the body. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p>Content.</p>\n    <link rel="icon" href="image.jpg"/>')), extra=[("image", "image.jpg", "image/jpeg", "", minijpeg.gray_jpeg())])
    out = eb.write_epub(info.book_dir / "link-icon-in-body.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
