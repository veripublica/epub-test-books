# An EPUB 2 conformance claim with no `a11y:certifiedBy`

- Book: `epub2-certified-by-missing.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-a11y-1.1/sec-evaluator-name/epub2-certified-by-missing/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-007
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1163](https://github.com/veripublica/epub-test-books/issues/1163)
- Other clauses: EPUB Accessibility 1.1 `sec-conf-reporting-pub`, EPUB Accessibility 1.1 `sec-application`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An EPUB 2 book claims `EPUB Accessibility 1.1 - WCAG 2.1 Level AA` in a `meta` with `name` and `content`, and no `a11y:certifiedBy` names who evaluated it. Everything else is the EPUB 2 template, which raises no finding.

The claim is test data. It says nothing about whether this book conforms.

Expected result: valid as an EPUB. For accessibility, A11Y-007 expected. The metadata must name the party that evaluated the publication, so an accessibility check reports that the name is missing. The book is still a valid EPUB 2 publication: EPUB 2.0.1 does not mention EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An EPUB 2 book claims `EPUB Accessibility 1.1 - WCAG 2.1 Level AA` in a `meta` with `name` and `content`, and no `a11y:certifiedBy` names who evaluated it. Does an accessibility check report it?

## Clause

EPUB Accessibility 1.1, [`sec-evaluator-name`](https://www.w3.org/TR/epub-a11y-11/#sec-evaluator-name):

> The package document metadata MUST include an a11y:certifiedBy property that specifies the name of the party that evaluated the EPUB publication.

EPUB Accessibility 1.1, [`sec-conf-reporting-pub`](https://www.w3.org/TR/epub-a11y-11/#sec-conf-reporting-pub):

> To indicate conformance to the accessibility requirements of this specification, an EPUB publication [epub-3] MUST specify in its metadata section a conformsTo property [dcterms] whose value, after whitespace normalization [xml], exactly matches (i.e., both in case and spacing) the following pattern:

> EPUB Accessibility A11Y-VER - WCAG WCAG-VER Level WCAG-LVL

EPUB Accessibility 1.1, [`sec-application`](https://www.w3.org/TR/epub-a11y-11/#sec-application):

> This specification is applicable to any EPUB publication, even if the content conforms to an older version of EPUB that does not refer to this specification (e.g., EPUB 2 [opf-201]).

## Expected result

**EPUB: valid. Accessibility: A11Y-007 expected.** The metadata must name the party that evaluated the publication, so an accessibility check reports that the name is missing. The book is still a valid EPUB 2 publication: EPUB 2.0.1 does not mention EPUB Accessibility.

The claim is test data. It says nothing about whether this book conforms. `certified-by-missing` is the same set for EPUB 3, and says why the name is asked for only when there is a claim.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i epub2-certified-by-missing.epub -u --advisory` | no findings; VALID | `epub2-certified-by-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck epub2-certified-by-missing.epub -u` | no findings; VALID | `epub2-certified-by-missing.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i epub2-certified-by-missing.epub -u --advisory --accessibility` | A11Y-007 | `epub2-certified-by-missing.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta name="dcterms:conformsTo" content="EPUB Accessibility 1.1 - WCAG 2.1 Level AA"/>` is added to `metadata`.

## History

- 2026-12-31: First version.
