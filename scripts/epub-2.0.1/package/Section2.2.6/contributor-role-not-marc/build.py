# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.2.6/contributor-role-not-marc/contributor-role-not-marc.epub: A contributor role that is not a MARC code.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.2.6/contributor-role-not-marc/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-2.0.1/package/Section2.2.6/contributor-role-not-marc"


def main() -> None:
    info = eb.load_set(
        SET, title='A contributor role that is not a MARC code',
        description='A dc:contributor has opf:role="contrib", which is neither a MARC code nor an oth. value. Does a validator reject it?',
        subject="EPUB 2.0.1 package")
    files = e2.opf(epub2.package(info), "<dc:publisher>veripublica</dc:publisher>\n",
                   '<dc:publisher>veripublica</dc:publisher>\n    <dc:contributor opf:role="contrib">A Helper</dc:contributor>\n')
    out = eb.write_epub(info.book_dir / "contributor-role-not-marc.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
