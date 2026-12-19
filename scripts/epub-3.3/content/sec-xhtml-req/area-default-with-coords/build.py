# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/area-default-with-coords/area-default-with-coords.epub: An area with shape="default" and a coords attribute.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/area-default-with-coords/build.py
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

SET = "epub-3.3/content/sec-xhtml-req/area-default-with-coords"


def main() -> None:
    info = eb.load_set(
        SET, title='An area with shape="default" and a coords attribute',
        description='content.xhtml shows a generated gray JPEG with an image map that holds <area shape="default" coords="0,0,5,5" href="about.xhtml" alt="About this book"/>. The book is area-shape-default with the coords of area-coords-integers added. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><img src="image.jpg" alt="A small gray square." usemap="#map"/></p>\n    <map name="map"><area shape="default" coords="0,0,5,5" href="about.xhtml" alt="About this book"/></map>')), extra=[("image", "image.jpg", "image/jpeg", "", minijpeg.gray_jpeg())])
    files = pv.book_has_image(files)
    out = eb.write_epub(info.book_dir / "area-default-with-coords.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
