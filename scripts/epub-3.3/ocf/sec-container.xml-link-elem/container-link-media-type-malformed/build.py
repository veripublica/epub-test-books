# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container.xml-link-elem/container-link-media-type-malformed/container-link-media-type-malformed.epub: A container.xml link whose media-type is not a media type.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/ocfvariants.py.

Run: python3 scripts/epub-3.3/ocf/sec-container.xml-link-elem/container-link-media-type-malformed/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import ocfvariants as ov  # noqa: E402

SET = "epub-3.3/ocf/sec-container.xml-link-elem/container-link-media-type-malformed"


def main() -> None:
    info = eb.load_set(
        SET, title="A container.xml link whose media-type is not a media type",
        description="The book is the EPUB 3 template with <links><link href=\"OEBPS/package.opf\" rel=\"related\" media-type=\"application/oebps-package+xml\"/></links> after rootfiles in META-INF/container.xml (the valid set container-links), with one change: the link has media-type=\"oebps-package+xml\", the valid value without its type and /. Does a validator reject it?",
        subject="EPUB 3.3 OCF")
    files = ov.container_links(epub3.package(info), ov.LINK.replace('"application/oebps-package+xml"', '"oebps-package+xml"'))
    out = eb.write_epub(info.book_dir / "container-link-media-type-malformed.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
