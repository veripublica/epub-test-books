# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.4/resources/sec-exempt-resources/css-foreign-image/css-foreign-image.epub: A foreign image used from CSS, with no fallback (invalid).

The EPUB 3 template with a style sheet whose background image is a BMP.

Run: python3 scripts/epub-3.4/resources/sec-exempt-resources/css-foreign-image/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minimedia  # noqa: E402,F401
import navvariants as nv  # noqa: E402,F401
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.4/resources/sec-exempt-resources/css-foreign-image"
CSS = 'p { background-image: url(image.bmp); }\n'


def main() -> None:
    info = eb.load_set(
        SET, title='A foreign image used from CSS, with no fallback (invalid)',
        description='style.css sets background-image: url(image.bmp), and image.bmp is a BMP, a foreign resource, with no fallback. Does a validator reject the book?',
        subject="EPUB 3.4 publication resources")
    content = rv.head_link(epub3.xhtml("Content", pv.section("    <p>Content.</p>")), "style.css")
    files = epub3.package(info, content=content, extra=[("style", "style.css", "text/css", "", CSS), rv.BMP])
    out = eb.write_epub(info.book_dir / "css-foreign-image.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
