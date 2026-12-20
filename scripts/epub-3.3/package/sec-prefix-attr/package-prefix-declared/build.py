# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-prefix-attr/package-prefix-declared/package-prefix-declared.epub: A prefix declared on package and used in a meta property (valid).

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-prefix-attr/package-prefix-declared/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-prefix-attr/package-prefix-declared"


def main() -> None:
    info = eb.load_set(
        SET, title="A prefix declared on package and used in a meta property (valid)",
        description="In package.opf, package gets prefix=\"foo: https://example.org/epub-test-books/vocab#\", with no namespace, and the metadata gets <meta property=\"foo:bar\">Content.</meta>. It is prefix-declared moved from content.xhtml to the package document. Does a validator accept the book?",
        subject="EPUB 3.3 package document")
    files = pv.meta_foo_bar(pv.package_prefix(epub3.package(info), "foo: " + pv.VOCAB))
    out = eb.write_epub(info.book_dir / "package-prefix-declared.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
