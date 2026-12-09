# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section1.4.1.2/xml-declaration-after-whitespace/xml-declaration-after-whitespace.epub: An EPUB 2 content document with a line break before the XML declaration.

The EPUB 2 template's files, with a line break before content.xhtml's XML declaration.

Run: python3 scripts/epub-2.0.1/ops/Section1.4.1.2/xml-declaration-after-whitespace/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section1.4.1.2/xml-declaration-after-whitespace"


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 2 content document with a line break before the XML declaration',
        description='content.xhtml begins with a line break, and the XML declaration <?xml version="1.0" encoding="UTF-8"?> follows it. Does a validator reject it?',
        subject='EPUB 2.0.1 content documents')
    files = epub2.package(info, content="\n" + ov.doc(epub2, '    <p>Content.</p>'))
    out = eb.write_epub(info.book_dir / "xml-declaration-after-whitespace.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
