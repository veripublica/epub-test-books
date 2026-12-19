# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/attrdef-refines/refines-path-no-fragment/refines-path-no-fragment.epub: refines with a path to a resource, refines="content.xhtml".

The EPUB 3 template's files with one change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/attrdef-refines/refines-path-no-fragment/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/attrdef-refines/refines-path-no-fragment"


def main() -> None:
    info = eb.load_set(
        SET, title='refines with a path to a resource, refines="content.xhtml"',
        description='In package.opf, the metadata gets <meta refines="content.xhtml" property="dcterms:title">Content</meta>: the refines names the content document by its path, with no fragment. Does a validator accept it?',
        subject="EPUB 3.3 package document")
    files = pv.refines_path(epub3.package(info))
    out = eb.write_epub(info.book_dir / "refines-path-no-fragment.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
