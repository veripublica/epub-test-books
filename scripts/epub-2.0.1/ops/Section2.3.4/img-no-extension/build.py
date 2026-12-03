# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section2.3.4/img-no-extension/img-no-extension.epub: An img of a JPEG whose file name has no extension (valid).

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/ops/Section2.3.4/img-no-extension/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402,F401

SET = "epub-2.0.1/ops/Section2.3.4/img-no-extension"


def main() -> None:
    info = eb.load_set(
        SET, title='An img of a JPEG whose file name has no extension (valid)',
        description='content.xhtml shows a JPEG named image, with no extension. The manifest gives it as image/jpeg. Does a validator accept it?',
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.doc(epub2, '    <p><img src="image" alt="A small gray square."/></p>'), extra=[("image", "image", "image/jpeg", ov.JPG[3])])
    out = eb.write_epub(info.book_dir / "img-no-extension.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
