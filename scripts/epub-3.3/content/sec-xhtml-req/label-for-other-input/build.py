# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/label-for-other-input/label-for-other-input.epub: A label that names one input and holds another.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/label-for-other-input/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/label-for-other-input"


def main() -> None:
    info = eb.load_set(
        SET, title='A label that names one input and holds another',
        description='In content.xhtml, a label has the id of one input in for and holds another input. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><input type="text" id="q"/> <label for="q">Name <input type="text" id="z"/></label></p>')))
    out = eb.write_epub(info.book_dir / "label-for-other-input.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
