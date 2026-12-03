# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section1.4.1.1/unique-identifier-twice/unique-identifier-twice.epub: A package start tag with unique-identifier twice.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section1.4.1.1/unique-identifier-twice/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/package/Section1.4.1.1/unique-identifier-twice"


def main() -> None:
    info = eb.load_set(
        SET, title='A package start tag with unique-identifier twice',
        description='In package.opf, the package start tag has unique-identifier="uid" twice. Does a validator reject it?',
        subject="EPUB 2.0.1 package")
    files = e2.opf(epub2.package(info), ' unique-identifier="uid"', ' unique-identifier="uid" unique-identifier="uid"')
    out = eb.write_epub(info.book_dir / "unique-identifier-twice.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
