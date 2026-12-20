# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/app-meta-property-vocab/title-type-no-refines/title-type-no-refines.epub: A title-type meta with no refines.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/app-meta-property-vocab/title-type-no-refines/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/app-meta-property-vocab/title-type-no-refines"


def main() -> None:
    info = eb.load_set(
        SET, title="A title-type meta with no refines",
        description="The template's metadata gets <meta property=\"title-type\">main</meta>, with no refines attribute. Does a validator reject it?",
        subject="EPUB 3.3 package document")
    files = pv.title_type_no_refines(epub3.package(info))
    out = eb.write_epub(info.book_dir / "title-type-no-refines.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
