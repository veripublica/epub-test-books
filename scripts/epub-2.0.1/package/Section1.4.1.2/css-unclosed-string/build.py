# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section1.4.1.2/css-unclosed-string/css-unclosed-string.epub: An EPUB 2 stylesheet with a string that is never closed.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section1.4.1.2/css-unclosed-string/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/package/Section1.4.1.2/css-unclosed-string"


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 2 stylesheet with a string that is never closed',
        description='style.css holds @import "more.css, with no closing quote before the end of the file. Does a validator reject the book?',
        subject="EPUB 2.0.1 package")
    content = ov.doc(epub2, '    <p>Content.</p>', [ov.LINK])
    files = epub2.package(info, content=content, extra=[ov.css('@import "more.css'), ("more", "more.css", "text/css", "p { margin: 0; }\n")])
    out = eb.write_epub(info.book_dir / "css-unclosed-string.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
