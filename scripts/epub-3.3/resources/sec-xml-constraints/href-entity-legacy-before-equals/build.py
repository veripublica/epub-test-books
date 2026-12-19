# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/resources/sec-xml-constraints/href-entity-legacy-before-equals/href-entity-legacy-before-equals.epub: A link whose href has &copy= with no semicolon.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/resources/sec-xml-constraints/href-entity-legacy-before-equals/build.py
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

SET = "epub-3.3/resources/sec-xml-constraints/href-entity-legacy-before-equals"


def main() -> None:
    info = eb.load_set(
        SET, title='A link whose href has &copy= with no semicolon',
        description='In content.xhtml, a link has href="https://example.org/page?a=1&copy=2": an ampersand that is not escaped as &amp;, before a name that is also an entity. Does a validator reject it?',
        subject="EPUB 3.3 publication resources")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><a href="https://example.org/page?a=1&copy=2">A link</a></p>')))
    out = eb.write_epub(info.book_dir / "href-entity-legacy-before-equals.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
