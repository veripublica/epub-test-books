# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-wcag-conf/img-role-presentation/img-role-presentation.epub: An img with role="presentation" and no alt.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-wcag-conf/img-role-presentation/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-a11y-1.1/sec-wcag-conf/img-role-presentation"


def main() -> None:
    info = eb.load_set(
        SET, title='An img with role="presentation" and no alt',
        description='An img has role="presentation" and no alt. Does an accessibility check leave the image alone, although the book is an invalid EPUB?',
        subject="EPUB Accessibility 1.1")
    files = av.image_decorative(epub3.package(info, content=av.doc(epub3, '    <p><img src="image.jpg" role="presentation"/> A paragraph with a decorative image.</p>'), extra=[rv.JPG]))
    out = eb.write_epub(info.book_dir / "img-role-presentation.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
