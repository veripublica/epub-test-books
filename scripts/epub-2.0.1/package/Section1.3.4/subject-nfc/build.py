# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section1.3.4/subject-nfc/subject-nfc.epub: An EPUB 2 package document with a composed letter (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section1.3.4/subject-nfc/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/package/Section1.3.4/subject-nfc"


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 2 package document with a composed letter (valid)',
        description='In package.opf, a dc:subject holds Caf and U+00E9, the composed letter. Does a validator accept it?',
        subject="EPUB 2.0.1 package")
    files = e2.opf(epub2.package(info), '</dc:subject>', '</dc:subject>\n    <dc:subject>Café</dc:subject>')
    out = eb.write_epub(info.book_dir / "subject-nfc.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
