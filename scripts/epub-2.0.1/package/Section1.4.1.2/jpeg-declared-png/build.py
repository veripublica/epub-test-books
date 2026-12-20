# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section1.4.1.2/jpeg-declared-png/jpeg-declared-png.epub: A JPEG declared as image/png.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/package/Section1.4.1.2/jpeg-declared-png/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epubbook as eb  # noqa: E402
import minijpeg  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/package/Section1.4.1.2/jpeg-declared-png"


def main() -> None:
    info = eb.load_set(
        SET, title="A JPEG declared as image/png",
        description="It is img-jpeg with the image renamed image.png and declared image/png: content.xhtml holds <img src=\"image.png\" alt=\"A small gray square.\"/>, and the file is still the generated 8×8 gray JPEG. The file name and the media type agree; only the bytes do not. Does a validator reject it?",
        subject="EPUB 2.0.1 package")
    files = epub2.package(info, content=ov.doc(epub2, '    <p><img src="image.png" alt="A small gray square."/></p>'),
                          extra=[("image", "image.png", "image/png", minijpeg.gray_jpeg())])
    out = eb.write_epub(info.book_dir / "jpeg-declared-png.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
