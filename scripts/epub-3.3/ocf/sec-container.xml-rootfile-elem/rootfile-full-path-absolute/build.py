# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container.xml-rootfile-elem/rootfile-full-path-absolute/rootfile-full-path-absolute.epub: A rootfile full-path that starts with /.

The EPUB 3 template's files are built for this set, then written as a
container by scripts/lib/ocfvariants.py `rootfile_missing_target()`.

Run: python3 scripts/epub-3.3/ocf/sec-container.xml-rootfile-elem/rootfile-full-path-absolute/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import ocfvariants as ov  # noqa: E402

SET = "epub-3.3/ocf/sec-container.xml-rootfile-elem/rootfile-full-path-absolute"


def main() -> None:
    info = eb.load_set(
        SET, title='A rootfile full-path that starts with /',
        description='In META-INF/container.xml, the rootfile has full-path="/OEBPS/package.opf", which still resolves to the package document. Does a validator reject the form of the URL?',
        subject="EPUB 3.3 OCF")
    out = info.book_dir / "rootfile-full-path-absolute.epub"
    out.write_bytes(ov.rootfile_path_absolute(epub3.package(info)))
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
