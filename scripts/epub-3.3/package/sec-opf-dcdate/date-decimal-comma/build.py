# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-opf-dcdate/date-decimal-comma/date-decimal-comma.epub: A time with a decimal comma, 2010-01-01T10:00:00,5Z (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/package/sec-opf-dcdate/date-decimal-comma/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-opf-dcdate/date-decimal-comma"


def main() -> None:
    info = eb.load_set(
        SET, title='A time with a decimal comma, 2010-01-01T10:00:00,5Z (valid)',
        description='The dc:date is 2010-01-01T10:00:00,5Z, a time with a decimal fraction, whose sign may be a comma or a full stop. Does a validator accept it without a warning?',
        subject="EPUB 3.3 package document")
    files = pv._sub(epub3.package(info), r"<dc:date>[^<]*</dc:date>", "<dc:date>2010-01-01T10:00:00,5Z</dc:date>")
    out = eb.write_epub(info.book_dir / "date-decimal-comma.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
