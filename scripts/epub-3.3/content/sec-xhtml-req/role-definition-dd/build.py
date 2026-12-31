# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/role-definition-dd/role-definition-dd.epub: A dd with the role definition.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/role-definition-dd/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/role-definition-dd"


def main() -> None:
    info = eb.load_set(
        SET, title='A dd with the role definition',
        description='In content.xhtml, a dd has role="definition". Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <dl><dt>EPUB</dt><dd role="definition">A format for books.</dd></dl>')))
    out = eb.write_epub(info.book_dir / "role-definition-dd.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
