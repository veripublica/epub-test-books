# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-disc-package/hazard-flashing-and-no-sound/hazard-flashing-and-no-sound.epub: accessibilityHazard with flashing and noSoundHazard.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-disc-package/hazard-flashing-and-no-sound/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-disc-package/hazard-flashing-and-no-sound"


def main() -> None:
    info = eb.load_set(
        SET, title='accessibilityHazard with flashing and noSoundHazard',
        description='The metadata has schema:accessibilityHazard with flashing and with noSoundHazard. They speak of two different hazards. Does an accessibility check leave them alone?',
        subject="EPUB Accessibility 1.1")
    files = av.hazards(epub3.package(info), "flashing", "noSoundHazard")
    out = eb.write_epub(info.book_dir / "hazard-flashing-and-no-sound.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
