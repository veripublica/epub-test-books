# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/css-cascade-5/at-import/import-remote/import-remote.epub: An @import of a stylesheet on the web.

The EPUB 3 template with one linked stylesheet, made with
scripts/lib/resourcevariants.py.

Run: python3 scripts/css-cascade-5/at-import/import-remote/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "css-cascade-5/at-import/import-remote"
CSS = '@import url("https://example.com/a.css");\np { margin: 0; }\n'


def main() -> None:
    info = eb.load_set(
        SET, title='An @import of a stylesheet on the web',
        description='style.css holds @import url("https://example.com/a.css");, then p { margin: 0; }. Does a validator reject the book?',
        subject='CSS Cascading and Inheritance Level 5')
    content = rv.head_link(epub3.xhtml("Content", pv.section('    <p class="x">Content.</p>')), "style.css")
    extra = [("style", "style.css", "text/css", "remote-resources", CSS.encode("utf-8"))]
    files = epub3.package(info, content=content, extra=extra)
    # #988: the imported sheet is a manifest item and style.css carries remote-resources,
    # so the location is the only defect.
    files = rv.add_item(files, '<item id="remote" href="https://example.com/a.css" media-type="text/css"/>')
    out = eb.write_epub(info.book_dir / "import-remote.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
