# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/input-color-alpha-colorspace/input-color-alpha-colorspace.epub: A color input with alpha and colorspace (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/input-color-alpha-colorspace/build.py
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

SET = "epub-3.3/content/sec-xhtml-req/input-color-alpha-colorspace"


def main() -> None:
    info = eb.load_set(
        SET, title='A color input with alpha and colorspace (valid)',
        description='In content.xhtml, an input of type color has alpha and colorspace="display-p3". Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><input type="color" value="#808080" alpha="" colorspace="display-p3" aria-label="Color"/></p>')))
    out = eb.write_epub(info.book_dir / "input-color-alpha-colorspace.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
