# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container-metainf-metadata.xml/metadata-xml-other-root/metadata-xml-other-root.epub: An EPUB 3 META-INF/metadata.xml with another root element (valid).

The EPUB 3 template's files with one change for this set.

Run: python3 scripts/epub-3.3/ocf/sec-container-metainf-metadata.xml/metadata-xml-other-root/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-3.3/ocf/sec-container-metainf-metadata.xml/metadata-xml-other-root"


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 3 META-INF/metadata.xml with another root element (valid)',
        description='The container also holds META-INF/metadata.xml. Its root element is record, in a namespace of its own, not metadata in http://www.idpf.org/2013/metadata. Does a validator accept it?',
        subject="EPUB 3.3 OCF")
    files = epub3.package(info)
    files.append(("META-INF/metadata.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<ext:record xmlns:ext="https://example.org/epub-test-books/ns"><ext:note>Container-level metadata.</ext:note></ext:record>\n'))
    out = eb.write_epub(info.book_dir / "metadata-xml-other-root.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
