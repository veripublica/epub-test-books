# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/resources/sec-core-media-types/image-no-extension/image-no-extension.epub: A JPEG whose file name has no extension (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/resources/sec-core-media-types/image-no-extension/build.py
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

SET = "epub-3.3/resources/sec-core-media-types/image-no-extension"


def main() -> None:
    info = eb.load_set(
        SET, title='A JPEG whose file name has no extension (valid)',
        description='content.xhtml shows a JPEG named image, with no extension. The manifest gives it as image/jpeg. Does a validator accept it?',
        subject="EPUB 3.3 publication resources")
    files = pv.book_has_image(epub3.package(info, content=epub3.xhtml("Content", pv.section(rv.img("image"))), extra=[("image", "image", "image/jpeg", "", minijpeg.gray_jpeg())]))
    out = eb.write_epub(info.book_dir / "image-no-extension.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
