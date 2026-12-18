# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section1.4.1.2/xmlns-spaces-around-equals/xmlns-spaces-around-equals.epub: An html start tag with spaces around the = of xmlns (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/ops/Section1.4.1.2/xmlns-spaces-around-equals/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/ops/Section1.4.1.2/xmlns-spaces-around-equals"


def main() -> None:
    info = eb.load_set(
        SET, title='An html start tag with spaces around the = of xmlns (valid)',
        description='In content.xhtml, the html start tag has xmlns = "http://www.w3.org/1999/xhtml", with a space on each side of =. Does a validator accept it?',
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.swap(epub2.content_doc(), '<html xmlns="http://www.w3.org/1999/xhtml"', '<html xmlns = "http://www.w3.org/1999/xhtml"'))
    out = eb.write_epub(info.book_dir / "xmlns-spaces-around-equals.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
