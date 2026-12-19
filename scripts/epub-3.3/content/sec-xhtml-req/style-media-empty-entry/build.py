# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/style-media-empty-entry/style-media-empty-entry.epub: A media with an empty entry between two queries.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/style-media-empty-entry/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minijpeg  # noqa: E402,F401
import packagevariants as pv  # noqa: E402,F401
import resourcevariants as rv  # noqa: E402,F401

SET = "epub-3.3/content/sec-xhtml-req/style-media-empty-entry"


def main() -> None:
    info = eb.load_set(
        SET, title='A media with an empty entry between two queries',
        description='In content.xhtml, a style element has media="screen,,print". Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=rv.head_add(epub3.content_doc(), '<style media="screen,,print">p { margin: 0; }</style>'))
    out = eb.write_epub(info.book_dir / "style-media-empty-entry.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
