# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/time-duration-components/time-duration-components.epub: A time with a duration such as 4h 18m 3s (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/time-duration-components/build.py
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

SET = "epub-3.3/content/sec-xhtml-req/time-duration-components"


def main() -> None:
    info = eb.load_set(
        SET, title='A time with a duration such as 4h 18m 3s (valid)',
        description='In content.xhtml, a time has datetime="4h 18m 3s". Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p>It took <time datetime="4h 18m 3s">a little over four hours</time>.</p>')))
    out = eb.write_epub(info.book_dir / "time-duration-components.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
