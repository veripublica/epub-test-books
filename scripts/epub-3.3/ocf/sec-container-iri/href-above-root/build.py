# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container-iri/href-above-root/href-above-root.epub: A link that climbs above the container root, ../../OEBPS/about.xhtml.

The EPUB 3 template's files are built for this set, then written as a
container by scripts/lib/ocfvariants.py `url_to_missing_file()`.

Run: python3 scripts/epub-3.3/ocf/sec-container-iri/href-above-root/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import ocfvariants as ov  # noqa: E402

SET = "epub-3.3/ocf/sec-container-iri/href-above-root"


def main() -> None:
    info = eb.load_set(
        SET, title='A link that climbs above the container root, ../../OEBPS/about.xhtml',
        description='In OEBPS/content.xhtml, a link has href="../../OEBPS/about.xhtml". The first .. reaches the root directory and the second one climbs above it. Parsed against the content URL of OEBPS/content.xhtml, which the container root URL determines, the link still gives the content URL of about.xhtml, a file in the container. Does a validator reject it?',
        subject="EPUB 3.3 OCF")
    out = info.book_dir / "href-above-root.epub"
    out.write_bytes(ov.href_above_root(epub3.package(info)))
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
