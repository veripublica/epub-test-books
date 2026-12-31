# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-wcag-url/conforms-to-wcag-url.epub: dcterms:conformsTo with the URL of WCAG 2.1.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-wcag-url/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-wcag-url"


def main() -> None:
    info = eb.load_set(
        SET, title='dcterms:conformsTo with the URL of WCAG 2.1',
        description='dcterms:conformsTo has the value https://www.w3.org/TR/WCAG21/. Does an accessibility check take it for a malformed claim?',
        subject="EPUB Accessibility 1.1")
    files = av.claim(epub3.package(info), 'https://www.w3.org/TR/WCAG21/')
    out = eb.write_epub(info.book_dir / "conforms-to-wcag-url.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
