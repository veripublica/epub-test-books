# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.4/media-overlays/sec-smil-audio-elem/audio-mp3-vbr/audio-mp3-vbr.epub: A media overlay whose MP3 has a variable bitrate (valid).

The EPUB 3 template with one media overlay and a variable-bitrate silent MP3
(scripts/lib/minimedia.py).

Run: python3 scripts/epub-3.4/media-overlays/sec-smil-audio-elem/audio-mp3-vbr/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minimedia  # noqa: E402,F401
import navvariants as nv  # noqa: E402,F401
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.4/media-overlays/sec-smil-audio-elem/audio-mp3-vbr"
SMIL = '<?xml version="1.0" encoding="UTF-8"?>\n<smil xmlns="http://www.w3.org/ns/SMIL" xmlns:epub="http://www.idpf.org/2007/ops" version="3.0">\n  <body>\n    <par id="par1"><text src="content.xhtml#p1"/><audio src="audio.mp3" clipBegin="0:00:00" clipEnd="0:00:03"/></par>\n  </body>\n</smil>\n'
META = '<meta property="media:duration" refines="#mo">0:00:03</meta>\n    <meta property="media:duration">0:00:03</meta>'
CONTENT_ITEM = '<item id="content" href="content.xhtml" media-type="application/xhtml+xml"/>'


def main() -> None:
    info = eb.load_set(
        SET, title='A media overlay whose MP3 has a variable bitrate (valid)',
        description='content.smil pairs a paragraph with audio.mp3, three seconds of silent MP3 whose frames alternate between 64 and 128 kbit/s. Does a validator accept the book?',
        subject="EPUB 3.4 media overlays")
    content = epub3.xhtml("Content", pv.section('    <p id="p1">Content.</p>'))
    extra = [("mo", "content.smil", "application/smil+xml", "", SMIL.encode("utf-8")), ("audio", "audio.mp3", "audio/mpeg", "", minimedia.silent_mp3_vbr())]
    files = []
    for name, data in rv.book_has_audio(epub3.package(info, content=content, extra=extra)):
        if name == "OEBPS/package.opf":
            data = rv.swap(data, CONTENT_ITEM, CONTENT_ITEM.replace("/>", ' media-overlay="mo"/>'))
            data = rv.swap(data, "  </metadata>", "    " + META + "\n  </metadata>")
        files.append((name, data))
    out = eb.write_epub(info.book_dir / "audio-mp3-vbr.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
