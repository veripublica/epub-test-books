# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-item-resource-properties/cover-image-jpeg/cover-image-jpeg.epub: A JPEG with the cover-image property (valid).

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-item-resource-properties/cover-image-jpeg/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minijpeg  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-item-resource-properties/cover-image-jpeg"


def main() -> None:
    info = eb.load_set(
        SET, title="A JPEG with the cover-image property (valid)",
        description="content.xhtml shows a generated JPEG, image.jpg, listed as image/jpeg, and its manifest item has properties=\"cover-image\". Does a validator accept it?",
        subject="EPUB 3.3 package document")
    body = pv.section('    <p><img src="image.jpg" alt="A small gray square."/></p>')
    files = epub3.package(info, content=epub3.xhtml("Content", body),
                          extra=[("image", "image.jpg", "image/jpeg", "cover-image", minijpeg.gray_jpeg())])
    files = pv.book_has_image(files)
    out = eb.write_epub(info.book_dir / "cover-image-jpeg.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
