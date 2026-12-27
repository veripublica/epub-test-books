# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.2.6/role-marc-edd/role-marc-edd.epub: A creator role added to the MARC list in 2023, edd (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.2.6/role-marc-edd/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-2.0.1/package/Section2.2.6/role-marc-edd"


def main() -> None:
    info = eb.load_set(
        SET, title='A creator role added to the MARC list in 2023, edd (valid)',
        description='A dc:creator has opf:role="edd", a code the MARC list gained in 2023. Does a validator accept it?',
        subject="EPUB 2.0.1 package")
    files = e2.opf(epub2.package(info), "<dc:creator>", '<dc:creator opf:role="edd">')
    out = eb.write_epub(info.book_dir / "role-marc-edd.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
