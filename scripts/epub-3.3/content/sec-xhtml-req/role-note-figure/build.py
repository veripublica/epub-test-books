# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/role-note-figure/role-note-figure.epub: A figure with a figcaption and the role note.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/role-note-figure/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/role-note-figure"


def main() -> None:
    info = eb.load_set(
        SET, title='A figure with a figcaption and the role note',
        description='In content.xhtml, a figure with a figcaption has role="note". Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <figure role="note"><p>Content.</p><figcaption>A figure.</figcaption></figure>')))
    out = eb.write_epub(info.book_dir / "role-note-figure.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
