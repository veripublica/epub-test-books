# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-2.0.1/ocf/Section3.5/metainf-config-file/metainf-config-file.epub: A configuration file in META-INF that OCF does not name (valid).

The EPUB 2 template's files are built for this set, then written as a
container by scripts/lib/ocf2variants.py.

Run: python3 scripts/epub-2.0.1/ocf/Section3.5/metainf-config-file/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub2-minimal")]
import build as epub2  # noqa: E402
import epubbook as eb  # noqa: E402
import ocf2variants as ov2  # noqa: E402

SET = "epub-2.0.1/ocf/Section3.5/metainf-config-file"


def main() -> None:
    info = eb.load_set(
        SET, title='A configuration file in META-INF that OCF does not name (valid)',
        description='The container also holds META-INF/options.xml: <?xml version="1.0" encoding="UTF-8"?>, then <options xmlns="https://example.org/epub-test-books/ns"/>. It is not in the manifest and nothing refers to it. Does a validator accept the book?',
        subject="EPUB 2.0.1 OCF")
    out = info.book_dir / "metainf-config-file.epub"
    out.write_bytes(ov2.metainf_config_file(epub2.package(info)))
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
