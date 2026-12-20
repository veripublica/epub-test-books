# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-record/link-record-refines/link-record-refines.epub: A record link with refines.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-record/link-record-refines/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-record/link-record-refines"


def main() -> None:
    info = eb.load_set(
        SET, title="A record link with refines",
        description="The template gets the remote record link that link-hreflang-malformed uses, without its hreflang, plus refines=\"#content\", pointing at the content document's manifest item, as in layout-with-refines: <link rel=\"record\" refines=\"#content\" href=\"https://example.org/epub-test-books/record.xml\" media-type=\"application/xml\"/>. Does a validator reject it?",
        subject="EPUB 3.3 package document")
    files = pv.link_record_refines(epub3.package(info))
    out = eb.write_epub(info.book_dir / "link-record-refines.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
