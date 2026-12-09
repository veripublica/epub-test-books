# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ops/Section1.4.1.2/stray-end-tag-after-self-closed-div/stray-end-tag-after-self-closed-div.epub: An EPUB 2 content document with an end tag that closes nothing, after a self-closed div.

The EPUB 2 template's files, with the body of content.xhtml replaced.

Run: python3 scripts/epub-2.0.1/ops/Section1.4.1.2/stray-end-tag-after-self-closed-div/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epub2variants as e2  # noqa: E402,F401
import epubbook as eb  # noqa: E402
import opsvariants as ov  # noqa: E402

SET = "epub-2.0.1/ops/Section1.4.1.2/stray-end-tag-after-self-closed-div"
BODY = '    <div class="empty"/><div><p>Text</p></div></div>'


def main() -> None:
    info = eb.load_set(
        SET, title='An EPUB 2 content document with an end tag that closes nothing, after a self-closed div',
        description='In content.xhtml, the body holds <div class="empty"/><div><p>Text</p></div></div>. Does a validator reject it?',
        subject='EPUB 2.0.1 content documents')
    files = epub2.package(info, content=epub2.xhtml("Content", BODY))
    out = eb.write_epub(info.book_dir / "stray-end-tag-after-self-closed-div.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
