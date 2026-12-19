# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container.xml-rootfiles-elem/rootfiles-two-epub3/rootfiles-two-epub3.epub: Two rootfiles, each an EPUB 3 package document.

The EPUB 3 template's files are built for this set, then written as a
container by scripts/lib/ocfvariants.py `rootfile_missing_target()`.

Run: python3 scripts/epub-3.3/ocf/sec-container.xml-rootfiles-elem/rootfiles-two-epub3/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import ocfvariants as ov  # noqa: E402

SET = "epub-3.3/ocf/sec-container.xml-rootfiles-elem/rootfiles-two-epub3"


def main() -> None:
    info = eb.load_set(
        SET, title='Two rootfiles, each an EPUB 3 package document',
        description="META-INF/container.xml lists OEBPS/package.opf, then OEBPS2/package.opf. OEBPS2/ holds a copy of the template's OEBPS/ files, so the second package document is an EPUB 3 package with its own content documents and navigation document. Does a validator accept the book?",
        subject="EPUB 3.3 OCF")
    out = info.book_dir / "rootfiles-two-epub3.epub"
    out.write_bytes(ov.rootfile_second(epub3.package(info), epub3.package(info)))
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
