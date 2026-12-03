# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section1.4.1.2/doctype-public-id-line-break/doctype-public-id-line-break.epub: The XHTML 1.1 public identifier with a line break in it (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/ops/Section1.4.1.2/doctype-public-id-line-break/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/ops/Section1.4.1.2/doctype-public-id-line-break"


def main() -> None:
    info = eb.load_set(
        SET, title='The XHTML 1.1 public identifier with a line break in it (valid)',
        description="In the DOCTYPE of content.xhtml, the public identifier has a line break and two spaces where the DTD's own has one space. Does a validator accept it?",
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.swap(epub2.content_doc(), '-//W3C//DTD XHTML 1.1//EN', '-//W3C//DTD XHTML\n  1.1//EN'))
    out = eb.write_epub(info.book_dir / "doctype-public-id-line-break.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
