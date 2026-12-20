# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.5/tour-no-title/tour-no-title.epub: A tour with no title.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/epub2variants.py.

Run: python3 scripts/epub-2.0.1/package/Section2.5/tour-no-title/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-2.0.1/package/Section2.5/tour-no-title"


def main() -> None:
    info = eb.load_set(
        SET, title="A tour with no title",
        description="The book is the EPUB 2 template with <tours><tour id=\"tour1\" title=\"Tour\"><site title=\"Content\" href=\"content.xhtml\"/></tour></tours> after spine in the package document (the valid set tours-valid), with one change: the tour element has no title attribute. Does a validator reject it?",
        subject="EPUB 2.0.1 package")
    files = e2.after_spine(epub2.package(info), '<tours><tour id="tour1"><site title="Content" href="content.xhtml"/></tour></tours>')
    out = eb.write_epub(info.book_dir / "tour-no-title.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
