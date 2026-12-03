# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/th-scope-unknown/th-scope-unknown.epub: A th with a scope value HTML does not define.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/th-scope-unknown/build.py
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

SET = "epub-3.3/content/sec-xhtml-req/th-scope-unknown"


def main() -> None:
    info = eb.load_set(
        SET, title='A th with a scope value HTML does not define',
        description='In content.xhtml, a th has scope="x". Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <table>\n      <tr><th scope="x">Year</th></tr>\n      <tr><td>1900</td></tr>\n    </table>')))
    out = eb.write_epub(info.book_dir / "th-scope-unknown.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
