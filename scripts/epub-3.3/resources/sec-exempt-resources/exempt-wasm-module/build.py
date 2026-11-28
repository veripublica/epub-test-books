# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Build books/epub-3.3/resources/sec-exempt-resources/exempt-wasm-module/exempt-wasm-module.epub: A WebAssembly module that a script fetches (valid).

The EPUB 3 template with a script and an empty WebAssembly module.

Run: python3 scripts/epub-3.3/resources/sec-exempt-resources/exempt-wasm-module/build.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "scripts/lib"), str(ROOT / "scripts/templates/epub3-minimal")]
import build as epub3  # noqa: E402
import epubbook as eb  # noqa: E402
import minimedia  # noqa: E402,F401
import navvariants as nv  # noqa: E402,F401
import packagevariants as pv  # noqa: E402
import resourcevariants as rv  # noqa: E402

SET = "epub-3.3/resources/sec-exempt-resources/exempt-wasm-module"
JS = 'fetch("module.wasm").then((r) => r.arrayBuffer()).then((b) => WebAssembly.instantiate(b));\n'
WASM = b"\x00asm\x01\x00\x00\x00"   # the smallest valid module: magic and version


def main() -> None:
    info = eb.load_set(
        SET, title='A WebAssembly module that a script fetches (valid)',
        description='script.js fetches module.wasm, an application/wasm item with no fallback, and instantiates it. Does a validator accept the book?',
        subject="EPUB 3.3 publication resources")
    content = rv.head_add(epub3.xhtml("Content", pv.section("    <p>Content.</p>")), '<script src="script.js"></script>')
    files = epub3.package(info, content=content, extra=[("js", "script.js", "application/javascript", "", JS), ("wasm", "module.wasm", "application/wasm", "", WASM)])
    files = rv.content_properties(files, "scripted")
    out = eb.write_epub(info.book_dir / "exempt-wasm-module.epub", files)
    print(out.relative_to(eb.ROOT))


if __name__ == "__main__":
    main()
