# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-disc-package/feature-none-and-other/feature-none-and-other.epub: accessibilityFeature with none and other values.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-disc-package/feature-none-and-other/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-a11y-1.1/sec-disc-package/feature-none-and-other"


def main() -> None:
    info = eb.load_set(
        SET, title='accessibilityFeature with none and other values',
        description='The metadata has schema:accessibilityFeature with none, beside the three features of the template. Does an accessibility check report that they contradict each other?',
        subject="EPUB Accessibility 1.1")
    files = pv._add_metadata(epub3.package(info), '<meta property="schema:accessibilityFeature">none</meta>')
    out = eb.write_epub(info.book_dir / "feature-none-and-other.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
