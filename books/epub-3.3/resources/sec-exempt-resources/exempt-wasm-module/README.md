# A WebAssembly module that a script fetches (valid)

- Book: `exempt-wasm-module.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-exempt-resources/exempt-wasm-module/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, from the EPUB 3.4 change log (w3c/epub-specs#2649)
- Issue: [#718](https://github.com/veripublica/epub-test-books/issues/718)
- Other clauses: EPUB 3.4 `sec-exempt-resources`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml loads script.js, and its manifest item has the scripted property. script.js fetches module.wasm and instantiates it. module.wasm is the smallest valid WebAssembly module, eight bytes, and its manifest item is application/wasm with no fallback. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. module.wasm is not in the spine and is not embedded in a content document, so it is an exempt resource and needs no fallback.

## Question

`script.js` fetches `module.wasm`, an `application/wasm` item with no fallback. Does a validator accept the book?

## Clause

EPUB 3.3, [`sec-exempt-resources`](https://www.w3.org/TR/epub-33/#sec-exempt-resources) (3.4 Exempt resources):

> In addition to the content-specific exemptions, a resource is classified as an exempt resource if:

> - it is not referenced from a spine itemref element (i.e., used as a foreign content document); and

> - it is not embedded directly in EPUB content documents (e.g., via [html] embedded content and [svg] image and foreignObject elements).

> The primary case for this exemption is to allow data files to travel with an EPUB publication, whether for scripts to use in their constituent EPUB content documents or for external applications to use (e.g., a scientific journal might include a data set with instructions on how to extract it from the EPUB container).

EPUB 3.4, [`sec-exempt-resources`](https://www.w3.org/TR/epub-34/#sec-exempt-resources) (3.4 Exempt resources; Candidate Recommendation Draft, 25 November 2026):

> script code modules, such as WebAssembly [wasm-core-2];

## Expected result

Valid. `module.wasm` is not in the spine and is not embedded in a content document; a script fetches it. So it is an exempt resource and needs no fallback.

EPUB 3.4 names WebAssembly modules as an example of this exemption, and its change log calls that a clarification of the existing exemption (w3c/epub-specs#2649), so the verdict is the same in both versions.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i exempt-wasm-module.epub -u --advisory` | USAGE OPF-097; VALID | `exempt-wasm-module.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck exempt-wasm-module.epub -u` | USAGE OPF-097; VALID | `exempt-wasm-module.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Both also report USAGE OPF-097: no content document references `module.wasm`. The reference is in `script.js`, which neither tool follows. USAGE OPF-097 does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with `<script src="script.js"></script>` in the head of `content.xhtml` and `properties="scripted"` on its item. `OEBPS/script.js` (`application/javascript`) runs `fetch("module.wasm")` and `WebAssembly.instantiate`. `OEBPS/module.wasm` (`application/wasm`) is the eight bytes `00 61 73 6D 01 00 00 00`, the smallest valid module.

## History

- 2026-11-28: First version.
