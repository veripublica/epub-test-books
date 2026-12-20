# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-prefix-attr/package-prefix-dc-elements/package-prefix-dc-elements.epub: A prefix for the Dublin Core /elements/1.1/ namespace on package.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-prefix-attr/package-prefix-dc-elements/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-prefix-attr/package-prefix-dc-elements"


def main() -> None:
    info = eb.load_set(
        SET, title="A prefix for the Dublin Core /elements/1.1/ namespace on package",
        description="In package.opf, package gets prefix=\"dc: http://purl.org/dc/elements/1.1/\". No property uses dc. Does a validator reject it?",
        subject="EPUB 3.3 package document")
    files = pv.package_prefix(epub3.package(info), "dc: http://purl.org/dc/elements/1.1/")
    out = eb.write_epub(info.book_dir / "package-prefix-dc-elements.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
