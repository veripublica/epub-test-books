# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-manifest-elem/link-fragment-not-in-manifest/link-fragment-not-in-manifest.epub: A link with a fragment to a document that is not in the manifest.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/package/sec-manifest-elem/link-fragment-not-in-manifest/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minijpeg  # noqa: E402,F401
import packagevariants as pv  # noqa: E402,F401
import resourcevariants as rv  # noqa: E402,F401

SET = "epub-3.3/package/sec-manifest-elem/link-fragment-not-in-manifest"


def main() -> None:
    info = eb.load_set(
        SET, title='A link with a fragment to a document that is not in the manifest',
        description='content.xhtml links to extra.xhtml#extra. The file and the id exist, but the manifest does not list the file. Does a validator reject it?',
        subject="EPUB 3.3 package document")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><a href="extra.xhtml#extra">Extra</a></p>'))) + [("OEBPS/extra.xhtml", rv.extra_doc(epub3)[-1])]
    out = eb.write_epub(info.book_dir / "link-fragment-not-in-manifest.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
