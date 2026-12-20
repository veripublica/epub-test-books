# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/nav/sec-nav-def-model/nav-in-spine/nav-in-spine.epub: The navigation document in the spine (valid).

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/nav/sec-nav-def-model/nav-in-spine/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/nav/sec-nav-def-model/nav-in-spine"


def main() -> None:
    info = eb.load_set(
        SET, title="The navigation document in the spine (valid)",
        description="The spine of the EPUB 3 template gains <itemref idref=\"nav\"/> after the two existing itemref elements, so nav.xhtml is read last. Nothing else changes. Does a validator accept it?",
        subject="EPUB 3.3 navigation document")
    files = pv.nav_in_spine(epub3.package(info))
    out = eb.write_epub(info.book_dir / "nav-in-spine.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
