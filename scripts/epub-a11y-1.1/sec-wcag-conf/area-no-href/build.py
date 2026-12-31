# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-wcag-conf/area-no-href/area-no-href.epub: An area with neither href nor alt.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-wcag-conf/area-no-href/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-a11y-1.1/sec-wcag-conf/area-no-href"


def main() -> None:
    info = eb.load_set(
        SET, title='An area with neither href nor alt',
        description='In an image map, an area has no href and no alt. Does an accessibility check leave it alone?',
        subject="EPUB Accessibility 1.1")
    files = av.image_with_alternative(epub3.package(info, content=av.doc(epub3, '    <p><img src="image.jpg" alt="A small gray square." usemap="#map"/></p><map name="map"><area shape="rect" coords="0,0,5,5"/></map>'), extra=[rv.JPG]))
    out = eb.write_epub(info.book_dir / "area-no-href.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
