# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-disc-package/discovery-metadata-other-prefix/discovery-metadata-other-prefix.epub: Accessibility metadata with a prefix other than schema:.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-disc-package/discovery-metadata-other-prefix/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-disc-package/discovery-metadata-other-prefix"


def main() -> None:
    info = eb.load_set(
        SET, title='Accessibility metadata with a prefix other than schema:',
        description='The package element declares prefix="s: http://schema.org/", and the five accessibility properties are written s:accessMode, s:accessibilityFeature and so on. Does an accessibility check find them?',
        subject="EPUB Accessibility 1.1")
    files = av.other_prefix(epub3.package(info))
    out = eb.write_epub(info.book_dir / "discovery-metadata-other-prefix.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
