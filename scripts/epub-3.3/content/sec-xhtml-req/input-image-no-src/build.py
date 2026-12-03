# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/input-image-no-src/input-image-no-src.epub: An image input without src.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/input-image-no-src/build.py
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

SET = "epub-3.3/content/sec-xhtml-req/input-image-no-src"


def main() -> None:
    info = eb.load_set(
        SET, title='An image input without src',
        description='In content.xhtml, an input of type image has alt and no src. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><input type="image" alt="Send"/></p>')))
    out = eb.write_epub(info.book_dir / "input-image-no-src.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
