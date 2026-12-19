# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section1.4.1.3/dtbook-content-document/dtbook-content-document.epub: A DTBook content document in the spine.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/ops/Section1.4.1.3/dtbook-content-document/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section1.4.1.3/dtbook-content-document"


def main() -> None:
    info = eb.load_set(
        SET, title='A DTBook content document in the spine',
        description='The EPUB 2 template\'s content.xhtml is replaced by content.xml, a DTBook document with the media type application/x-dtbook+xml. It has the dtbook-2005-2.dtd DOCTYPE, version="2005-2" and the DTBook namespace on dtbook, meta elements for dtb:uid (the package\'s identifier) and dc:Title in head, a doctitle in frontmatter, and one level1 with an h1 and a p in bodymatter. The manifest item, the spine and the NCX point to it. Does a validator accept it?',
        subject="EPUB 2.0.1 content documents")
    files = ov.dtbook_book(epub2.package(info), ov.dtbook_doc(info))
    out = eb.write_epub(info.book_dir / "dtbook-content-document.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
