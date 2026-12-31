# `accessibilityFeature` with `none` and other values

- Book: `feature-none-and-other.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-package/feature-none-and-other/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-008
- Marks: none
- Asked for by: epubveri, after its review of the first 21 accessibility sets
- Issue: [#1158](https://github.com/veripublica/epub-test-books/issues/1158)
- Other clauses: Accessibility Properties for Discoverability Vocabulary 1.2 `feature-none`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The metadata has `schema:accessibilityFeature` with `none`, beside the three features of the template. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, A11Y-008 expected. `none` says that the book has no accessibility features, and the vocabulary forbids it beside any other value, so an accessibility check reports it. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The metadata has `schema:accessibilityFeature` with `none`, beside the three features of the template. Does an accessibility check report that they contradict each other?

## Clause

EPUB Accessibility 1.1, [`sec-disc-package`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-package):

> EPUB publications MUST include the following accessibility metadata:

> accessibilityFeature — features and adaptations that contribute to the overall accessibility of the content (e.g., alternative text, extended descriptions, captions).

Accessibility Properties for Discoverability Vocabulary 1.2, [`feature-none`](https://www.w3.org/community/reports/a11y-discov-vocab/CG-FINAL-vocabulary-20261210/#feature-none):

> The none value must not be set with any other feature value.

## Expected result

**EPUB: valid. Accessibility: A11Y-008 expected.** `none` says that the book has no accessibility features, and the vocabulary forbids it beside any other value, so an accessibility check reports it. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

The vocabulary is a Final Community Group Report, not a W3C standard. EPUB Accessibility 1.1 refers to it for the list of values. epubveri reports the first pair that contradicts, once for each property.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i feature-none-and-other.epub -u --advisory` | no findings; VALID | `feature-none-and-other.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck feature-none-and-other.epub -u` | no findings; VALID | `feature-none-and-other.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i feature-none-and-other.epub -u --advisory --accessibility` | A11Y-008 | `feature-none-and-other.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta property="schema:accessibilityFeature">none</meta>` is added to `metadata`.

## History

- 2026-12-31: First version.
