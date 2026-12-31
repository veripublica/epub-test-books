# Accessibility metadata only in a linked record

- Book: `discovery-metadata-linked-record-only.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-linked-rec/discovery-metadata-linked-record-only/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1175](https://github.com/veripublica/epub-test-books/issues/1175)
- Other clauses: EPUB Accessibility 1.1 `sec-disc-package`, EPUB 3.3 `sec-link-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The five accessibility properties are in a JSON-LD record that a `link` element references, and not in the package document. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005 expected. Metadata that is only in a linked record does not satisfy the requirements, so an accessibility check reports the five as missing. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The five accessibility properties are in a JSON-LD record that a `link` element references, and not in the package document. Does an accessibility check report them as missing?

## Clause

EPUB Accessibility 1.1, [`sec-disc-linked-rec`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-linked-rec):

> Accessibility metadata can also be included in linked records [epub-3] (i.e., metadata records referenced from link elements), but the inclusion of such metadata solely in a linked record does not satisfy the discoverability requirements of this specification.

EPUB Accessibility 1.1, [`sec-disc-package`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-package):

> EPUB publications MUST include the following accessibility metadata:

> EPUB publications SHOULD include the following [schema-org] accessibility metadata:

EPUB 3.3, [`sec-link-elem`](https://www.w3.org/TR/epub-33/#sec-link-elem):

> EPUB creators MUST NOT list them in the manifest.

## Expected result

**EPUB: valid. Accessibility: A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005 expected.** Metadata that is only in a linked record does not satisfy the requirements, so an accessibility check reports the five as missing. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

The record is in the container and not in the manifest, as EPUB 3.3 asks of a linked resource.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i discovery-metadata-linked-record-only.epub -u --advisory` | no findings; VALID | `discovery-metadata-linked-record-only.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck discovery-metadata-linked-record-only.epub -u` | no findings; VALID | `discovery-metadata-linked-record-only.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i discovery-metadata-linked-record-only.epub -u --advisory --accessibility` | A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005 | `discovery-metadata-linked-record-only.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, the template's five `schema:` properties are taken out and `<link rel="record" href="record.json" media-type="application/ld+json"/>` is added. `OEBPS/record.json` holds the same values.

## History

- 2026-12-31: First version.
