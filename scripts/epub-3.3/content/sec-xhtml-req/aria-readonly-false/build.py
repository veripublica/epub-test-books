# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/aria-readonly-false/aria-readonly-false.epub: aria-readonly="false" on an input with readonly.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/aria-readonly-false/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/aria-readonly-false"


def main() -> None:
    info = eb.load_set(
        SET, title='aria-readonly="false" on an input with readonly',
        description='In content.xhtml, a text input has readonly and aria-readonly="false". Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><label>Name <input type="text" readonly="" aria-readonly="false"/></label></p>')))
    out = eb.write_epub(info.book_dir / "aria-readonly-false.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
