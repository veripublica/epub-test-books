# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-disc-package/access-mode-refines-item/access-mode-refines-item.epub: accessMode only about one content document.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-disc-package/access-mode-refines-item/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-a11y-1.1/sec-disc-package/access-mode-refines-item"


def main() -> None:
    info = eb.load_set(
        SET, title='accessMode only about one content document',
        description='The only schema:accessMode has refines="#content", so it describes one content document and not the publication. Does an accessibility check report that the publication has none?',
        subject="EPUB Accessibility 1.1")
    files = pv._replace(epub3.package(info), '<meta property="schema:accessMode">',
                        '<meta property="schema:accessMode" refines="#content">')
    out = eb.write_epub(info.book_dir / "access-mode-refines-item.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
