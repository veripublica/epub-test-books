# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-disc-package/hazard-motion-and-unknown-motion/hazard-motion-and-unknown-motion.epub: accessibilityHazard with both motionSimulation and unknownMotionSimulationHazard.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-disc-package/hazard-motion-and-unknown-motion/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-disc-package/hazard-motion-and-unknown-motion"


def main() -> None:
    info = eb.load_set(
        SET, title='accessibilityHazard with both motionSimulation and unknownMotionSimulationHazard',
        description='The metadata has schema:accessibilityHazard twice, once with motionSimulation and once with unknownMotionSimulationHazard. Does an accessibility check report that the two contradict each other?',
        subject="EPUB Accessibility 1.1")
    files = av.hazards(epub3.package(info), "motionSimulation", "unknownMotionSimulationHazard")
    out = eb.write_epub(info.book_dir / "hazard-motion-and-unknown-motion.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
