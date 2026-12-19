# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.4/linked-not-in-spine/linked-not-in-spine.epub: A linked XHTML document in the manifest but not in the spine.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/package/Section2.4/linked-not-in-spine/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/package/Section2.4/linked-not-in-spine"


def main() -> None:
    info = eb.load_set(
        SET, title='A linked XHTML document in the manifest but not in the spine',
        description='OEBPS/extra.xhtml is added to the manifest only, with no itemref, and content.xhtml links to it. Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.doc(epub2, '    <p><a href="extra.xhtml">Extra</a></p>'), extra=[e2.extra_item(epub2)])
    out = eb.write_epub(info.book_dir / "linked-not-in-spine.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
