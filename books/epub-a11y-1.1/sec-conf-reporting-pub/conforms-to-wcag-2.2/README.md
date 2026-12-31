# A conformance claim to WCAG 2.2

- Book: `conforms-to-wcag-2.2.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-wcag-2.2/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1173](https://github.com/veripublica/epub-test-books/issues/1173)
- Other clauses: EPUB Accessibility 1.1 `wcag-ver`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The conformance claim is `EPUB Accessibility 1.1 - WCAG 2.2 Level AA`. Everything else is the EPUB 3 template, which raises no finding.

The claim is test data. It says nothing about whether this book conforms.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. The section lists this value among the valid ones. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The conformance claim is `EPUB Accessibility 1.1 - WCAG 2.2 Level AA`. Does an accessibility check accept the later WCAG version?

## Clause

EPUB Accessibility 1.1, [`sec-conf-reporting-pub`](https://www.w3.org/TR/epub-a11y-11/#sec-conf-reporting-pub):

> EPUB Accessibility 1.1 - WCAG 2.2 Level AA

EPUB Accessibility 1.1, [`wcag-ver`](https://www.w3.org/TR/epub-a11y-11/#wcag-ver):

> Specifies the version number of WCAG the publication conforms to. The value MUST be 2.0 or higher.

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. The section lists this value among the valid ones. The book is a valid EPUB.

The claim is test data. It says nothing about whether this book conforms. This is the near miss of `conforms-to-wcag-1.0`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i conforms-to-wcag-2.2.epub -u --advisory` | no findings; VALID | `conforms-to-wcag-2.2.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck conforms-to-wcag-2.2.epub -u` | no findings; VALID | `conforms-to-wcag-2.2.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i conforms-to-wcag-2.2.epub -u --advisory --accessibility` | no finding | `conforms-to-wcag-2.2.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta property="dcterms:conformsTo">EPUB Accessibility 1.1 - WCAG 2.2 Level AA</meta>` and `<meta property="a11y:certifiedBy">veripublica</meta>` are added to `metadata`.

## History

- 2026-12-31: First version.
