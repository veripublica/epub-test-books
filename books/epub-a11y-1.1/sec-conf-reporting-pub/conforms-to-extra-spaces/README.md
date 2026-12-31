# A conformance claim with extra spaces and a line break

- Book: `conforms-to-extra-spaces.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-extra-spaces/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1135](https://github.com/veripublica/epub-test-books/issues/1135)
- Other clauses: 

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The conformance claim has spaces around it, two spaces between two words and a line break in the middle. Everything else is the EPUB 3 template, which raises no finding.

The claim is test data. It says nothing about whether this book conforms.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. The value is compared after white space is normalized, and it then matches the pattern exactly. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The conformance claim has spaces around it, two spaces between two words and a line break in the middle. Does an accessibility check accept it?

## Clause

EPUB Accessibility 1.1, [`sec-conf-reporting-pub`](https://www.w3.org/TR/epub-a11y-11/#sec-conf-reporting-pub):

> To indicate conformance to the accessibility requirements of this specification, an EPUB publication [epub-3] MUST specify in its metadata section a conformsTo property [dcterms] whose value, after whitespace normalization [xml], exactly matches (i.e., both in case and spacing) the following pattern:

> EPUB Accessibility A11Y-VER - WCAG WCAG-VER Level WCAG-LVL

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. The value is compared after white space is normalized, and it then matches the pattern exactly. The book is a valid EPUB.

The claim is test data. It says nothing about whether this book conforms. This is the near miss of `conforms-to-lower-case`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i conforms-to-extra-spaces.epub -u --advisory` | no findings; VALID | `conforms-to-extra-spaces.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck conforms-to-extra-spaces.epub -u` | no findings; VALID | `conforms-to-extra-spaces.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i conforms-to-extra-spaces.epub -u --advisory --accessibility` | no finding | `conforms-to-extra-spaces.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta property="dcterms:conformsTo">…</meta>` is added to `metadata`. `<meta property="a11y:certifiedBy">veripublica</meta>` is there too, so the claim names its evaluator.

## History

- 2026-12-31: First version.
