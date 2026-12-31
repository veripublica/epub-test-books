# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-mathml/mathml-mtext-span/mathml-mtext-span.epub: An HTML span in an mtext (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-mathml/mathml-mtext-span/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-mathml/mathml-mtext-span"


def main() -> None:
    info = eb.load_set(
        SET, title='An HTML span in an mtext (valid)',
        description='In content.xhtml, an mtext in a math element holds an HTML span. Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = rv.content_properties(epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="x"><mtext><span xmlns="http://www.w3.org/1999/xhtml">x</span></mtext></math></p>'))), "mathml")
    out = eb.write_epub(info.book_dir / "mathml-mtext-span.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
