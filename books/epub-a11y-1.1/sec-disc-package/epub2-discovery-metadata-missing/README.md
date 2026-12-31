# No accessibility metadata in an EPUB 2 book

- Book: `epub2-discovery-metadata-missing.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-package/epub2-discovery-metadata-missing/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005
- Marks: none
- Asked for by: epubveri, after its review of the first 21 accessibility sets
- Issue: [#1157](https://github.com/veripublica/epub-test-books/issues/1157)
- Other clauses: EPUB Accessibility 1.1 `sec-application`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An EPUB 2 book has none of the five accessibility properties. Everything else is the EPUB 2 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005 expected. EPUB Accessibility 1.1 applies to a publication of any version, so an accessibility check reports the five as missing. The book is still a valid EPUB 2 publication: EPUB 2.0.1 does not mention EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An EPUB 2 book has none of the five accessibility properties. Does an accessibility check report each of them?

## Clause

EPUB Accessibility 1.1, [`sec-disc-package`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-package):

> EPUB publications MUST include the following accessibility metadata:

> EPUB publications SHOULD include the following [schema-org] accessibility metadata:

EPUB Accessibility 1.1, [`sec-application`](https://www.w3.org/TR/epub-a11y-11/#sec-application):

> This specification is applicable to any EPUB publication, even if the content conforms to an older version of EPUB that does not refer to this specification (e.g., EPUB 2 [opf-201]).

## Expected result

**EPUB: valid. Accessibility: A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005 expected.** EPUB Accessibility 1.1 applies to a publication of any version, so an accessibility check reports the five as missing. The book is still a valid EPUB 2 publication: EPUB 2.0.1 does not mention EPUB Accessibility.

The EPUB 2 form is `<meta name="schema:accessMode" content="textual"/>`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i epub2-discovery-metadata-missing.epub -u --advisory` | no findings; VALID | `epub2-discovery-metadata-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck epub2-discovery-metadata-missing.epub -u` | no findings; VALID | `epub2-discovery-metadata-missing.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i epub2-discovery-metadata-missing.epub -u --advisory --accessibility` | A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005 | `epub2-discovery-metadata-missing.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, the template's `meta` elements whose `name` starts with `schema:` are taken out.

## History

- 2026-12-31: First version.
