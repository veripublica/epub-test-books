# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section1.4.1.2/entity-nbsp-no-doctype/entity-nbsp-no-doctype.epub: &nbsp; in an EPUB 2 document without a DOCTYPE.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/ops/Section1.4.1.2/entity-nbsp-no-doctype/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/ops/Section1.4.1.2/entity-nbsp-no-doctype"


def main() -> None:
    info = eb.load_set(
        SET, title='&nbsp; in an EPUB 2 document without a DOCTYPE',
        description='content.xhtml has no DOCTYPE and holds &nbsp;. Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    content = ov.swap(ov.doc(epub2, '    <p>It is 10&nbsp;km away.</p>'), '<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.1//EN" "http://www.w3.org/TR/xhtml11/DTD/xhtml11.dtd">\n', '')
    files = epub2.package(info, content=content)
    out = eb.write_epub(info.book_dir / "entity-nbsp-no-doctype.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
