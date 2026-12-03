# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/nav/sec-nav-toc/toc-aria-labelledby/toc-aria-labelledby.epub: A table of contents with aria-labelledby (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/nav/sec-nav-toc/toc-aria-labelledby/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minijpeg  # noqa: E402,F401
import packagevariants as pv  # noqa: E402,F401
import resourcevariants as rv  # noqa: E402,F401
import opsvariants as ov  # noqa: E402

SET = "epub-3.3/nav/sec-nav-toc/toc-aria-labelledby"


def main() -> None:
    info = eb.load_set(
        SET, title='A table of contents with aria-labelledby (valid)',
        description='In nav.xhtml, the nav with the table of contents has aria-labelledby="toc-title". Does a validator accept it?',
        subject="EPUB 3.3 navigation document")
    files = ov.edit(epub3.package(info), 'OEBPS/nav.xhtml', lambda t: ov.swap(t, '<nav epub:type="toc"', '<nav epub:type="toc" aria-labelledby="toc-title"'))
    files = ov.edit(files, 'OEBPS/nav.xhtml', lambda t: ov.swap(t, '<h1>', '<h1 id="toc-title">'))
    out = eb.write_epub(info.book_dir / "toc-aria-labelledby.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
