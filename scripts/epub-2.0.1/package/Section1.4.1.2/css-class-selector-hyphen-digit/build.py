# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section1.4.1.2/css-class-selector-hyphen-digit/css-class-selector-hyphen-digit.epub: An EPUB 2 stylesheet with a class selector that is not an identifier, p.-1.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section1.4.1.2/css-class-selector-hyphen-digit/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/package/Section1.4.1.2/css-class-selector-hyphen-digit"


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 2 stylesheet with a class selector that is not an identifier, p.-1',
        description='style.css holds p.-1 { margin: 0; }. Does a validator reject the book?',
        subject="EPUB 2.0.1 package")
    content = ov.doc(epub2, "    <p>Content.</p>", [ov.LINK])
    files = epub2.package(info, content=content, extra=[ov.css("p.-1 { margin: 0; }\n")])
    out = eb.write_epub(info.book_dir / "css-class-selector-hyphen-digit.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
