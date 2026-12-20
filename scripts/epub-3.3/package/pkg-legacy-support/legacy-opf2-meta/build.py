# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/pkg-legacy-support/legacy-opf2-meta/legacy-opf2-meta.epub: An EPUB 3 package with a legacy OPF 2 meta (valid).

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/pkg-legacy-support/legacy-opf2-meta/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/pkg-legacy-support/legacy-opf2-meta"


def main() -> None:
    info = eb.load_set(
        SET, title="An EPUB 3 package with a legacy OPF 2 meta (valid)",
        description="The EPUB 3 package document's metadata has a legacy OPF 2 meta, <meta name=\"schema:accessMode\" content=\"textual\"/>, the line the EPUB 2 template carries, next to the EPUB 3 meta with the same property. Does a validator accept it?",
        subject="EPUB 3.3 package document")
    files = pv.legacy_opf2_meta(epub3.package(info))
    out = eb.write_epub(info.book_dir / "legacy-opf2-meta.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
