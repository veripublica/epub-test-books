# `accessibilityHazard` with both `none` and `unknown`

- Book: `hazard-none-and-unknown.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-package/hazard-none-and-unknown/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-008
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1180](https://github.com/veripublica/epub-test-books/issues/1180)
- Other clauses: Accessibility Properties for Discoverability Vocabulary 1.2 `hazard-none`, Accessibility Properties for Discoverability Vocabulary 1.2 `hazard-unknown`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The metadata has `schema:accessibilityHazard` twice, once with `none` and once with `unknown`. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, A11Y-008 expected. The book cannot have no hazards and hazards that nobody could determine. The vocabulary forbids the pair, so an accessibility check reports it. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The metadata has `schema:accessibilityHazard` twice, once with `none` and once with `unknown`. Does an accessibility check report that the two contradict each other?

## Clause

EPUB Accessibility 1.1, [`sec-disc-package`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-package):

> EPUB publications MUST include the following accessibility metadata:

> accessibilityHazard — any potential hazards that the content presents (e.g., flashing, motion simulation, sound).

Accessibility Properties for Discoverability Vocabulary 1.2, [`hazard-none`](https://www.w3.org/community/reports/a11y-discov-vocab/CG-FINAL-vocabulary-20261210/#hazard-none):

> The none value must not be set when specifying either a known hazard or the unknown value.

Accessibility Properties for Discoverability Vocabulary 1.2, [`hazard-unknown`](https://www.w3.org/community/reports/a11y-discov-vocab/CG-FINAL-vocabulary-20261210/#hazard-unknown):

> The unknown value must not be set when specifying either a known hazard or the none value.

## Expected result

**EPUB: valid. Accessibility: A11Y-008 expected.** The book cannot have no hazards and hazards that nobody could determine. The vocabulary forbids the pair, so an accessibility check reports it. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

The vocabulary is a Final Community Group Report, not a W3C standard. EPUB Accessibility 1.1 refers to it for the list of values. The values are test data.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i hazard-none-and-unknown.epub -u --advisory` | no findings; VALID | `hazard-none-and-unknown.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck hazard-none-and-unknown.epub -u` | no findings; VALID | `hazard-none-and-unknown.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i hazard-none-and-unknown.epub -u --advisory --accessibility` | A11Y-008 | `hazard-none-and-unknown.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, two `schema:accessibilityHazard` elements, `none` and `unknown`, take the place of the template's `none`.

## History

- 2026-12-31: First version.
