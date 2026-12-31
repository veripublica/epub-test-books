# A conformance claim with more text after the level

- Book: `conforms-to-trailing-text.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-trailing-text/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-006
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1170](https://github.com/veripublica/epub-test-books/issues/1170)
- Other clauses: EPUB 3.3 `sec-epub-conf`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The conformance claim is `EPUB Accessibility 1.1 - WCAG 2.1 Level AA (self-assessed)`. Everything else is the EPUB 3 template, which raises no finding.

The claim is test data. It says nothing about whether this book conforms.

Expected result: valid as an EPUB. For accessibility, A11Y-006 expected. The value must match the pattern exactly, and the pattern ends with the level, so an accessibility check reports the claim. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The conformance claim is `EPUB Accessibility 1.1 - WCAG 2.1 Level AA (self-assessed)`. Does an accessibility check report the text after the level?

## Clause

EPUB Accessibility 1.1, [`sec-conf-reporting-pub`](https://www.w3.org/TR/epub-a11y-11/#sec-conf-reporting-pub):

> To indicate conformance to the accessibility requirements of this specification, an EPUB publication [epub-3] MUST specify in its metadata section a conformsTo property [dcterms] whose value, after whitespace normalization [xml], exactly matches (i.e., both in case and spacing) the following pattern:

> EPUB Accessibility A11Y-VER - WCAG WCAG-VER Level WCAG-LVL

EPUB 3.3, [`sec-epub-conf`](https://www.w3.org/TR/epub-33/#sec-epub-conf):

> SHOULD conform to the accessibility requirements defined in [epub-a11y-11].

## Expected result

**EPUB: valid. Accessibility: A11Y-006 expected.** The value must match the pattern exactly, and the pattern ends with the level, so an accessibility check reports the claim. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

The claim is test data. It says nothing about whether this book conforms. A check that looks for the pattern anywhere in the value would miss this one.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i conforms-to-trailing-text.epub -u --advisory` | no findings; VALID | `conforms-to-trailing-text.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck conforms-to-trailing-text.epub -u` | no findings; VALID | `conforms-to-trailing-text.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i conforms-to-trailing-text.epub -u --advisory --accessibility` | A11Y-006 | `conforms-to-trailing-text.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta property="dcterms:conformsTo">EPUB Accessibility 1.1 - WCAG 2.1 Level AA (self-assessed)</meta>` and `<meta property="a11y:certifiedBy">veripublica</meta>` are added to `metadata`.

## History

- 2026-12-31: First version.
