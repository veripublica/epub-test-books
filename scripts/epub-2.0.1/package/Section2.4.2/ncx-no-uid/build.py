# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.4.2/ncx-no-uid/ncx-no-uid.epub: An NCX with no meta for the unique identifier.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/package/Section2.4.2/ncx-no-uid/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/package/Section2.4.2/ncx-no-uid"


def main() -> None:
    info = eb.load_set(
        SET, title='An NCX with no meta for the unique identifier',
        description='In OEBPS/toc.ncx, the dtb:uid meta is removed. The head keeps dtb:depth, dtb:totalPageCount and dtb:maxPageNumber. Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    files = e2.ncx_re(epub2.package(info), r'    <meta name="dtb:uid" content="[^"]*"/>\n', '')
    out = eb.write_epub(info.book_dir / "ncx-no-uid.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
