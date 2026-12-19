# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section1.4.1.2/pi-target-xml-mixed-case/pi-target-xml-mixed-case.epub: A processing instruction whose target is XmL.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/ops/Section1.4.1.2/pi-target-xml-mixed-case/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/ops/Section1.4.1.2/pi-target-xml-mixed-case"


def main() -> None:
    info = eb.load_set(
        SET, title='A processing instruction whose target is XmL',
        description='In content.xhtml, the body holds the processing instruction <?XmL ?>. Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.doc(epub2, '    <?XmL ?>\n    <p>A paragraph after the processing instruction.</p>'))
    out = eb.write_epub(info.book_dir / "pi-target-xml-mixed-case.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
