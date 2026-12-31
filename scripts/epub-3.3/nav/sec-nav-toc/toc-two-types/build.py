# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/nav/sec-nav-toc/toc-two-types/toc-two-types.epub: A toc nav with a second epub:type value (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/nav/sec-nav-toc/toc-two-types/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import navvariants as nv  # noqa: E402

SET = "epub-3.3/nav/sec-nav-toc/toc-two-types"


def main() -> None:
    info = eb.load_set(
        SET, title='A toc nav with a second epub:type value (valid)',
        description='The nav of the table of contents has epub:type="toc backmatter". Does a validator see that the navigation document has a toc nav?',
        subject="EPUB 3.3 navigation document")
    files = nv.toc_two_types(epub3.package(info))
    out = eb.write_epub(info.book_dir / "toc-two-types.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
