# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-wcag-conf/input-image-no-name/input-image-no-name.epub: An input type="image" with no name.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-wcag-conf/input-image-no-name/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-a11y-1.1/sec-wcag-conf/input-image-no-name"


def main() -> None:
    info = eb.load_set(
        SET, title='An input type="image" with no name',
        description='An input type="image" has no alt, no other attribute that names it, and no label. Does an accessibility check report it?',
        subject="EPUB Accessibility 1.1")
    files = av.image_no_alternative(epub3.package(info, content=av.doc(epub3, '    <p><input type="image" src="image.jpg"/></p>'), extra=[rv.JPG]))
    out = eb.write_epub(info.book_dir / "input-image-no-name.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
