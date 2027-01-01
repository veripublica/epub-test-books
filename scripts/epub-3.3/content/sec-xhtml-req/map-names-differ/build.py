# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/map-names-differ/map-names-differ.epub: Two map elements with different names (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/map-names-differ/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minijpeg  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/map-names-differ"


def main() -> None:
    info = eb.load_set(
        SET, title='Two map elements with different names (valid)',
        description='In content.xhtml, two map elements have the names map-1 and map-2, and an img uses each. Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><img src="image.jpg" alt="A small gray square." usemap="#map-1"/></p>\n    <map name="map-1"><area shape="default" href="about.xhtml" alt="About this book"/></map>\n    <p><img src="image.jpg" alt="A small gray square." usemap="#map-2"/></p>\n    <map name="map-2"><area shape="default" href="content.xhtml" alt="This document"/></map>')), extra=[("image", "image.jpg", "image/jpeg", "", minijpeg.gray_jpeg())])
    files = pv.book_has_image(files)
    out = eb.write_epub(info.book_dir / "map-names-differ.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
