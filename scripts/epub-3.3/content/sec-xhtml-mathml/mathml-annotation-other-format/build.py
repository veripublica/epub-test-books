# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/content/sec-xhtml-mathml/mathml-annotation-other-format/mathml-annotation-other-format.epub: An annotation-xml in a format of its own (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/content/sec-xhtml-mathml/mathml-annotation-other-format/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/content/sec-xhtml-mathml/mathml-annotation-other-format"


def main() -> None:
    info = eb.load_set(
        SET, title='An annotation-xml in a format of its own (valid)',
        description='In content.xhtml, a formula has an annotation-xml with encoding="application/x-example+xml", and it holds an element of that format. Does a validator accept it?',
        subject="EPUB 3.3 content documents")
    files = rv.content_properties(epub3.package(info, content=epub3.xhtml("Content", pv.section('    <p><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="x"><semantics><mi>x</mi><annotation-xml encoding="application/x-example+xml"><value xmlns="https://example.org/epub-test-books/ns">x</value></annotation-xml></semantics></math></p>'))), "mathml")
    out = eb.write_epub(info.book_dir / "mathml-annotation-other-format.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
