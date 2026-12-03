# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section2.3.6/object-declare/object-declare.epub: An EPUB 2 object with declare (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/ops/Section2.3.6/object-declare/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/ops/Section2.3.6/object-declare"


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 2 object with declare (valid)',
        description='In content.xhtml, an object that shows a JPEG has declare="declare". Does a validator accept it?',
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.doc(epub2, '    <p><object id="square" declare="declare" data="image.jpg" type="image/jpeg">A small gray square.</object></p>'), extra=[ov.JPG])
    out = eb.write_epub(info.book_dir / "object-declare.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
