# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.6/guide-type-unlisted/guide-type-unlisted.epub: A guide reference whose type is not a listed value and does not begin with other..

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/package/Section2.6/guide-type-unlisted/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/package/Section2.6/guide-type-unlisted"


def main() -> None:
    info = eb.load_set(
        SET, title='A guide reference whose type is not a listed value and does not begin with other.',
        description='The package document\'s guide holds <reference type="intro" title="Contents" href="content.xhtml"/>. The book is guide-valid with type="toc" changed to type="intro". Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    files = e2.after_spine(epub2.package(info), '<guide><reference type="intro" title="Contents" href="content.xhtml"/></guide>')
    out = eb.write_epub(info.book_dir / "guide-type-unlisted.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
