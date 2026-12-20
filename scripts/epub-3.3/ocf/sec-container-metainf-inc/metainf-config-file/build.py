# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/ocf/sec-container-metainf-inc/metainf-config-file/metainf-config-file.epub: A configuration file in META-INF that is not a reserved file (valid).

The EPUB 3 template's files with the change for this set, written as a
container by scripts/lib/ocfvariants.py.

Run: python3 scripts/epub-3.3/ocf/sec-container-metainf-inc/metainf-config-file/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import ocfvariants as ov  # noqa: E402

SET = "epub-3.3/ocf/sec-container-metainf-inc/metainf-config-file"


def main() -> None:
    info = eb.load_set(
        SET, title='A configuration file in META-INF that is not a reserved file (valid)',
        description='The container also holds META-INF/options.xml: <?xml version="1.0" encoding="UTF-8"?>, then <options xmlns="https://example.org/epub-test-books/ns"/>. It is not in the manifest and nothing refers to it. Does a validator accept the book?',
        subject="EPUB 3.3 OCF")
    out = info.book_dir / "metainf-config-file.epub"
    out.write_bytes(ov.metainf_config_file(epub3.package(info)))
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
