# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/srcset-density-sizes/srcset-density-sizes.epub: A srcset with a density, and sizes.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/srcset-density-sizes/build.py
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

SET = "epub-3.3/content/sec-xhtml-req/srcset-density-sizes"


def main() -> None:
    info = eb.load_set(
        SET, title='A srcset with a density, and sizes',
        description='In content.xhtml, an img has srcset="image-2.jpg 2x" and sizes="50vw". Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><img src="image.jpg" alt="A small gray square." srcset="image-2.jpg 2x" sizes="50vw"/></p>')), extra=[("image", "image.jpg", "image/jpeg", "", minijpeg.gray_jpeg()), ("image-2", "image-2.jpg", "image/jpeg", "", minijpeg.gray_jpeg())])
    files = pv.book_has_image(files)
    out = eb.write_epub(info.book_dir / "srcset-density-sizes.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
