# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/resources/sec-resource-locations/remote-font/remote-font.epub: A font outside the container.

The EPUB 3 template with one linked stylesheet, made with
scripts/lib/resourcevariants.py. The font is scripts/lib/minifont.py's.

Run: python3 scripts/epub-3.3/resources/sec-resource-locations/remote-font/build.py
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

SET = "epub-3.3/resources/sec-resource-locations/remote-font"


def css() -> str:
    return ('@font-face { font-family: "Mini"; '
            'src: url(https://example.org/epub-test-books/mini.woff2); }\n'
            'p { font-family: "Mini", serif; }\n')


def main() -> None:
    info = eb.load_set(
        SET, title='A font outside the container',
        description='EPUB 3.3 lists four kinds of resource that may be hosted outside the container. remote-audio covers audio; this issue asks for a font, as remote-font in epub-3.3/resources/sec-resource-locations/. style.css, linked from content.xhtml, holds @font-face { font-family: "Mini"; src: url(https://example.org/epub-test-books/mini.woff2); } and p { font-family: "Mini", serif; }, as in data-url-font-face with the data URL replaced. The font URL is a manifest item, font/woff2, and the style sheet\'s item has the remote-resources property. Does a validator accept it?',
        subject="EPUB 3.3 publication resources")
    content = rv.head_link(epub3.xhtml("Content", pv.section('    <p>Content.</p>')), "style.css")
    files = rv.add_item(epub3.package(info, content=content, extra=[("style", "style.css", "text/css", "remote-resources", css().encode("utf-8"))]), '<item id="remote" href="https://example.org/epub-test-books/mini.woff2" media-type="font/woff2"/>')
    out = eb.write_epub(info.book_dir / "remote-font.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
