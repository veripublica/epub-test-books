# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/input-autocomplete-unknown/input-autocomplete-unknown.epub: An input with an autocomplete value HTML does not define.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/input-autocomplete-unknown/build.py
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

SET = "epub-3.3/content/sec-xhtml-req/input-autocomplete-unknown"


def main() -> None:
    info = eb.load_set(
        SET, title='An input with an autocomplete value HTML does not define',
        description='In content.xhtml, an input has autocomplete="foo". Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><input type="text" autocomplete="foo" aria-label="Word"/></p>')))
    out = eb.write_epub(info.book_dir / "input-autocomplete-unknown.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
