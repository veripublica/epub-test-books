# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-wcag-conf/language-lang-only/language-lang-only.epub: lang with no xml:lang.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-wcag-conf/language-lang-only/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-a11y-1.1/sec-wcag-conf/language-lang-only"


def main() -> None:
    info = eb.load_set(
        SET, title='lang with no xml:lang',
        description='The html element of content.xhtml has lang="en" and no xml:lang. Does an accessibility check accept it?',
        subject="EPUB Accessibility 1.1")
    files = epub3.package(info, content=rv.swap(epub3.content_doc(), ' xml:lang="en" lang="en"', ' lang="en"'))
    out = eb.write_epub(info.book_dir / "language-lang-only.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
