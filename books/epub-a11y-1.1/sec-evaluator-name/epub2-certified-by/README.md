# An EPUB 2 conformance claim with `a11y:certifiedBy`

- Book: `epub2-certified-by.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-a11y-1.1/sec-evaluator-name/epub2-certified-by/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1162](https://github.com/veripublica/epub-test-books/issues/1162)
- Other clauses: EPUB Accessibility 1.1 `sec-conf-reporting-pub`, EPUB Accessibility 1.1 `sec-application`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An EPUB 2 book has a conformance claim and an `a11y:certifiedBy`, both as `meta` elements with `name` and `content`. Everything else is the EPUB 2 template, which raises no finding.

The claim is test data. It says nothing about whether this book conforms.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. Example 5 of the section writes the claim and the name in this way for an EPUB 2 package document. The book is a valid EPUB 2 publication.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An EPUB 2 book has a conformance claim and an `a11y:certifiedBy`, both as `meta` elements with `name` and `content`. Does an accessibility check accept them?

## Clause

EPUB Accessibility 1.1, [`sec-evaluator-name`](https://www.w3.org/TR/epub-a11y-11/#sec-evaluator-name):

> The package document metadata MUST include an a11y:certifiedBy property that specifies the name of the party that evaluated the EPUB publication.

EPUB Accessibility 1.1, [`sec-conf-reporting-pub`](https://www.w3.org/TR/epub-a11y-11/#sec-conf-reporting-pub):

> To indicate conformance to the accessibility requirements of this specification, an EPUB publication [epub-3] MUST specify in its metadata section a conformsTo property [dcterms] whose value, after whitespace normalization [xml], exactly matches (i.e., both in case and spacing) the following pattern:

> EPUB Accessibility A11Y-VER - WCAG WCAG-VER Level WCAG-LVL

EPUB Accessibility 1.1, [`sec-application`](https://www.w3.org/TR/epub-a11y-11/#sec-application):

> This specification is applicable to any EPUB publication, even if the content conforms to an older version of EPUB that does not refer to this specification (e.g., EPUB 2 [opf-201]).

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. Example 5 of the section writes the claim and the name in this way for an EPUB 2 package document. The book is a valid EPUB 2 publication.

The claim is test data. It says nothing about whether this book conforms. This is the near miss of `epub2-certified-by-missing`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i epub2-certified-by.epub -u --advisory` | no findings; VALID | `epub2-certified-by.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck epub2-certified-by.epub -u` | no findings; VALID | `epub2-certified-by.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i epub2-certified-by.epub -u --advisory --accessibility` | no finding | `epub2-certified-by.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta name="dcterms:conformsTo" content="EPUB Accessibility 1.1 - WCAG 2.1 Level AA"/>` and `<meta name="a11y:certifiedBy" content="veripublica"/>` are added to `metadata`.

## History

- 2026-12-31: First version.
