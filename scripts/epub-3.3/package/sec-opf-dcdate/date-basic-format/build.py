# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-opf-dcdate/date-basic-format/date-basic-format.epub: A date in the basic format, 20100101 (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/package/sec-opf-dcdate/date-basic-format/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-opf-dcdate/date-basic-format"


def main() -> None:
    info = eb.load_set(
        SET, title='A date in the basic format, 20100101 (valid)',
        description='The dc:date is 20100101, the basic format of a calendar date, with no hyphens. Does a validator accept it without a warning?',
        subject="EPUB 3.3 package document")
    files = pv._sub(epub3.package(info), r"<dc:date>[^<]*</dc:date>", "<dc:date>20100101</dc:date>")
    out = eb.write_epub(info.book_dir / "date-basic-format.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
