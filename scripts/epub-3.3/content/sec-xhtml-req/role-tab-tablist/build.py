# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/role-tab-tablist/role-tab-tablist.epub: A list item with the role tab in a tablist (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/role-tab-tablist/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/role-tab-tablist"


def main() -> None:
    info = eb.load_set(
        SET, title='A list item with the role tab in a tablist (valid)',
        description='In content.xhtml, a ul has role="tablist", and its li has role="tab". Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <ul role="tablist"><li role="tab" tabindex="0" aria-selected="true">One</li></ul>')))
    out = eb.write_epub(info.book_dir / "role-tab-tablist.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
