# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-custom-attributes/custom-attribute-w3-in-path/custom-attribute-w3-in-path.epub: A custom attribute whose namespace has w3.org in its path.

The EPUB 3 template's files with one change for this set, made with
scripts/lib/resourcevariants.py.

Run: python3 scripts/epub-3.3/content/sec-xhtml-custom-attributes/custom-attribute-w3-in-path/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-custom-attributes/custom-attribute-w3-in-path"


def doc(inner: str) -> str:
    return epub3.xhtml("Content", pv.section(inner))


def main() -> None:
    info = eb.load_set(
        SET, title='A custom attribute whose namespace has w3.org in its path',
        description='Start from custom-attribute, and change the namespace from https://example.org/epub-test-books/ns to https://example.org/w3.org/epub-test-books. The host is still example.org; w3.org is a path segment. Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=doc('    <p xmlns:x="https://example.org/w3.org/epub-test-books" x:data="1">Content.</p>'))
    out = eb.write_epub(info.book_dir / "custom-attribute-w3-in-path.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
