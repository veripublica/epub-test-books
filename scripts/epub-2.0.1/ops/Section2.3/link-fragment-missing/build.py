# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section2.3/link-fragment-missing/link-fragment-missing.epub: A link to a fragment no element has.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/ops/Section2.3/link-fragment-missing/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section2.3/link-fragment-missing"


def main() -> None:
    info = eb.load_set(
        SET, title='A link to a fragment no element has',
        description='In content.xhtml, a new paragraph holds <a href="about.xhtml#nope">About this book</a>. about.xhtml has no element with the ID nope. Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.doc(epub2, '    <p><a href="about.xhtml#nope">About this book</a></p>'))
    out = eb.write_epub(info.book_dir / "link-fragment-missing.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
