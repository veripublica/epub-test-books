# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/selectors-4/type-nmsp/direction-type-namespace-undeclared/direction-type-namespace-undeclared.epub: direction: rtl in a rule whose type selector has an undeclared namespace prefix, epub|p.

The EPUB 3 template with one linked stylesheet, made with
scripts/lib/resourcevariants.py.

Run: python3 scripts/selectors-4/type-nmsp/direction-type-namespace-undeclared/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "selectors-4/type-nmsp/direction-type-namespace-undeclared"
CSS = 'epub|p { direction: rtl; }\n'


def main() -> None:
    info = eb.load_set(
        SET, title='direction: rtl in a rule whose type selector has an undeclared namespace prefix, epub|p',
        description='style.css holds epub|p { direction: rtl; } and no @namespace rule. Does a validator accept the book?',
        subject='Selectors Level 4')
    content = rv.head_link(epub3.xhtml("Content", pv.section('    <p class="x">Content.</p>')), "style.css")
    files = epub3.package(info, content=content, extra=[("style", "style.css", "text/css", "", CSS.encode("utf-8"))])
    out = eb.write_epub(info.book_dir / "direction-type-namespace-undeclared.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
