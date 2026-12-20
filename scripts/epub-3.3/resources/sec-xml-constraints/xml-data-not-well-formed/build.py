# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/resources/sec-xml-constraints/xml-data-not-well-formed/xml-data-not-well-formed.epub: An XML data file of a foreign media type that is not well-formed.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py, scripts/lib/resourcevariants.py.

Run: python3 scripts/epub-3.3/resources/sec-xml-constraints/xml-data-not-well-formed/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/resources/sec-xml-constraints/xml-data-not-well-formed"


def main() -> None:
    info = eb.load_set(
        SET, title="An XML data file of a foreign media type that is not well-formed",
        description="It is exempt-wasm-module with module.wasm replaced by note.xml, listed as application/vnd.epub-test-books.note+xml (the media type of the EPUB 2 island sets), and script.js becomes fetch(\"note.xml\");, which only fetches the file; the WebAssembly.instantiate of the base book goes. note.xml holds <note xmlns=\"https://example.org/ns/note\">A note., with no end tag. Does a validator reject it?",
        subject="EPUB 3.3 publication resources")
    content = rv.head_add(epub3.xhtml("Content", pv.section("    <p>Content.</p>")), '<script src="script.js"></script>')
    files = epub3.package(info, content=content, extra=[("js", "script.js", "application/javascript", "", 'fetch("note.xml");\n'),
                                                        ("note", "note.xml", "application/vnd.epub-test-books.note+xml", "", '<note xmlns="https://example.org/ns/note">A note.\n')])
    files = rv.content_properties(files, "scripted")
    out = eb.write_epub(info.book_dir / "xml-data-not-well-formed.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
