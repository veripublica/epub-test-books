# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.3/doctype-xhtml10-dtd-not-in-manifest/doctype-xhtml10-dtd-not-in-manifest.epub: An EPUB 2 document with an XHTML 1.0 DOCTYPE whose DTD the manifest does not list.

The EPUB 2 template's files with one change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.3/doctype-xhtml10-dtd-not-in-manifest/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/package/Section2.3/doctype-xhtml10-dtd-not-in-manifest"
DOCTYPE = ('<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN" '
           '"http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">')


def main() -> None:
    info = eb.load_set(
        SET, title="An EPUB 2 document with an XHTML 1.0 DOCTYPE whose DTD the manifest does not list",
        description="The DOCTYPE of content.xhtml names the XHTML 1.0 Strict DTD, and the manifest does not list that DTD. Does a validator reject it?",
        subject="EPUB 2.0.1 package")
    content = ov.swap(ov.doc(epub2, "    <p>Content.</p>"), ov.DOCTYPE, DOCTYPE)
    out = eb.write_epub(info.book_dir / "doctype-xhtml10-dtd-not-in-manifest.epub", epub2.package(info, content=content))
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
