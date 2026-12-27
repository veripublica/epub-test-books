# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/resources/sec-resource-locations/remote-svg-filter/remote-svg-filter.epub: An SVG filter attribute that names a remote file.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/resources/sec-resource-locations/remote-svg-filter/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/resources/sec-resource-locations/remote-svg-filter"
SHAPE = '<rect filter="url(https://example.org/epub-test-books/filters.svg#f)" width="40" height="40" fill="gray"/>'


def main() -> None:
    info = eb.load_set(
        SET, title='An SVG filter attribute that names a remote file',
        description='In content.xhtml, an inline SVG rect has filter="url(https://example.org/epub-test-books/filters.svg#f)". The manifest lists the file at that address. Does a validator reject it?',
        subject="EPUB 3.3 publication resources")
    doc = epub3.xhtml("Content", pv.section(rv.inline_svg(SHAPE)))
    files = rv.add_item(pv.book_has_image(epub3.package(info, content=doc)),
                        f'<item id="remote" href="{rv.REMOTE}filters.svg" media-type="image/svg+xml"/>')
    files = rv.content_properties(files, "remote-resources svg")
    out = eb.write_epub(info.book_dir / "remote-svg-filter.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
