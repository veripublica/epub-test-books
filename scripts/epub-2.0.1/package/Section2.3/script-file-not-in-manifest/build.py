# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/package/Section2.3/script-file-not-in-manifest/script-file-not-in-manifest.epub: An EPUB 2 script file that is not in the manifest.

The EPUB 2 template's files with the change for this set.

Run: python3 scripts/epub-2.0.1/package/Section2.3/script-file-not-in-manifest/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/package/Section2.3/script-file-not-in-manifest"


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 2 script file that is not in the manifest',
        description='content.xhtml has a script whose src names script.js. The file is in the container, but the manifest does not list it. Does a validator reject the book?',
        subject="EPUB 2.0.1 package")
    script = '<script type="text/javascript" src="script.js"></script>'
    files = epub2.package(info, content=ov.doc(epub2, "    <p>Content.</p>", [script]))
    files.append(("OEBPS/script.js", "var a = 1;\n"))
    out = eb.write_epub(info.book_dir / "script-file-not-in-manifest.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
