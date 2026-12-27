# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container-iri/svg-filter-file/svg-filter-file.epub: An SVG filter attribute that names a file in the book (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/ocf/sec-container-iri/svg-filter-file/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/ocf/sec-container-iri/svg-filter-file"
SHAPE = '<rect filter="url(filters.svg#f)" width="40" height="40" fill="gray"/>'
FILTER = '<filter id="f"><feGaussianBlur stdDeviation="2"/></filter>'


def main() -> None:
    info = eb.load_set(
        SET, title='An SVG filter attribute that names a file in the book (valid)',
        description='In content.xhtml, an inline SVG rect has filter="url(filters.svg#f)". filters.svg is in the container and in the manifest, and has the filter element. Does a validator accept it?',
        subject="EPUB 3.3 OCF")
    doc = epub3.xhtml("Content", pv.section(rv.inline_svg(SHAPE)))
    files = rv.add_item(pv.book_has_image(epub3.package(info, content=doc)),
                        '<item id="filters" href="filters.svg" media-type="image/svg+xml"/>')
    files = rv.content_properties(files, "svg")
    files.append(("OEBPS/filters.svg", rv.standalone_svg(FILTER)[-1]))
    out = eb.write_epub(info.book_dir / "svg-filter-file.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
