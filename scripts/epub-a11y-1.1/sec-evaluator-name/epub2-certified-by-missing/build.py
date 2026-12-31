# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-evaluator-name/epub2-certified-by-missing/epub2-certified-by-missing.epub: An EPUB 2 conformance claim with no a11y:certifiedBy.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-evaluator-name/epub2-certified-by-missing/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-evaluator-name/epub2-certified-by-missing"


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 2 conformance claim with no a11y:certifiedBy',
        description='An EPUB 2 book claims EPUB Accessibility 1.1 - WCAG 2.1 Level AA in a meta with name and content, and no a11y:certifiedBy names who evaluated it. Does an accessibility check report it?',
        subject="EPUB Accessibility 1.1")
    files = av.epub2_claim(epub2.package(info), "EPUB Accessibility 1.1 - WCAG 2.1 Level AA", certified=False)
    out = eb.write_epub(info.book_dir / "epub2-certified-by-missing.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
