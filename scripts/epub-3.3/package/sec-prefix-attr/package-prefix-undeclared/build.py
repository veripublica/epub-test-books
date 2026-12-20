# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-prefix-attr/package-prefix-undeclared/package-prefix-undeclared.epub: A meta property with a prefix the package document never declares.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-prefix-attr/package-prefix-undeclared/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-prefix-attr/package-prefix-undeclared"


def main() -> None:
    info = eb.load_set(
        SET, title="A meta property with a prefix the package document never declares",
        description="In package.opf, the metadata gets <meta property=\"foo:bar\">Content.</meta>. No prefix attribute is added to package. It is prefix-undeclared moved from content.xhtml to the package document. Does a validator reject it?",
        subject="EPUB 3.3 package document")
    files = pv.meta_foo_bar(epub3.package(info))
    out = eb.write_epub(info.book_dir / "package-prefix-undeclared.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
