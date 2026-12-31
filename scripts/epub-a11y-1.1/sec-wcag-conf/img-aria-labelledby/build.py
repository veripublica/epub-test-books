# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-wcag-conf/img-aria-labelledby/img-aria-labelledby.epub: An img named by aria-labelledby, with no alt.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-wcag-conf/img-aria-labelledby/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-a11y-1.1/sec-wcag-conf/img-aria-labelledby"


def main() -> None:
    info = eb.load_set(
        SET, title='An img named by aria-labelledby, with no alt',
        description='An img has no alt, and its aria-labelledby names a paragraph with text. Does an accessibility check accept that as the text alternative, although the book is an invalid EPUB?',
        subject="EPUB Accessibility 1.1")
    files = av.image_with_alternative(epub3.package(info, content=av.doc(epub3, '    <p><img src="image.jpg" aria-labelledby="name"/></p><p id="name">A small gray square.</p>'), extra=[rv.JPG]))
    out = eb.write_epub(info.book_dir / "img-aria-labelledby.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
