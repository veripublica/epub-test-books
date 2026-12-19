# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-rdfa/microdata-itemref-property/microdata-itemref-property.epub: An itemprop that belongs to an item only through itemref.

The EPUB 3 template's files, changed by scripts/lib/xhtmlextvariants.py `microdata_itemref_no_itemscope()`.

Run: python3 scripts/epub-3.3/content/sec-xhtml-rdfa/microdata-itemref-property/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import xhtmlextvariants as xv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-rdfa/microdata-itemref-property"


def main() -> None:
    info = eb.load_set(
        SET, title='An itemprop that belongs to an item only through itemref',
        description='content.xhtml gets <div itemscope="" itemtype="https://schema.org/Book" itemref="title"></div> and then <p id="title" itemprop="name">A test book.</p>. The p has no ancestor with itemscope; the item reaches it through itemref. Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    out = eb.write_epub(info.book_dir / "microdata-itemref-property.epub", xv.microdata_itemref_property(epub3, info))
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
