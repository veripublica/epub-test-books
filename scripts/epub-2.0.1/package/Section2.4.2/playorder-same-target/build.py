# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.4.2/playorder-same-target/playorder-same-target.epub: An NCX with two playOrder values for one target (valid).

The EPUB 2 template's files with one change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.4.2/playorder-same-target/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402
import epubbook as eb  # noqa: E402

SET = "epub-2.0.1/package/Section2.4.2/playorder-same-target"


def main() -> None:
    info = eb.load_set(
        SET, title='An NCX with two playOrder values for one target (valid)',
        description='In toc.ncx, the first and the third navPoint both point to about.xhtml, with playOrder="1" and playOrder="3". Does a validator accept it?',
        subject="EPUB 2.0.1 package")
    files = epub2.package(info)
    files = e2.ncx(files, '  </navMap>', '    <navPoint id="np3" playOrder="3">\n      <navLabel><text>About this book, again</text></navLabel>\n      <content src="about.xhtml"/>\n    </navPoint>\n  </navMap>')
    out = eb.write_epub(info.book_dir / "playorder-same-target.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
