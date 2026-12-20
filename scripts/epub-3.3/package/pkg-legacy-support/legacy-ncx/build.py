# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/pkg-legacy-support/legacy-ncx/legacy-ncx.epub: An EPUB 3 package with a legacy NCX (valid).

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/pkg-legacy-support/legacy-ncx/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/pkg-legacy-support/legacy-ncx"


def epub2_template():
    """The EPUB 2 template's build module, loaded under another module name."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("epub2_template", ROOT / "scripts/templates/epub2-minimal/build.py")
    t2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t2)
    return t2


def main() -> None:
    info = eb.load_set(
        SET, title="An EPUB 3 package with a legacy NCX (valid)",
        description="The EPUB 3 package has a legacy NCX: OEBPS/toc.ncx, the NCX of the EPUB 2 template with dtb:uid set to this book's unique identifier, a manifest item <item id=\"ncx\" href=\"toc.ncx\" media-type=\"application/x-dtbncx+xml\"/>, and <spine toc=\"ncx\">. Does a validator accept it?",
        subject="EPUB 3.3 package document")
    t2 = epub2_template()
    ncx = t2.ncx(info, [("about.xhtml", "About this book"), ("content.xhtml", "Content")])
    files = pv.legacy_ncx(epub3.package(info), ncx)
    out = eb.write_epub(info.book_dir / "legacy-ncx.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
