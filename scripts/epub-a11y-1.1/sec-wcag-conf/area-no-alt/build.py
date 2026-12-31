# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-wcag-conf/area-no-alt/area-no-alt.epub: An area with href and no alt.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-wcag-conf/area-no-alt/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-a11y-1.1/sec-wcag-conf/area-no-alt"


def main() -> None:
    info = eb.load_set(
        SET, title='An area with href and no alt',
        description='In an image map, an area with href has none of alt, aria-labelledby, aria-label and title. Does an accessibility check report it?',
        subject="EPUB Accessibility 1.1")
    files = av.image_with_alternative(epub3.package(info, content=av.doc(epub3, '    <p><img src="image.jpg" alt="A small gray square." usemap="#map"/></p><map name="map"><area shape="rect" coords="0,0,5,5" href="about.xhtml"/></map>'), extra=[rv.JPG]))
    out = eb.write_epub(info.book_dir / "area-no-alt.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
