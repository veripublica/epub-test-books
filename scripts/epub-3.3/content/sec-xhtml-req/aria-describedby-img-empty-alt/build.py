# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/aria-describedby-img-empty-alt/aria-describedby-img-empty-alt.epub: aria-describedby on an img with empty alt.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/aria-describedby-img-empty-alt/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/aria-describedby-img-empty-alt"


def main() -> None:
    info = eb.load_set(
        SET, title='aria-describedby on an img with empty alt',
        description='In content.xhtml, an img with alt="" and no other name has aria-describedby. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = pv.book_has_image_no_alt(epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><img src="image.jpg" alt="" aria-describedby="text"/></p>\n    <p id="text">Content.</p>')), extra=[rv.JPG]))
    out = eb.write_epub(info.book_dir / "aria-describedby-img-empty-alt.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
