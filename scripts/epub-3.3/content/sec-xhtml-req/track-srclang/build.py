# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/track-srclang/track-srclang.epub: A subtitles track with srclang (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/track-srclang/build.py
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
import minimedia  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-req/track-srclang"


def main() -> None:
    info = eb.load_set(
        SET, title='A subtitles track with srclang (valid)',
        description='In content.xhtml, an audio holds a track with kind="subtitles" and srclang="en". Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><audio src="sound.mp3" controls=""><track kind="subtitles" src="track.vtt" label="English" srclang="en"/></audio></p>')), extra=[("sound", "sound.mp3", "audio/mpeg", "", minimedia.silent_mp3()), ("track", "track.vtt", "text/vtt", "", "WEBVTT\n\n00:00.000 --> 00:01.000\nSilence.\n")])
    files = rv.book_has_audio(files)
    out = eb.write_epub(info.book_dir / "track-srclang.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
