# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.2.6/contributor-role-oth/contributor-role-oth.epub: A contributor role that begins with oth. (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.2.6/contributor-role-oth/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-2.0.1/package/Section2.2.6/contributor-role-oth"


def main() -> None:
    info = eb.load_set(
        SET, title='A contributor role that begins with oth. (valid)',
        description='A dc:contributor has opf:role="oth.preparer", a role that is not in the MARC list. Does a validator accept it?',
        subject="EPUB 2.0.1 package")
    files = e2.opf(epub2.package(info), "<dc:publisher>veripublica</dc:publisher>\n",
                   '<dc:publisher>veripublica</dc:publisher>\n    <dc:contributor opf:role="oth.preparer">A Helper</dc:contributor>\n')
    out = eb.write_epub(info.book_dir / "contributor-role-oth.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
