# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-wcag-conf/language-on-body-only/language-on-body-only.epub: xml:lang on body and not on html.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-wcag-conf/language-on-body-only/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-a11y-1.1/sec-wcag-conf/language-on-body-only"


def main() -> None:
    info = eb.load_set(
        SET, title='xml:lang on body and not on html',
        description='content.xhtml has xml:lang on body and no language on html. Does an accessibility check accept it?',
        subject="EPUB Accessibility 1.1")
    content = rv.swap(epub3.content_doc(), ' xml:lang="en" lang="en"', "")
    files = epub3.package(info, content=rv.swap(content, "<body>", '<body xml:lang="en">'))
    out = eb.write_epub(info.book_dir / "language-on-body-only.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
