# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-req/input-popovertarget/input-popovertarget.epub: A button input with popovertarget (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-req/input-popovertarget/build.py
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

SET = "epub-3.3/content/sec-xhtml-req/input-popovertarget"


def main() -> None:
    info = eb.load_set(
        SET, title='A button input with popovertarget (valid)',
        description='In content.xhtml, an input of type button has popovertarget, which names a div with popover. Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><input type="button" value="Show the note" popovertarget="note"/></p>\n    <div id="note" popover="auto">A note.</div>')))
    out = eb.write_epub(info.book_dir / "input-popovertarget.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
