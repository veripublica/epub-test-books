# `dcterms:conformsTo` with the URL of WCAG 2.1

- Book: `conforms-to-wcag-url.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-conf-reporting-pub/conforms-to-wcag-url/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1174](https://github.com/veripublica/epub-test-books/issues/1174)
- Other clauses: EPUB Accessibility 1.1 `sec-conf-reporting-pub`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

`dcterms:conformsTo` has the value `https://www.w3.org/TR/WCAG21/`. Everything else is the EPUB 3 template, which raises no finding.

The claim is test data. It says nothing about whether this book conforms.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. The value claims WCAG and not EPUB Accessibility, and the section allows such a claim, so the pattern does not apply. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

`dcterms:conformsTo` has the value `https://www.w3.org/TR/WCAG21/`. Does an accessibility check take it for a malformed claim?

## Clause

EPUB Accessibility 1.1, [`other-conformance-claims`](https://www.w3.org/TR/epub-a11y-11/#other-conformance-claims):

> For example, if an EPUB publication only meets WCAG conformance requirements (i.e., does not fully conform to this specification), EPUB creators can add a dcterms:conformsTo property with a conformance URL defined in the Required Components of a Conformance Claim [wcag2].

EPUB Accessibility 1.1, [`sec-conf-reporting-pub`](https://www.w3.org/TR/epub-a11y-11/#sec-conf-reporting-pub):

> To indicate conformance to the accessibility requirements of this specification, an EPUB publication [epub-3] MUST specify in its metadata section a conformsTo property [dcterms] whose value, after whitespace normalization [xml], exactly matches (i.e., both in case and spacing) the following pattern:

> EPUB Accessibility A11Y-VER - WCAG WCAG-VER Level WCAG-LVL

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. The value claims WCAG and not EPUB Accessibility, and the section allows such a claim, so the pattern does not apply. The book is a valid EPUB.

The claim is test data. It says nothing about whether this book conforms. The clause for other claims stands in a non-normative section.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i conforms-to-wcag-url.epub -u --advisory` | no findings; VALID | `conforms-to-wcag-url.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck conforms-to-wcag-url.epub -u` | no findings; VALID | `conforms-to-wcag-url.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i conforms-to-wcag-url.epub -u --advisory --accessibility` | no finding | `conforms-to-wcag-url.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta property="dcterms:conformsTo">https://www.w3.org/TR/WCAG21/</meta>` and `<meta property="a11y:certifiedBy">veripublica</meta>` are added to `metadata`.

## History

- 2026-12-31: First version.
