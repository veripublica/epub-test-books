# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-disc-package/discovery-metadata-epub2-form/discovery-metadata-epub2-form.epub: Accessibility metadata only in the EPUB 2 form.

The EPUB 3 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-disc-package/discovery-metadata-epub2-form/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-a11y-1.1/sec-disc-package/discovery-metadata-epub2-form"


def main() -> None:
    info = eb.load_set(
        SET, title='Accessibility metadata only in the EPUB 2 form',
        description='The five accessibility properties are written only in the EPUB 2 form, such as <meta name="schema:accessMode" content="textual"/>, in an EPUB 3 book. Does an accessibility check report all five as missing?',
        subject="EPUB Accessibility 1.1")
    files = av.epub2_form(epub3.package(info))
    out = eb.write_epub(info.book_dir / "discovery-metadata-epub2-form.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
