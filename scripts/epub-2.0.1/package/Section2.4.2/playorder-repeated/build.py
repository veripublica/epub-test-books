# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.4.2/playorder-repeated/playorder-repeated.epub: An NCX with one playOrder value on two targets (valid).

The EPUB 2 template's files with one change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.4.2/playorder-repeated/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-2.0.1/package/Section2.4.2/playorder-repeated"


def main() -> None:
    info = eb.load_set(
        SET, title='An NCX with one playOrder value on two targets (valid)',
        description='In toc.ncx, both navPoint elements have playOrder="1", and they point to different documents. Does a validator accept it?',
        subject="EPUB 2.0.1 package")
    files = epub2.package(info)
    files = e2.ncx(files, ' playOrder="2"', ' playOrder="1"')
    out = eb.write_epub(info.book_dir / "playorder-repeated.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
