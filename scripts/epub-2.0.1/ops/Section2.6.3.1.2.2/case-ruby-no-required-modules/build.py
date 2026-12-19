# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section2.6.3.1.2.2/case-ruby-no-required-modules/case-ruby-no-required-modules.epub: An XHTML ops:case holding ruby with no required-modules.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/ops/Section2.6.3.1.2.2/case-ruby-no-required-modules/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section2.6.3.1.2.2/case-ruby-no-required-modules"


def main() -> None:
    info = eb.load_set(
        SET, title='An XHTML ops:case holding ruby with no required-modules',
        description='In content.xhtml, an ops:case with required-namespace set to XHTML holds a ruby element and has no required-modules attribute. The book is case-required-modules with required-modules="ruby" removed. Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    files = ov.without_doctype(epub2.package(info, content=ov.doc(epub2, '    <p>The word is <ops:switch xmlns:ops="http://www.idpf.org/2007/ops"><ops:case required-namespace="http://www.w3.org/1999/xhtml"><ruby xmlns="http://www.w3.org/1999/xhtml"><rb>x</rb><rt>y</rt></ruby></ops:case><ops:default><span>x (y)</span></ops:default></ops:switch>.</p>')))
    out = eb.write_epub(info.book_dir / "case-ruby-no-required-modules.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
