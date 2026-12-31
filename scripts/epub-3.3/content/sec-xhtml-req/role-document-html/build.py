# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/role-document-html/role-document-html.epub: An html element with the role document (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/role-document-html/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/role-document-html"


def main() -> None:
    info = eb.load_set(
        SET, title='An html element with the role document (valid)',
        description='The html element of content.xhtml has role="document". Does a validator accept the role?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=rv.swap(epub3.xhtml("Content", pv.section('    <p>Content.</p>')), 'lang="en">', 'lang="en" role="document">'))
    out = eb.write_epub(info.book_dir / "role-document-html.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
