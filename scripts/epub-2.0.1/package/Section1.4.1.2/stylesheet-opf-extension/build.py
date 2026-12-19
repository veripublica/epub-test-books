# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section1.4.1.2/stylesheet-opf-extension/stylesheet-opf-extension.epub: A stylesheet named style.opf.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/package/Section1.4.1.2/stylesheet-opf-extension/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/package/Section1.4.1.2/stylesheet-opf-extension"


def main() -> None:
    info = eb.load_set(
        SET, title='A stylesheet named style.opf',
        description='The stylesheet is OEBPS/style.opf, listed in the manifest as text/css and linked from content.xhtml. It holds p { margin: 0; }. Does a validator reject a second file with the extension .opf in the publication?',
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.doc(epub2, '    <p>Content.</p>', head=['<link rel="stylesheet" type="text/css" href="style.opf"/>']), extra=[("css", "style.opf", "text/css", "p { margin: 0; }\n")])
    out = eb.write_epub(info.book_dir / "stylesheet-opf-extension.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
