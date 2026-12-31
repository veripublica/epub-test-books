# `dcterms:conformsTo` with the value `none`

- Book: `conforms-to-none.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-none/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1138](https://github.com/veripublica/epub-test-books/issues/1138)
- Other clauses: EPUB Accessibility 1.1 `sec-conf-reporting-pub`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

`dcterms:conformsTo` has the value `none`. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. `none` is the value for a publication that meets no accessibility standard. It is not a claim, so the pattern does not apply and no evaluator has to be named. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

`dcterms:conformsTo` has the value `none`. Does an accessibility check take it for a malformed claim?

## Clause

EPUB Accessibility 1.1, [`other-conformance-claims`](https://www.w3.org/TR/epub-a11y-11/#other-conformance-claims):

> Conversely, EPUB creators might need to indicate that an EPUB publication does not meet any accessibility standards (e.g., in order to claim an exemption). In these cases, they can use a dcterms:conformsTo property with value "none".

EPUB Accessibility 1.1, [`sec-conf-reporting-pub`](https://www.w3.org/TR/epub-a11y-11/#sec-conf-reporting-pub):

> To indicate conformance to the accessibility requirements of this specification, an EPUB publication [epub-3] MUST specify in its metadata section a conformsTo property [dcterms] whose value, after whitespace normalization [xml], exactly matches (i.e., both in case and spacing) the following pattern:

> EPUB Accessibility A11Y-VER - WCAG WCAG-VER Level WCAG-LVL

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. `none` is the value for a publication that meets no accessibility standard. It is not a claim, so the pattern does not apply and no evaluator has to be named. The book is a valid EPUB.

The clause for `none` stands in a non-normative section.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i conforms-to-none.epub -u --advisory` | no findings; VALID | `conforms-to-none.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck conforms-to-none.epub -u` | no findings; VALID | `conforms-to-none.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i conforms-to-none.epub -u --advisory --accessibility` | no finding | `conforms-to-none.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta property="dcterms:conformsTo">none</meta>` is added to `metadata`. There is no `a11y:certifiedBy`, because the book makes no claim.

## History

- 2026-12-31: First version.
