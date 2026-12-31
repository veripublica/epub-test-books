# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/nav/sec-nav-intro/empty-heading-outside-nav/empty-heading-outside-nav.epub: An empty heading in the navigation document, outside every nav (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/nav/sec-nav-intro/empty-heading-outside-nav/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import navvariants as nv  # noqa: E402

SET = "epub-3.3/nav/sec-nav-intro/empty-heading-outside-nav"


def main() -> None:
    info = eb.load_set(
        SET, title='An empty heading in the navigation document, outside every nav (valid)',
        description='The navigation document has an empty h2 after its nav. Does a validator accept it?',
        subject="EPUB 3.3 navigation document")
    files = nv.empty_heading_outside(epub3.package(info))
    out = eb.write_epub(info.book_dir / "empty-heading-outside-nav.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
