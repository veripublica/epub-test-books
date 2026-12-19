# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/resources/sec-manifest-fallbacks/fallback-chain-circular/fallback-chain-circular.epub: A circular fallback chain.

The EPUB 3 template's files with one change for this set, made with
scripts/lib/resourcevariants.py.

Run: python3 scripts/epub-3.3/resources/sec-manifest-fallbacks/fallback-chain-circular/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/resources/sec-manifest-fallbacks/fallback-chain-circular"


def doc(inner: str) -> str:
    return epub3.xhtml("Content", pv.section(inner))


def main() -> None:
    info = eb.load_set(
        SET, title='A circular fallback chain',
        description='Two manifest items name each other as fallback. Does a validator reject it?',
        subject="EPUB 3.3 publication resources")
    files = rv.set_fallback(rv.set_fallback(pv.book_has_image_no_alt(epub3.package(info, extra=[rv.BMP, rv.JPG]), images=2), "foreign", "image"), "image", "foreign")
    out = eb.write_epub(info.book_dir / "fallback-chain-circular.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
