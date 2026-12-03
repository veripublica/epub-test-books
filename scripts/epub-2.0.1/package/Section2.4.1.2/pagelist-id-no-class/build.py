# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.4.1.2/pagelist-id-no-class/pagelist-id-no-class.epub: An NCX pageList with id and no class (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.4.1.2/pagelist-id-no-class/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/package/Section2.4.1.2/pagelist-id-no-class"


def main() -> None:
    info = eb.load_set(
        SET, title='An NCX pageList with id and no class (valid)',
        description='In toc.ncx, a pageList has id="pages" and no class. Does a validator accept it?',
        subject="EPUB 2.0.1 package")
    files = e2.ncx(epub2.package(info), '  </navMap>\n', '  </navMap>\n  <pageList id="pages">\n    <navLabel><text>Pages</text></navLabel>\n    <pageTarget id="p1" type="normal" value="1" playOrder="2">\n      <navLabel><text>1</text></navLabel>\n      <content src="content.xhtml"/>\n    </pageTarget>\n  </pageList>\n')
    files = e2.ncx(files, 'totalPageCount" content="0"', 'totalPageCount" content="1"')
    files = e2.ncx(files, 'maxPageNumber" content="0"', 'maxPageNumber" content="1"')
    out = eb.write_epub(info.book_dir / "pagelist-id-no-class.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
