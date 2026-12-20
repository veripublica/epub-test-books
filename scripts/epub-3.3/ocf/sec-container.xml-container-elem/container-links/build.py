# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container.xml-container-elem/container-links/container-links.epub: container.xml with a links element holding one link (valid).

The EPUB 3 template's files with the change for this set, made with
scripts/lib/ocfvariants.py.

Run: python3 scripts/epub-3.3/ocf/sec-container.xml-container-elem/container-links/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import ocfvariants as ov  # noqa: E402

SET = "epub-3.3/ocf/sec-container.xml-container-elem/container-links"


def main() -> None:
    info = eb.load_set(
        SET, title="container.xml with a links element holding one link (valid)",
        description="In META-INF/container.xml, after rootfiles, the container gains:\n\nxml\n<links>\n  <link href=\"OEBPS/package.opf\" rel=\"related\" media-type=\"application/oebps-package+xml\"/>\n</links>\n\n\nThe href names the package document, the file the rootfile also names. Nothing else changes from the EPUB 3 template. Does a validator accept it?",
        subject="EPUB 3.3 OCF")
    files = ov.container_links(epub3.package(info))
    out = eb.write_epub(info.book_dir / "container-links.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
