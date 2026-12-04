# A link with a fragment to a document that is not in the manifest

- Book: `link-fragment-not-in-manifest.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-manifest-elem/link-fragment-not-in-manifest/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#747](https://github.com/veripublica/epub-test-books/issues/747)
- Other clauses: EPUB 3.3 `sec-spine-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml links to extra.xhtml#extra. The file and the id exist, but the manifest does not list the file. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A document that a spine document links to must be in the spine, and a spine entry needs a manifest item. This document has neither.

## Question

`content.xhtml` links to `extra.xhtml#extra`. The file and the `id` exist, but the manifest does not list the file. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-manifest-elem`](https://www.w3.org/TR/epub-33/#sec-manifest-elem):

> With the exception of the package document, the manifest MUST list all publication resources regardless of whether they are container resources or remote resources.

EPUB 3.3, [`sec-spine-elem`](https://www.w3.org/TR/epub-33/#sec-spine-elem):

> EPUB creators MUST list in the spine all EPUB and foreign content documents that are hyperlinked to from publication resources in the spine

## Expected result

Invalid. A document that a spine document links to must be in the spine, and a spine entry needs a manifest item. This document has neither.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i link-fragment-not-in-manifest.epub -u --advisory` | ERROR RSC-008, USAGE OPF-003; INVALID | `link-fragment-not-in-manifest.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-fragment-not-in-manifest.epub -u` | ERROR RSC-007, USAGE OPF-003; INVALID | `link-fragment-not-in-manifest.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report different messages but reach the same verdict.

epubveri reports RSC-008 (the file is not declared in the manifest), epubcheck RSC-007 (the file could not be found). The file is in the container, so RSC-008 fits better: [w3c/epubcheck#1794](https://github.com/w3c/epubcheck/issues/1794).

USAGE OPF-003 says the container holds a file that the manifest does not list. That is the same defect seen from the container, not a second one.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

`OEBPS/extra.xhtml` is put in the container with no manifest item and no spine entry. Its `section` has `id="extra"`. `content.xhtml` holds `<a href="extra.xhtml#extra">Extra</a>`.

## History

- 2026-12-03: First version.
