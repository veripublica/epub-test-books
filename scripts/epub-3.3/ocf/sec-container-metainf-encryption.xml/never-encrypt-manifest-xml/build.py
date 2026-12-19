# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container-metainf-encryption.xml/never-encrypt-manifest-xml/never-encrypt-manifest-xml.epub: encryption.xml that declares META-INF/manifest.xml encrypted.

The EPUB 3 template's files are built for this set, then written as a
container by scripts/lib/ocfvariants.py `never_encrypted()`.

Run: python3 scripts/epub-3.3/ocf/sec-container-metainf-encryption.xml/never-encrypt-manifest-xml/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import ocfvariants as ov  # noqa: E402

SET = "epub-3.3/ocf/sec-container-metainf-encryption.xml/never-encrypt-manifest-xml"


def main() -> None:
    info = eb.load_set(
        SET, title='encryption.xml that declares META-INF/manifest.xml encrypted',
        description="The container holds META-INF/manifest.xml, an ODF manifest with one file-entry, as in the EPUB 2 set manifest-xml-odf, and META-INF/encryption.xml declares it encrypted. The file's bytes are left as they are. Does a validator reject it?",
        subject="EPUB 3.3 OCF")
    out = info.book_dir / "never-encrypt-manifest-xml.epub"
    out.write_bytes(ov.never_encrypted_added(epub3.package(info), 'META-INF/manifest.xml'))
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
