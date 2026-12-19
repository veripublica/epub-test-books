# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section1.4.1.2/title-entity-legacy-no-semicolon/title-entity-legacy-no-semicolon.epub: A title attribute with &copy and no semicolon.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/ops/Section1.4.1.2/title-entity-legacy-no-semicolon/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/ops/Section1.4.1.2/title-entity-legacy-no-semicolon"


def main() -> None:
    info = eb.load_set(
        SET, title='A title attribute with &copy and no semicolon',
        description='In content.xhtml, a paragraph has title="&copy 2020": an entity name with no semicolon, followed by a space. Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.doc(epub2, '    <p title="&copy 2020">A paragraph with a title.</p>'))
    out = eb.write_epub(info.book_dir / "title-entity-legacy-no-semicolon.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
