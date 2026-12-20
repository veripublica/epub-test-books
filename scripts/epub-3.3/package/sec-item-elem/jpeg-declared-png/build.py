# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-item-elem/jpeg-declared-png/jpeg-declared-png.epub: A JPEG declared as image/png.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-item-elem/jpeg-declared-png/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minijpeg  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-item-elem/jpeg-declared-png"


def main() -> None:
    info = eb.load_set(
        SET, title="A JPEG declared as image/png",
        description="It is the EPUB 3 template with <img src=\"image.png\" alt=\"A small gray square.\"/> in content.xhtml. OEBPS/image.png is the library's generated 8×8 gray JPEG, and the manifest gives it as image/png. The file name and the media type agree; only the bytes do not. Does a validator reject it?",
        subject="EPUB 3.3 package document")
    body = pv.section('    <p><img src="image.png" alt="A small gray square."/></p>')
    files = epub3.package(info, content=epub3.xhtml("Content", body),
                          extra=[("image", "image.png", "image/png", "", minijpeg.gray_jpeg())])
    files = pv.book_has_image(files)
    out = eb.write_epub(info.book_dir / "jpeg-declared-png.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
