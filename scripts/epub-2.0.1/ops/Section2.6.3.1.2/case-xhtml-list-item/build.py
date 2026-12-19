# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section2.6.3.1.2/case-xhtml-list-item/case-xhtml-list-item.epub: An li inside an ops:case, outside any list.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/ops/Section2.6.3.1.2/case-xhtml-list-item/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section2.6.3.1.2/case-xhtml-list-item"


def main() -> None:
    info = eb.load_set(
        SET, title='An li inside an ops:case, outside any list',
        description='In content.xhtml, an ops:case holds an XHTML li that has no list around it. The ops:default holds a p. Does a validator accept it?',
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.doc(epub2, '    <ops:switch xmlns:ops="http://www.idpf.org/2007/ops"><ops:case required-namespace="http://www.w3.org/1999/xhtml"><li xmlns="http://www.w3.org/1999/xhtml">a</li></ops:case><ops:default><p>a</p></ops:default></ops:switch>'))
    files = ov.without_doctype(files)
    out = eb.write_epub(info.book_dir / "case-xhtml-list-item.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
