# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section2.5.1/dtbook-inline-svg/dtbook-inline-svg.epub: Inline SVG in a DTBook content document.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/ops/Section2.5.1/dtbook-inline-svg/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section2.5.1/dtbook-inline-svg"


def main() -> None:
    info = eb.load_set(
        SET, title='Inline SVG in a DTBook content document',
        description='The DTBook book of dtbook-content-document (content.xml, application/x-dtbook+xml) gains an svg element in the SVG namespace inside its level1, after the p: the 40 by 40 gray square from svg-inline. The document\'s internal subset declares svg and rect with their attributes and adds svg to the DTD\'s externalblock hook with <!ENTITY % externalblock "| svg">, so the document stays valid against the DTBook DTD as extended. Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    files = ov.dtbook_book(epub2.package(info), ov.dtbook_doc(info, ov.DTBOOK_SVG_SUBSET, ov.DTBOOK_SVG))
    out = eb.write_epub(info.book_dir / "dtbook-inline-svg.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
