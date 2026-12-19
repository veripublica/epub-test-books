# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section2.5.1/svg-file-animate/svg-file-animate.epub: SVG animation in an SVG file shown by an img.

The EPUB 2 template's files with the change for this set, made with
scripts/lib/opsvariants.py.

Run: python3 scripts/epub-2.0.1/ops/Section2.5.1/svg-file-animate/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section2.5.1/svg-file-animate"


def main() -> None:
    info = eb.load_set(
        SET, title='SVG animation in an SVG file shown by an img',
        description='OEBPS/image.svg (image/svg+xml in the manifest) is a gray square whose rect holds <animate attributeName="x" from="0" to="10" dur="1s"/>, the element of svg-inline-animate. content.xhtml shows it with <img src="image.svg" alt="A gray square."/>, as in svg-text-not-nfc, with an ASCII title. Does a validator reject it?',
        subject="EPUB 2.0.1 content documents")
    files = epub2.package(info, content=ov.doc(epub2, '    <p><img src="image.svg" alt="A gray square."/></p>'), extra=[("image", "image.svg", "image/svg+xml", '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="40" height="40" viewBox="0 0 40 40">\n  <title>A gray square</title>\n  <rect width="40" height="40" fill="gray"><animate attributeName="x" from="0" to="10" dur="1s"/></rect>\n</svg>\n')])
    out = eb.write_epub(info.book_dir / "svg-file-animate.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
