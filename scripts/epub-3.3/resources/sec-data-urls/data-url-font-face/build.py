# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/resources/sec-data-urls/data-url-font-face/data-url-font-face.epub: A font as a data URL in @font-face, with the type font/truetype (valid).

The EPUB 3 template with one linked stylesheet, made with
scripts/lib/resourcevariants.py. The font is scripts/lib/minifont.py's.

Run: python3 scripts/epub-3.3/resources/sec-data-urls/data-url-font-face/build.py
"""

import base64
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minifont  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/resources/sec-data-urls/data-url-font-face"


def css() -> str:
    data = base64.b64encode(minifont.font()).decode("ascii")
    return ('@font-face { font-family: "Mini"; '
            f'src: url(data:font/truetype;charset=utf-8;base64,{data}); }}\n'
            'p { font-family: "Mini", serif; }\n')


def main() -> None:
    info = eb.load_set(
        SET, title='A font as a data URL in @font-face, with the type font/truetype (valid)',
        description='style.css holds an @font-face rule whose src is a data URL of a TrueType font, typed font/truetype. Does a validator accept the book?',
        subject="EPUB 3.3 publication resources")
    content = rv.head_link(epub3.xhtml("Content", pv.section('    <p>Content.</p>')), "style.css")
    files = epub3.package(info, content=content, extra=[("style", "style.css", "text/css", "", css().encode("utf-8"))])
    out = eb.write_epub(info.book_dir / "data-url-font-face.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
