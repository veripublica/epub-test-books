# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.6/guide-href-css/guide-href-css.epub: A guide reference that points to a CSS file.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/package/Section2.6/guide-href-css/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/package/Section2.6/guide-href-css"


def main() -> None:
    info = eb.load_set(
        SET, title='A guide reference that points to a CSS file',
        description="OEBPS/style.css is added to the manifest, and the href of the reference in the package document's guide points to it. The book is guide-valid with that one href changed. Does a validator reject it?",
        subject="EPUB 2.0.1 content documents")
    files = e2.after_spine(epub2.package(info, extra=[ov.css('p { margin: 0; }\n')]), '<guide><reference type="toc" title="Contents" href="style.css"/></guide>')
    out = eb.write_epub(info.book_dir / "guide-href-css.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
