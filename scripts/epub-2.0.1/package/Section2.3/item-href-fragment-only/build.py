# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.3/item-href-fragment-only/item-href-fragment-only.epub: A manifest item with href="#x".

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.3/item-href-fragment-only/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/package/Section2.3/item-href-fragment-only"


def main() -> None:
    info = eb.load_set(
        SET, title='A manifest item with href="#x"',
        description='In package.opf, a manifest item has href="#x". Does a validator reject it?',
        subject="EPUB 2.0.1 package")
    files = e2.add_item(epub2.package(info), '<item id="extra" href="#x" media-type="application/oebps-package+xml" fallback="content"/>')
    out = eb.write_epub(info.book_dir / "item-href-fragment-only.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
