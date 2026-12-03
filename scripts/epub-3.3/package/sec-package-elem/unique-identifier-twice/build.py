# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-package-elem/unique-identifier-twice/unique-identifier-twice.epub: A package start tag with unique-identifier twice.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/package/sec-package-elem/unique-identifier-twice/build.py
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

SET = "epub-3.3/package/sec-package-elem/unique-identifier-twice"


def main() -> None:
    info = eb.load_set(
        SET, title='A package start tag with unique-identifier twice',
        description='In package.opf, the package start tag has unique-identifier="uid" twice. Does a validator reject it?',
        subject="EPUB 3.3 package document")
    files = pv.unique_identifier_twice(epub3.package(info))
    out = eb.write_epub(info.book_dir / "unique-identifier-twice.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
