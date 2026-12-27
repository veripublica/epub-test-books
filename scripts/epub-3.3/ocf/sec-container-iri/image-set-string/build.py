# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container-iri/image-set-string/image-set-string.epub: An image-set() string that names a file in the book (valid).

The EPUB 3 template's files with one change for this set.

Run: python3 scripts/epub-3.3/ocf/sec-container-iri/image-set-string/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/ocf/sec-container-iri/image-set-string"


def main() -> None:
    info = eb.load_set(
        SET, title='An image-set() string that names a file in the book (valid)',
        description='style.css has background-image: image-set("image.jpg" 1x). image.jpg is in the container and in the manifest. Does a validator accept it?',
        subject="EPUB 3.3 OCF")
    css = 'p { background-image: image-set("image.jpg" 1x); }\n'
    content = rv.head_link(epub3.xhtml("Content", pv.section("    <p>Content.</p>")), "style.css")
    files = epub3.package(info, content=content, extra=[("style", "style.css", "text/css", "", css), rv.JPG])
    out = eb.write_epub(info.book_dir / "image-set-string.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
