# No `schema:accessModeSufficient` in the metadata

- Book: `access-mode-sufficient-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-package/access-mode-sufficient-missing/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-005
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1140](https://github.com/veripublica/epub-test-books/issues/1140)
- Other clauses: EPUB 3.3 `sec-epub-conf`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The package document has no `schema:accessModeSufficient`. The other four accessibility properties are there. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, A11Y-005 expected. EPUB Accessibility 1.1 recommends `schema:accessModeSufficient`, so an accessibility check reports that it is missing. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The package document has no `schema:accessModeSufficient`. The other four accessibility properties are there. Does an accessibility check report the missing one?

## Clause

EPUB Accessibility 1.1, [`sec-disc-package`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-package):

> EPUB publications SHOULD include the following [schema-org] accessibility metadata:

> accessModeSufficient — a set of one or more access modes sufficient to consume the content without significant loss of information.

EPUB 3.3, [`sec-epub-conf`](https://www.w3.org/TR/epub-33/#sec-epub-conf):

> SHOULD conform to the accessibility requirements defined in [epub-a11y-11].

## Expected result

**EPUB: valid. Accessibility: A11Y-005 expected.** EPUB Accessibility 1.1 recommends `schema:accessModeSufficient`, so an accessibility check reports that it is missing. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

EPUB Accessibility 1.2, still a draft, swaps two levels: it requires `accessModeSufficient` and recommends `accessMode`. This set follows 1.1, the current Recommendation.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i access-mode-sufficient-missing.epub -u --advisory` | no findings; VALID | `access-mode-sufficient-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck access-mode-sufficient-missing.epub -u` | no findings; VALID | `access-mode-sufficient-missing.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i access-mode-sufficient-missing.epub -u --advisory --accessibility` | A11Y-005 | `access-mode-sufficient-missing.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, the template's `meta` with `schema:accessModeSufficient` is taken out.

## History

- 2026-12-31: First version.
