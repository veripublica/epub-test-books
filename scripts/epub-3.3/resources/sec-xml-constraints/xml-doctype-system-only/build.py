# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/resources/sec-xml-constraints/xml-doctype-system-only/xml-doctype-system-only.epub: A document type with only the XHTML 1.1 system identifier.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/resources/sec-xml-constraints/xml-doctype-system-only/build.py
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

SET = "epub-3.3/resources/sec-xml-constraints/xml-doctype-system-only"


def main() -> None:
    info = eb.load_set(
        SET, title='A document type with only the XHTML 1.1 system identifier',
        description='The DOCTYPE of content.xhtml has the system identifier of the XHTML 1.1 DTD and no public identifier. Does a validator reject it?',
        subject="EPUB 3.3 publication resources")
    files = epub3.package(info, content=rv.swap(epub3.content_doc(), '<!DOCTYPE html>', '<!DOCTYPE html SYSTEM "http://www.w3.org/TR/xhtml11/DTD/xhtml11.dtd">'))
    out = eb.write_epub(info.book_dir / "xml-doctype-system-only.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
