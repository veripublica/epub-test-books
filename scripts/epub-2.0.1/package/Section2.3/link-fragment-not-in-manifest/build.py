# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.3/link-fragment-not-in-manifest/link-fragment-not-in-manifest.epub: A link with a fragment to a document that is not in the manifest.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.3/link-fragment-not-in-manifest/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/package/Section2.3/link-fragment-not-in-manifest"


def main() -> None:
    info = eb.load_set(
        SET, title='A link with a fragment to a document that is not in the manifest',
        description='content.xhtml links to extra.xhtml#extra. The file and the id exist, but the manifest does not list the file. Does a validator reject it?',
        subject="EPUB 2.0.1 package")
    page = epub2.xhtml("Extra", '    <div id="extra">\n    <h1>Extra</h1>\n    <p>An extra document.</p>\n    </div>')
    files = epub2.package(info, content=ov.doc(epub2, '    <p><a href="extra.xhtml#extra">Extra</a></p>')) + [("OEBPS/extra.xhtml", page)]
    out = eb.write_epub(info.book_dir / "link-fragment-not-in-manifest.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
