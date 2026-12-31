# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/role-button-area/role-button-area.epub: An area with the role button.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/role-button-area/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/role-button-area"


def main() -> None:
    info = eb.load_set(
        SET, title='An area with the role button',
        description='In content.xhtml, an area with href has role="button". Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = pv.book_has_image(epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><img src="image.jpg" alt="A small gray square." usemap="#map"/><map name="map"><area shape="rect" coords="0,0,4,4" href="about.xhtml" alt="About this book" role="button"/></map></p>')), extra=[rv.JPG]))
    out = eb.write_epub(info.book_dir / "role-button-area.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
