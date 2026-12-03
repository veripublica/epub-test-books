# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/form-method-uppercase/form-method-uppercase.epub: A form with method="POST" (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/form-method-uppercase/build.py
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

SET = "epub-3.3/content/sec-xhtml-req/form-method-uppercase"


def main() -> None:
    info = eb.load_set(
        SET, title='A form with method="POST" (valid)',
        description='In content.xhtml, a form has method="POST", in capital letters. Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <form action="about.xhtml" method="POST">\n      <p><button>Send</button></p>\n    </form>')))
    files = rv.content_properties(files, "scripted")
    out = eb.write_epub(info.book_dir / "form-method-uppercase.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
