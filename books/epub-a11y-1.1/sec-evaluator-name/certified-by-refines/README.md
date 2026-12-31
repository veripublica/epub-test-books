# `a11y:certifiedBy` that refines the claim

- Book: `certified-by-refines.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-evaluator-name/certified-by-refines/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1147](https://github.com/veripublica/epub-test-books/issues/1147)
- Other clauses: EPUB Accessibility 1.1 `sec-conf-reporting-pub`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

`a11y:certifiedBy` has `refines="#conf"`, which points at the conformance claim. Everything else is the EPUB 3 template, which raises no finding.

The claim is test data. It says nothing about whether this book conforms.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. The name is there. Examples 2 to 4 of the section write it in this way. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

`a11y:certifiedBy` has `refines="#conf"`, which points at the conformance claim. Does an accessibility check find the name of the evaluator?

## Clause

EPUB Accessibility 1.1, [`sec-evaluator-name`](https://www.w3.org/TR/epub-a11y-11/#sec-evaluator-name):

> The package document metadata MUST include an a11y:certifiedBy property that specifies the name of the party that evaluated the EPUB publication.

EPUB Accessibility 1.1, [`sec-conf-reporting-pub`](https://www.w3.org/TR/epub-a11y-11/#sec-conf-reporting-pub):

> To indicate conformance to the accessibility requirements of this specification, an EPUB publication [epub-3] MUST specify in its metadata section a conformsTo property [dcterms] whose value, after whitespace normalization [xml], exactly matches (i.e., both in case and spacing) the following pattern:

> EPUB Accessibility A11Y-VER - WCAG WCAG-VER Level WCAG-LVL

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. The name is there. Examples 2 to 4 of the section write it in this way. The book is a valid EPUB.

The claim is test data. It says nothing about whether this book conforms. This is the near miss of `certified-by-missing`. A check that passes over every `meta` with `refines` would report the name as missing, wrongly.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i certified-by-refines.epub -u --advisory` | no findings; VALID | `certified-by-refines.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck certified-by-refines.epub -u` | no findings; VALID | `certified-by-refines.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i certified-by-refines.epub -u --advisory --accessibility` | no finding | `certified-by-refines.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta property="dcterms:conformsTo" id="conf">EPUB Accessibility 1.1 - WCAG 2.1 Level AA</meta>` and `<meta property="a11y:certifiedBy" refines="#conf">veripublica</meta>` are added to `metadata`.

## History

- 2026-12-31: First version.
