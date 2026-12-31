# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/nav/sec-nav-def-model/label-nested-img-alt/label-nested-img-alt.epub: A navigation image with alt, inside a span (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/nav/sec-nav-def-model/label-nested-img-alt/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import navvariants as nv  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/nav/sec-nav-def-model/label-nested-img-alt"


def main() -> None:
    info = eb.load_set(
        SET, title='A navigation image with alt, inside a span (valid)',
        description='A link in the toc nav holds only a span, and the span holds only an image with alt="Content". Does a validator accept the label?',
        subject="EPUB 3.3 navigation document")
    files = nv.label_nested_img_alt(pv.book_has_image(epub3.package(info, extra=[rv.JPG])))
    out = eb.write_epub(info.book_dir / "label-nested-img-alt.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
