# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-evaluator-name/certified-by-missing/certified-by-missing.epub: A conformance claim with no a11y:certifiedBy.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-evaluator-name/certified-by-missing/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-evaluator-name/certified-by-missing"


def main() -> None:
    info = eb.load_set(
        SET, title='A conformance claim with no a11y:certifiedBy',
        description='The package document claims EPUB Accessibility 1.1 - WCAG 2.1 Level AA, and no a11y:certifiedBy names who evaluated the book. Does an accessibility check report it?',
        subject="EPUB Accessibility 1.1")
    files = av.claim(epub3.package(info), 'EPUB Accessibility 1.1 - WCAG 2.1 Level AA', certified=False)
    out = eb.write_epub(info.book_dir / "certified-by-missing.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
