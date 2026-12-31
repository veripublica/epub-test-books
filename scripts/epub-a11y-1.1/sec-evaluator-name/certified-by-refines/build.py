# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-evaluator-name/certified-by-refines/certified-by-refines.epub: a11y:certifiedBy that refines the claim.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-evaluator-name/certified-by-refines/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-evaluator-name/certified-by-refines"


def main() -> None:
    info = eb.load_set(
        SET, title='a11y:certifiedBy that refines the claim',
        description='a11y:certifiedBy has refines="#conf", which points at the conformance claim. Does an accessibility check find the name of the evaluator?',
        subject="EPUB Accessibility 1.1")
    files = av.claim(epub3.package(info), 'EPUB Accessibility 1.1 - WCAG 2.1 Level AA', refines=True)
    out = eb.write_epub(info.book_dir / "certified-by-refines.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
