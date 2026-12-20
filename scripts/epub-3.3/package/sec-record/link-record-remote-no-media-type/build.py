# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-record/link-record-remote-no-media-type/link-record-remote-no-media-type.epub: A record link outside the container with no media-type.

The EPUB 3 template's files with one change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-record/link-record-remote-no-media-type/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-record/link-record-remote-no-media-type"


def main() -> None:
    info = eb.load_set(
        SET, title='A record link outside the container with no media-type',
        description='The package metadata gets <link rel="record" href="https://example.org/epub-test-books/record.xml"/>, a remote record with no media-type. Does a validator reject it?',
        subject="EPUB 3.3 package document")
    files = pv._add_metadata(epub3.package(info), f'<link rel="record" href="{pv.REMOTE_RECORD}"/>')
    out = eb.write_epub(info.book_dir / "link-record-remote-no-media-type.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
