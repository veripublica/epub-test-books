# `accessibilityFeature` with only the value `none`

- Book: `feature-none-only.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-package/feature-none-only/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: epubveri, after its review of the first 21 accessibility sets
- Issue: [#1159](https://github.com/veripublica/epub-test-books/issues/1159)
- Other clauses: EPUB Accessibility 1.1 `sec-disc-package`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The only `schema:accessibilityFeature` in the metadata has the value `none`. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. The property is there, and its one value contradicts nothing. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The only `schema:accessibilityFeature` in the metadata has the value `none`. Does an accessibility check accept it?

## Clause

Accessibility Properties for Discoverability Vocabulary 1.2, [`feature-none`](https://www.w3.org/community/reports/a11y-discov-vocab/CG-FINAL-vocabulary-20261210/#feature-none):

> The none value must not be set with any other feature value.

EPUB Accessibility 1.1, [`sec-disc-package`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-package):

> EPUB publications MUST include the following accessibility metadata:

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. The property is there, and its one value contradicts nothing. The book is a valid EPUB.

This is the near miss of `feature-none-and-other` and of `accessibility-feature-missing`. The value is test data: the book does have a table of contents. The EPUB 3 template is the same near miss for `accessibilityHazard`, which has only `none`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i feature-none-only.epub -u --advisory` | no findings; VALID | `feature-none-only.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck feature-none-only.epub -u` | no findings; VALID | `feature-none-only.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i feature-none-only.epub -u --advisory --accessibility` | no finding | `feature-none-only.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, one `<meta property="schema:accessibilityFeature">none</meta>` takes the place of the template's three features.

## History

- 2026-12-31: First version.
