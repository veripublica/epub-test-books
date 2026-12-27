# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container-iri/svg-marker-start-file-missing/svg-marker-start-file-missing.epub: An SVG marker-start attribute that names a missing file.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/ocf/sec-container-iri/svg-marker-start-file-missing/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/ocf/sec-container-iri/svg-marker-start-file-missing"
SHAPE = '<polyline marker-start="url(missing.svg#m)" points="5,35 20,5 35,35" fill="none" stroke="gray"/>'


def main() -> None:
    info = eb.load_set(
        SET, title='An SVG marker-start attribute that names a missing file',
        description='In content.xhtml, an inline SVG polyline has marker-start="url(missing.svg#m)". missing.svg is not in the container and not in the manifest. Does a validator reject it?',
        subject="EPUB 3.3 OCF")
    doc = epub3.xhtml("Content", pv.section(rv.inline_svg(SHAPE)))
    files = rv.content_properties(pv.book_has_image(epub3.package(info, content=doc)), "svg")
    out = eb.write_epub(info.book_dir / "svg-marker-start-file-missing.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
