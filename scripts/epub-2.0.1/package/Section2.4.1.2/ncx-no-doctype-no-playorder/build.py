# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.4.1.2/ncx-no-doctype-no-playorder/ncx-no-doctype-no-playorder.epub: An NCX with no DOCTYPE and no playOrder (valid).

The EPUB 2 template's files with one change for this set, made with
scripts/lib/epub2variants.py.

Run: python3 scripts/epub-2.0.1/package/Section2.4.1.2/ncx-no-doctype-no-playorder/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-2.0.1/package/Section2.4.1.2/ncx-no-doctype-no-playorder"


def main() -> None:
    info = eb.load_set(
        SET, title='An NCX with no DOCTYPE and no playOrder (valid)',
        description='toc.ncx has no DOCTYPE, and its navPoint elements have no playOrder. Does a validator accept it?',
        subject="EPUB 2.0.1 package")
    files = epub2.package(info); files = e2.ncx(files, '<!DOCTYPE ncx PUBLIC "-//NISO//DTD ncx 2005-1//EN" "http://www.daisy.org/z3986/2005/ncx-2005-1.dtd">\n', "")
    files = e2.ncx(files, ' playOrder="1"', "")
    files = e2.ncx(files, ' playOrder="2"', "")
    out = eb.write_epub(info.book_dir / "ncx-no-doctype-no-playorder.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
