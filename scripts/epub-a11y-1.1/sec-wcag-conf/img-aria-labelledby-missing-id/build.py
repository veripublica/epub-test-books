# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-wcag-conf/img-aria-labelledby-missing-id/img-aria-labelledby-missing-id.epub: An img whose aria-labelledby names no element.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-wcag-conf/img-aria-labelledby-missing-id/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-a11y-1.1/sec-wcag-conf/img-aria-labelledby-missing-id"


def main() -> None:
    info = eb.load_set(
        SET, title='An img whose aria-labelledby names no element',
        description='The only attribute of an img that could name it is aria-labelledby="nope", and no element has that id. Does an accessibility check report it?',
        subject="EPUB Accessibility 1.1")
    files = av.image_no_alternative(epub3.package(info, content=av.doc(epub3, '    <p><img src="image.jpg" aria-labelledby="nope"/></p>'), extra=[rv.JPG]))
    out = eb.write_epub(info.book_dir / "img-aria-labelledby-missing-id.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
