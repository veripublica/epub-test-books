# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.3.1.2/island-no-required-namespace/island-no-required-namespace.epub: An out-of-line XML island with no required-namespace.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/package/Section2.3.1.2/island-no-required-namespace/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/package/Section2.3.1.2/island-no-required-namespace"


def main() -> None:
    info = eb.load_set(
        SET, title='An out-of-line XML island with no required-namespace',
        description="The book of island-fallback-style (note.xml in the spine, with an internal DTD subset that declares its element and that element's xmlns attribute, and fallback-style set to the ID of note.css's manifest item), with required-namespace removed from the island's manifest item. The island still declares its namespace in the document. Does a validator reject it?",
        subject="EPUB 2.0.1 content documents")
    files = ov.island_book(epub2.package(info), required_namespace=False)
    out = eb.write_epub(info.book_dir / "island-no-required-namespace.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
