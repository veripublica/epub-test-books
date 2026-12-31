# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/role-menuitemradio-radio/role-menuitemradio-radio.epub: A radio button with the role menuitemradio (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/role-menuitemradio-radio/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/role-menuitemradio-radio"


def main() -> None:
    info = eb.load_set(
        SET, title='A radio button with the role menuitemradio (valid)',
        description='In content.xhtml, an input of type radio in a menu has role="menuitemradio" and no aria-checked. Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <div role="menu" aria-label="Text size"><input type="radio" name="size" role="menuitemradio" aria-label="Small"/></div>')))
    out = eb.write_epub(info.book_dir / "role-menuitemradio-radio.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
