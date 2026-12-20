# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/resources/sec-xml-constraints/smil-iso-8859-1/smil-iso-8859-1.epub: A media overlay document in ISO-8859-1.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py, scripts/lib/resourcevariants.py.

Run: python3 scripts/epub-3.3/resources/sec-xml-constraints/smil-iso-8859-1/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minimedia  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/resources/sec-xml-constraints/smil-iso-8859-1"
SMIL = ('<?xml version="1.0" encoding="ISO-8859-1"?>\n<!-- Caf\u00e9 -->\n<smil xmlns="http://www.w3.org/ns/SMIL" xmlns:epub="http://www.idpf.org/2007/ops" version="3.0">\n'
        '  <body>\n    <par id="par1"><text src="content.xhtml#p1"/><audio src="audio.mp3" clipBegin="0:00:00" clipEnd="0:00:03"/></par>\n  </body>\n</smil>\n')
META = '<meta property="media:duration" refines="#mo">0:00:03</meta>\n    <meta property="media:duration">0:00:03</meta>'
CONTENT_ITEM = '<item id="content" href="content.xhtml" media-type="application/xhtml+xml"/>'


def main() -> None:
    info = eb.load_set(
        SET, title="A media overlay document in ISO-8859-1",
        description="It is the media overlay base of the sec-smil-* sets (content.smil pairs p1 of content.xhtml with three seconds of silent MP3), with content.smil written in ISO-8859-1. Its XML declaration says encoding=\"ISO-8859-1\", and it holds one non-ASCII character, an é in a comment. Does a validator reject it?",
        subject="EPUB 3.3 publication resources")
    content = epub3.xhtml("Content", pv.section('    <p id="p1">Content.</p>'))
    extra = [("mo", "content.smil", "application/smil+xml", "", SMIL.encode("latin-1")),
             ("audio", "audio.mp3", "audio/mpeg", "", minimedia.silent_mp3())]
    files = []
    for name, data in epub3.package(info, content=content, extra=extra):
        if name == "OEBPS/package.opf":
            data = rv.swap(data, CONTENT_ITEM, CONTENT_ITEM.replace("/>", ' media-overlay="mo"/>'))
            data = rv.swap(data, "  </metadata>", "    " + META + "\n  </metadata>")
        files.append((name, data))
    out = eb.write_epub(info.book_dir / "smil-iso-8859-1.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
