# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-wcag-conf/title-spaces/title-spaces.epub: A title that holds only spaces.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-wcag-conf/title-spaces/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-a11y-1.1/sec-wcag-conf/title-spaces"


def main() -> None:
    info = eb.load_set(
        SET, title='A title that holds only spaces',
        description='The title element of content.xhtml holds three spaces and nothing else. Does an accessibility check report that the document has no title?',
        subject="EPUB Accessibility 1.1")
    files = epub3.package(info, content=rv.swap(epub3.content_doc(), "<title>Content</title>", "<title>   </title>"))
    out = eb.write_epub(info.book_dir / "title-spaces.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
