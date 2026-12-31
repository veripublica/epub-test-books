# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-disc-package/hazard-none-and-flashing/hazard-none-and-flashing.epub: accessibilityHazard with both none and flashing.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-disc-package/hazard-none-and-flashing/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-disc-package/hazard-none-and-flashing"


def main() -> None:
    info = eb.load_set(
        SET, title='accessibilityHazard with both none and flashing',
        description='The metadata has schema:accessibilityHazard twice, once with none and once with flashing. Does an accessibility check report that the two contradict each other?',
        subject="EPUB Accessibility 1.1")
    files = av.hazards(epub3.package(info), "none", "flashing")
    out = eb.write_epub(info.book_dir / "hazard-none-and-flashing.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
