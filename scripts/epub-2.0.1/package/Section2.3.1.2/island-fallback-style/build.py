# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.3.1.2/island-fallback-style/island-fallback-style.epub: An out-of-line XML island in the spine with only fallback-style.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/package/Section2.3.1.2/island-fallback-style/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/package/Section2.3.1.2/island-fallback-style"


def main() -> None:
    info = eb.load_set(
        SET, title='An out-of-line XML island in the spine with only fallback-style',
        description='The EPUB 2 template gains note.xml, a small XML document in its own namespace (https://example.org/ns/note) with an internal DTD subset that declares its one element and that element\'s xmlns attribute, so it is valid against its own schema. Its manifest item has a +xml media type that is not an OPS one, required-namespace="https://example.org/ns/note" and fallback-style pointing to the item of note.css, a stylesheet with a rule for the island\'s element. It has no fallback. The island is in the spine after content.xhtml. Does a validator accept it?',
        subject="EPUB 2.0.1 content documents")
    files = ov.island_book(epub2.package(info))
    out = eb.write_epub(info.book_dir / "island-fallback-style.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
