# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-voicing/link-voicing-refines/link-voicing-refines.epub: A voicing link that refines dc:title (valid).

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-voicing/link-voicing-refines/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-voicing/link-voicing-refines"


def main() -> None:
    info = eb.load_set(
        SET, title="A voicing link that refines dc:title (valid)",
        description="dc:title gets id=\"title\", and the metadata gets <link rel=\"voicing\" refines=\"#title\" href=\"https://example.org/epub-test-books/title.mp3\" media-type=\"audio/mpeg\"/>. The audio is outside the container, as the remote record in link-hreflang-malformed is, so nothing joins the container or the manifest, and the book's content still has no audio. Does a validator accept it?",
        subject="EPUB 3.3 package document")
    files = pv.link_voicing(pv.title_id(epub3.package(info)), refines=True)
    out = eb.write_epub(info.book_dir / "link-voicing-refines.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
