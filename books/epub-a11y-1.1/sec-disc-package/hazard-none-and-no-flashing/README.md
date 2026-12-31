# `accessibilityHazard` with `none` and `noFlashingHazard`

- Book: `hazard-none-and-no-flashing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-package/hazard-none-and-no-flashing/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: epubveri, after its review of the first 21 accessibility sets
- Issue: [#1161](https://github.com/veripublica/epub-test-books/issues/1161)
- Other clauses: Accessibility Properties for Discoverability Vocabulary 1.2 `hazard-none`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The metadata has `schema:accessibilityHazard` with `none` and with `noFlashingHazard`. The second only repeats a part of the first. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports no fault. The two values agree. The vocabulary says that `noFlashingHazard` should not be set beside `none`; it does not say must not. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The metadata has `schema:accessibilityHazard` with `none` and with `noFlashingHazard`. The second only repeats a part of the first. Does an accessibility check leave it alone?

## Clause

Accessibility Properties for Discoverability Vocabulary 1.2, [`noFlashingHazard`](https://www.w3.org/community/reports/a11y-discov-vocab/CG-FINAL-vocabulary-20261210/#noFlashingHazard):

> The noFlashingHazard value must not be set when any of the flashing, unknownFlashing, or unknown values is set.

> It should not be set when the none value is set.

Accessibility Properties for Discoverability Vocabulary 1.2, [`hazard-none`](https://www.w3.org/community/reports/a11y-discov-vocab/CG-FINAL-vocabulary-20261210/#hazard-none):

> The none value must not be set when specifying either a known hazard or the unknown value.

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports no fault. The two values agree. The vocabulary says that `noFlashingHazard` should not be set beside `none`; it does not say must not. The book is a valid EPUB.

This is the near miss of `hazard-none-and-flashing`. A check may still advise against the pair.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i hazard-none-and-no-flashing.epub -u --advisory` | no findings; VALID | `hazard-none-and-no-flashing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck hazard-none-and-no-flashing.epub -u` | no findings; VALID | `hazard-none-and-no-flashing.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i hazard-none-and-no-flashing.epub -u --advisory --accessibility` | no finding | `hazard-none-and-no-flashing.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta property="schema:accessibilityHazard">noFlashingHazard</meta>` is added after the template's `none`.

## History

- 2026-12-31: First version.
