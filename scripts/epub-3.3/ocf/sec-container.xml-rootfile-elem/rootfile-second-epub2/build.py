# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container.xml-rootfile-elem/rootfile-second-epub2/rootfile-second-epub2.epub: A second rootfile that references an EPUB 2 package document.

The EPUB 3 template's files are built for this set, then written as a
container by scripts/lib/ocfvariants.py `rootfile_missing_target()`.

Run: python3 scripts/epub-3.3/ocf/sec-container.xml-rootfile-elem/rootfile-second-epub2/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import ocfvariants as ov  # noqa: E402

SET = "epub-3.3/ocf/sec-container.xml-rootfile-elem/rootfile-second-epub2"


def epub2_files(info):
    """The EPUB 2 template's files for this book, loaded under another module name."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("epub2_template", ROOT / "scripts/templates/epub2-minimal/build.py")
    t2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t2)
    return t2.package(info)


def main() -> None:
    info = eb.load_set(
        SET, title='A second rootfile that references an EPUB 2 package document',
        description='META-INF/container.xml lists OEBPS/package.opf, the EPUB 3 template\'s package, then OEBPS2/package.opf. OEBPS2/ holds the EPUB 2 template\'s OEBPS/ files: a package document with version="2.0", its NCX and its XHTML 1.1 content documents, which conform to EPUB 2.0.1 on their own. Does a validator reject the mix of versions?',
        subject="EPUB 3.3 OCF")
    out = info.book_dir / "rootfile-second-epub2.epub"
    out.write_bytes(ov.rootfile_second(epub3.package(info), epub2_files(info)))
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
