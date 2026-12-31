# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-trailing-text/conforms-to-trailing-text.epub: A conformance claim with more text after the level.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-trailing-text/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-trailing-text"


def main() -> None:
    info = eb.load_set(
        SET, title='A conformance claim with more text after the level',
        description='The conformance claim is EPUB Accessibility 1.1 - WCAG 2.1 Level AA (self-assessed). Does an accessibility check report the text after the level?',
        subject="EPUB Accessibility 1.1")
    files = av.claim(epub3.package(info), 'EPUB Accessibility 1.1 - WCAG 2.1 Level AA (self-assessed)')
    out = eb.write_epub(info.book_dir / "conforms-to-trailing-text.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
