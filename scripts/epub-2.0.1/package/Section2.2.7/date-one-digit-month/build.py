# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.2.7/date-one-digit-month/date-one-digit-month.epub: A date with a one-digit month and day, 2010-1-1.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.2.7/date-one-digit-month/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-2.0.1/package/Section2.2.7/date-one-digit-month"


def main() -> None:
    info = eb.load_set(
        SET, title='A date with a one-digit month and day, 2010-1-1',
        description='The publication date is 2010-1-1. Does a validator reject it?',
        subject="EPUB 2.0.1 package")
    files = e2.opf_re(epub2.package(info), r'<dc:date opf:event="publication">[^<]*</dc:date>',
                      '<dc:date opf:event="publication">2010-1-1</dc:date>')
    out = eb.write_epub(info.book_dir / "date-one-digit-month.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
