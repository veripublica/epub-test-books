# Accessibility metadata with a prefix other than `schema:`

- Book: `discovery-metadata-other-prefix.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-package/discovery-metadata-other-prefix/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1145](https://github.com/veripublica/epub-test-books/issues/1145)
- Other clauses: EPUB 3.3 `sec-prefix-attr`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The `package` element declares `prefix="s: http://schema.org/"`, and the five accessibility properties are written `s:accessMode`, `s:accessibilityFeature` and so on. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. The prefix stands for the same URL as the reserved prefix `schema:`, so these are the same properties. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The `package` element declares `prefix="s: http://schema.org/"`, and the five accessibility properties are written `s:accessMode`, `s:accessibilityFeature` and so on. Does an accessibility check find them?

## Clause

EPUB Accessibility 1.1, [`sec-disc-package`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-package):

> EPUB publications MUST include the following accessibility metadata:

> EPUB publications SHOULD include the following [schema-org] accessibility metadata:

EPUB 3.3, [`sec-prefix-attr`](https://www.w3.org/TR/epub-33/#sec-prefix-attr):

> The prefix attribute defines prefix mappings for use in property values.

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. The prefix stands for the same URL as the reserved prefix `schema:`, so these are the same properties. The book is a valid EPUB.

This is the near miss of the five sets with a missing property. A check that compares the text `schema:` would report all five here, wrongly.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i discovery-metadata-other-prefix.epub -u --advisory` | no findings; VALID | `discovery-metadata-other-prefix.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck discovery-metadata-other-prefix.epub -u` | no findings; VALID | `discovery-metadata-other-prefix.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i discovery-metadata-other-prefix.epub -u --advisory --accessibility` | no finding | `discovery-metadata-other-prefix.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `prefix="s: http://schema.org/"` is added to `package`, and `schema:` becomes `s:` in the template's `meta` elements.

## History

- 2026-12-31: First version.
