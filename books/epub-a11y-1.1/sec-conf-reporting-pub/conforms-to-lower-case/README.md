# A conformance claim in lower case

- Book: `conforms-to-lower-case.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-lower-case/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-006
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1137](https://github.com/veripublica/epub-test-books/issues/1137)
- Other clauses: EPUB 3.3 `sec-epub-conf`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The conformance claim is `epub accessibility 1.1 - WCAG 2.1 Level AA`, with `EPUB Accessibility` in lower case. Everything else is the EPUB 3 template, which raises no finding.

The claim is test data. It says nothing about whether this book conforms.

Expected result: valid as an EPUB. For accessibility, A11Y-006 expected. The value must match the pattern in case and spacing, and this one differs in case, so an accessibility check reports it. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The conformance claim is `epub accessibility 1.1 - WCAG 2.1 Level AA`, with `EPUB Accessibility` in lower case. Does an accessibility check report that it does not match the pattern?

## Clause

EPUB Accessibility 1.1, [`sec-conf-reporting-pub`](https://www.w3.org/TR/epub-a11y-11/#sec-conf-reporting-pub):

> To indicate conformance to the accessibility requirements of this specification, an EPUB publication [epub-3] MUST specify in its metadata section a conformsTo property [dcterms] whose value, after whitespace normalization [xml], exactly matches (i.e., both in case and spacing) the following pattern:

> EPUB Accessibility A11Y-VER - WCAG WCAG-VER Level WCAG-LVL

EPUB 3.3, [`sec-epub-conf`](https://www.w3.org/TR/epub-33/#sec-epub-conf):

> SHOULD conform to the accessibility requirements defined in [epub-a11y-11].

## Expected result

**EPUB: valid. Accessibility: A11Y-006 expected.** The value must match the pattern in case and spacing, and this one differs in case, so an accessibility check reports it. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

The claim is test data. It says nothing about whether this book conforms. The near miss is `conforms-to-extra-spaces`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i conforms-to-lower-case.epub -u --advisory` | no findings; VALID | `conforms-to-lower-case.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck conforms-to-lower-case.epub -u` | no findings; VALID | `conforms-to-lower-case.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i conforms-to-lower-case.epub -u --advisory --accessibility` | A11Y-006 | `conforms-to-lower-case.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta property="dcterms:conformsTo">epub accessibility 1.1 - WCAG 2.1 Level AA</meta>` is added to `metadata`. `<meta property="a11y:certifiedBy">veripublica</meta>` is there too, so the claim names its evaluator.

## History

- 2026-12-31: First version.
