# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-disc-package/feature-none-only/feature-none-only.epub: accessibilityFeature with only the value none.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-disc-package/feature-none-only/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-a11y-1.1/sec-disc-package/feature-none-only"


def main() -> None:
    info = eb.load_set(
        SET, title='accessibilityFeature with only the value none',
        description='The only schema:accessibilityFeature in the metadata has the value none. Does an accessibility check accept it?',
        subject="EPUB Accessibility 1.1")
    files = pv._add_metadata(av.without(epub3.package(info), "accessibilityFeature"),
                             '<meta property="schema:accessibilityFeature">none</meta>')
    out = eb.write_epub(info.book_dir / "feature-none-only.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
