# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-cover-image/cover-image-twice/cover-image-twice.epub: Two images with the cover-image property.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-cover-image/cover-image-twice/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minijpeg  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-cover-image/cover-image-twice"


def main() -> None:
    info = eb.load_set(
        SET, title="Two images with the cover-image property",
        description="content.xhtml shows two generated JPEGs, image.jpg and image2.jpg, each with an alt, and both manifest items have properties=\"cover-image\". Does a validator reject it?",
        subject="EPUB 3.3 package document")
    body = pv.section('    <p><img src="image.jpg" alt="A small gray square."/></p>\n    <p><img src="image2.jpg" alt="A second small gray square."/></p>')
    files = epub3.package(info, content=epub3.xhtml("Content", body),
                          extra=[("image", "image.jpg", "image/jpeg", "cover-image", minijpeg.gray_jpeg()),
                                 ("image2", "image2.jpg", "image/jpeg", "cover-image", minijpeg.gray_jpeg())])
    files = pv.book_has_image(files)
    files = pv._replace(files, "one small gray image with a text alternative", "two small gray images with text alternatives")
    out = eb.write_epub(info.book_dir / "cover-image-twice.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
