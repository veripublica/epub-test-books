# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section1.3.5/style-attribute-property-not-css2/style-attribute-property-not-css2.epub: A style attribute with a property CSS2 does not define, column-count: 2 (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/ops/Section1.3.5/style-attribute-property-not-css2/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section1.3.5/style-attribute-property-not-css2"


def main() -> None:
    info = eb.load_set(
        SET, title='A style attribute with a property CSS2 does not define, column-count: 2 (valid)',
        description='A p element in content.xhtml has style="column-count: 2". Does a validator accept it?',
        subject='EPUB 2.0.1 content documents')
    files = epub2.package(info, content=ov.doc(epub2, '    <p style="column-count: 2">Content.</p>'))
    out = eb.write_epub(info.book_dir / "style-attribute-property-not-css2.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
