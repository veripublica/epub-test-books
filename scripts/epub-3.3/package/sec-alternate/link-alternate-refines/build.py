# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-alternate/link-alternate-refines/link-alternate-refines.epub: An alternate link with refines.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-alternate/link-alternate-refines/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-alternate/link-alternate-refines"


def main() -> None:
    info = eb.load_set(
        SET, title="An alternate link with refines",
        description="The template gets a remote link like the record link of link-hreflang-malformed, with rel=\"alternate\" and refines=\"#content\", pointing at the content document's manifest item, as in layout-with-refines: <link rel=\"alternate\" refines=\"#content\" href=\"https://example.org/epub-test-books/package-alternate.xml\" media-type=\"application/xml\"/>. The remote resource is an alternate representation of the package document in XML. Does a validator reject it?",
        subject="EPUB 3.3 package document")
    files = pv.link_alternate_refines(epub3.package(info))
    out = eb.write_epub(info.book_dir / "link-alternate-refines.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
