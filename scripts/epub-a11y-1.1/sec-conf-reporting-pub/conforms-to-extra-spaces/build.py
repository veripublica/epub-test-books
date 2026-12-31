# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-extra-spaces/conforms-to-extra-spaces.epub: A conformance claim with extra spaces and a line break.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-extra-spaces/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-extra-spaces"


def main() -> None:
    info = eb.load_set(
        SET, title='A conformance claim with extra spaces and a line break',
        description='The conformance claim has spaces around it, two spaces between two words and a line break in the middle. Does an accessibility check accept it?',
        subject="EPUB Accessibility 1.1")
    files = av.claim(epub3.package(info), '\n      EPUB  Accessibility 1.1 -\n      WCAG 2.1 Level AA\n    ')
    out = eb.write_epub(info.book_dir / "conforms-to-extra-spaces.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
