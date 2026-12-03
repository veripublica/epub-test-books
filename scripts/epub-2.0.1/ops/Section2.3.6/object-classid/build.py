# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section2.3.6/object-classid/object-classid.epub: An EPUB 2 object with classid and codebase (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/ops/Section2.3.6/object-classid/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/ops/Section2.3.6/object-classid"


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 2 object with classid and codebase (valid)',
        description='In content.xhtml, an object has classid and codebase, and descriptive text as its fallback. Does a validator accept it?',
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.doc(epub2, '    <p><object classid="clsid:AFAFAFA-0101-1010-0101-ABABABABABA" codebase="http://www.example.com/SomeScriptingLanguage/">A dull game.</object></p>'))
    out = eb.write_epub(info.book_dir / "object-classid.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
