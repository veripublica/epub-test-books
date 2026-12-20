# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-prefix-attr/package-prefix-default-vocab/package-prefix-default-vocab.epub: A prefix on package for the Meta Properties Vocabulary's own URL.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-prefix-attr/package-prefix-default-vocab/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-prefix-attr/package-prefix-default-vocab"


def main() -> None:
    info = eb.load_set(
        SET, title="A prefix on package for the Meta Properties Vocabulary's own URL",
        description="In package.opf, package gets prefix=\"m: http://idpf.org/epub/vocab/package/meta/#\". No property uses m. Does a validator reject it?",
        subject="EPUB 3.3 package document")
    files = pv.package_prefix(epub3.package(info), "m: http://idpf.org/epub/vocab/package/meta/#")
    out = eb.write_epub(info.book_dir / "package-prefix-default-vocab.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
