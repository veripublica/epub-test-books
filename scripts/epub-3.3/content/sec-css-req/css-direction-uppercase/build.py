# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-css-req/css-direction-uppercase/css-direction-uppercase.epub: The CSS direction property written in upper case, DIRECTION.

The EPUB 3 template's files with one change for this set, made with
scripts/lib/resourcevariants.py.

Run: python3 scripts/epub-3.3/content/sec-css-req/css-direction-uppercase/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/content/sec-css-req/css-direction-uppercase"


def doc(inner: str) -> str:
    return epub3.xhtml("Content", pv.section(inner))


def main() -> None:
    info = eb.load_set(
        SET, title='The CSS direction property written in upper case, DIRECTION',
        description='style.css holds p { DIRECTION: rtl; }, the property name in upper case. Does a validator reject it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=rv.head_link(doc("    <p>Content.</p>"), "style.css"), extra=[("style", "style.css", "text/css", "", "p { DIRECTION: rtl; }\n")])
    out = eb.write_epub(info.book_dir / "css-direction-uppercase.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
