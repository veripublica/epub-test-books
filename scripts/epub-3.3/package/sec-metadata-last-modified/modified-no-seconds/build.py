# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-metadata-last-modified/modified-no-seconds/modified-no-seconds.epub: dcterms:modified without seconds.

The EPUB 3 template's files with one change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-metadata-last-modified/modified-no-seconds/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-metadata-last-modified/modified-no-seconds"


def main() -> None:
    info = eb.load_set(
        SET, title='dcterms:modified without seconds',
        description='The dcterms:modified value stops at the minutes, 2026-12-19T00:00Z, with no seconds. Does a validator reject it?',
        subject="EPUB 3.3 package document")
    files = pv.modified_no_seconds(epub3.package(info))
    out = eb.write_epub(info.book_dir / "modified-no-seconds.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
