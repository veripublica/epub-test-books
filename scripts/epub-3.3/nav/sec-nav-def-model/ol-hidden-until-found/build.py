# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/nav/sec-nav-def-model/ol-hidden-until-found/ol-hidden-until-found.epub: A navigation list with hidden="until-found" (valid).

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-3.3/nav/sec-nav-def-model/ol-hidden-until-found/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import navvariants as nv  # noqa: E402

SET = "epub-3.3/nav/sec-nav-def-model/ol-hidden-until-found"


def main() -> None:
    info = eb.load_set(
        SET, title='A navigation list with hidden="until-found" (valid)',
        description='A nested ol in the toc nav has hidden="until-found". Does a validator accept the value?',
        subject="EPUB 3.3 navigation document")
    files = nv.ol_hidden_until_found(epub3.package(info))
    out = eb.write_epub(info.book_dir / "ol-hidden-until-found.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
