# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/a-target-no-href/a-target-no-href.epub: An a with target and no href.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/a-target-no-href/build.py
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

SET = "epub-3.3/content/sec-xhtml-req/a-target-no-href"


def main() -> None:
    info = eb.load_set(
        SET, title='An a with target and no href',
        description='In content.xhtml, an a has target="_blank" and no href. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><a target="_blank">About this book</a></p>')))
    out = eb.write_epub(info.book_dir / "a-target-no-href.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
