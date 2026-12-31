# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-a11y-1.1/sec-wcag-conf/epub2-img-no-alt/epub2-img-no-alt.epub: An img with no text alternative in an EPUB 2 book.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-a11y-1.1/sec-wcag-conf/epub2-img-no-alt/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import a11yvariants as av  # noqa: E402
import epubbook as eb  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-a11y-1.1/sec-wcag-conf/epub2-img-no-alt"


def main() -> None:
    info = eb.load_set(
        SET, title='An img with no text alternative in an EPUB 2 book',
        description='In an EPUB 2 book, an img has none of alt, title and the ARIA attributes. Does an accessibility check report it?',
        subject="EPUB Accessibility 1.1")
    content = rv.swap(epub2.content_doc(), "    </div>", '    <p><img src="image.jpg"/></p>\n    </div>')
    files = av.epub2_image_no_alternative(epub2.package(info, content=content, extra=[rv.JPG[:3] + rv.JPG[4:]]))
    out = eb.write_epub(info.book_dir / "epub2-img-no-alt.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
