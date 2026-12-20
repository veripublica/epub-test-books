# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/media-overlays/sec-docs-package/media-overlay-not-referenced/media-overlay-not-referenced.epub: A media-overlay attribute on a document its overlay does not reference.

The EPUB 3 template with one media overlay (content.smil and a silent MP3
from scripts/lib/minimedia.py), a second content document, and the change
for this set.

Run: python3 scripts/epub-3.3/media-overlays/sec-docs-package/media-overlay-not-referenced/build.py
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

SET = "epub-3.3/media-overlays/sec-docs-package/media-overlay-not-referenced"

SMIL = '<?xml version="1.0" encoding="UTF-8"?>\n<smil xmlns="http://www.w3.org/ns/SMIL" xmlns:epub="http://www.idpf.org/2007/ops" version="3.0">\n  <body epub:textref="content.xhtml">\n    <par id="par1"><text src="content.xhtml#p1"/><audio src="audio.mp3" clipBegin="0:00:00" clipEnd="0:00:03"/></par>\n  </body>\n</smil>\n'
META = '<meta property="media:duration" refines="#mo">0:00:03</meta>\n    <meta property="media:duration">0:00:03</meta>'
CONTENT_ITEM = '<item id="content" href="content.xhtml" media-type="application/xhtml+xml"/>'
CHAPTER_ITEM = '<item id="chapter" href="chapter.xhtml" media-type="application/xhtml+xml"/>'


def main() -> None:
    info = eb.load_set(
        SET, title='A media-overlay attribute on a document its overlay does not reference',
        description='content.smil pairs p1 of content.xhtml with audio.mp3, and content.xhtml\'s item has media-overlay="mo". A second content document, chapter.xhtml, is in the manifest and the spine, and its item has media-overlay="mo" as well; content.smil references only content.xhtml. Does a validator reject the book?',
        subject="EPUB 3.3 media overlays")
    content = epub3.xhtml("Content", pv.section('    <p id="p1">Content.</p>'))
    chapter = epub3.xhtml("Chapter", pv.section('    <p id="c1">Chapter.</p>', title="Chapter", id_="chapter"))
    extra = [("mo", "content.smil", "application/smil+xml", "", SMIL.encode("utf-8")),
             ("audio", "audio.mp3", "audio/mpeg", "", minimedia.silent_mp3()),
             ("chapter", "chapter.xhtml", "application/xhtml+xml", "", chapter)]
    files = []
    for name, data in epub3.package(info, content=content, extra=extra):
        if name == "OEBPS/package.opf":
            data = rv.swap(data, CONTENT_ITEM, CONTENT_ITEM.replace("/>", ' media-overlay="mo"/>'))
            data = rv.swap(data, CHAPTER_ITEM, CHAPTER_ITEM.replace("/>", ' media-overlay="mo"/>'))
            data = rv.swap(data, '    <itemref idref="content"/>\n', '    <itemref idref="content"/>\n    <itemref idref="chapter"/>\n')
            data = rv.swap(data, "  </metadata>", "    " + META + "\n  </metadata>")
        files.append((name, data))
    out = eb.write_epub(info.book_dir / "media-overlay-not-referenced.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
