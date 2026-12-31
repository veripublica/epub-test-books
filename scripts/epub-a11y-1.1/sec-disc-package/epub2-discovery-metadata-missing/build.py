# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-disc-package/epub2-discovery-metadata-missing/epub2-discovery-metadata-missing.epub: No accessibility metadata in an EPUB 2 book.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-disc-package/epub2-discovery-metadata-missing/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-disc-package/epub2-discovery-metadata-missing"


def main() -> None:
    info = eb.load_set(
        SET, title='No accessibility metadata in an EPUB 2 book',
        description='An EPUB 2 book has none of the five accessibility properties. Does an accessibility check report each of them?',
        subject="EPUB Accessibility 1.1")
    files = av.epub2_without_all(epub2.package(info))
    out = eb.write_epub(info.book_dir / "epub2-discovery-metadata-missing.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
