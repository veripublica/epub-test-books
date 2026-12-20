# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/package/sec-item-elem/legacy-ncx-uid-mismatch/legacy-ncx-uid-mismatch.epub: A legacy NCX in an EPUB 3 package whose dtb:uid differs from the unique identifier.

The EPUB 3 template's files with the change for this set, made with
scripts/lib/packagevariants.py.

Run: python3 scripts/epub-3.3/package/sec-item-elem/legacy-ncx-uid-mismatch/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import packagevariants as pv  # noqa: E402

SET = "epub-3.3/package/sec-item-elem/legacy-ncx-uid-mismatch"


def epub2_template():
    """The EPUB 2 template's build module, loaded under another module name."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("epub2_template", ROOT / "scripts/templates/epub2-minimal/build.py")
    t2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t2)
    return t2


def main() -> None:
    info = eb.load_set(
        SET, title="A legacy NCX in an EPUB 3 package whose dtb:uid differs from the unique identifier",
        description="The EPUB 3 package has a legacy NCX, as in legacy-ncx, but the NCX's dtb:uid differs from the package's unique identifier, as in the EPUB 2 set ncx-uid-mismatch. Does a validator reject it?",
        subject="EPUB 3.3 package document")
    t2 = epub2_template()
    ncx = t2.ncx(info, [("about.xhtml", "About this book"), ("content.xhtml", "Content")])
    ncx = ncx.replace(f'name="dtb:uid" content="{info.identifier}"', 'name="dtb:uid" content="urn:uuid:00000000-0000-5000-8000-000000000000"')
    files = pv.legacy_ncx(epub3.package(info), ncx)
    out = eb.write_epub(info.book_dir / "legacy-ncx-uid-mismatch.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
