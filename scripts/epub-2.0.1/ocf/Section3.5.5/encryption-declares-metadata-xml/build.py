# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ocf/Section3.5.5/encryption-declares-metadata-xml/encryption-declares-metadata-xml.epub: encryption.xml that declares META-INF/metadata.xml encrypted.

The EPUB 2 template's files are built for this set, then written as a
container by scripts/lib/ocf2variants.py.

Run: python3 scripts/epub-2.0.1/ocf/Section3.5.5/encryption-declares-metadata-xml/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epubbook as eb  # noqa: E402
import ocf2variants as ov2  # noqa: E402

SET = "epub-2.0.1/ocf/Section3.5.5/encryption-declares-metadata-xml"


def main() -> None:
    info = eb.load_set(
        SET, title='encryption.xml that declares META-INF/metadata.xml encrypted',
        description="META-INF/encryption.xml declares META-INF/metadata.xml encrypted with AES-128-CBC, the file of metadata-xml-namespaced. The file's bytes are left as they are. Does a validator reject the book?",
        subject="EPUB 2.0.1 OCF")
    files = epub2.package(info)
    out = info.book_dir / "encryption-declares-metadata-xml.epub"
    out.write_bytes(ov2.never_encrypted(files, "META-INF/metadata.xml", add=ov2.META_INF_FILES["META-INF/metadata.xml"]))
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
