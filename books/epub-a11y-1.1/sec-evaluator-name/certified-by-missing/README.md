# A conformance claim with no `a11y:certifiedBy`

- Book: `certified-by-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-evaluator-name/certified-by-missing/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-007
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1146](https://github.com/veripublica/epub-test-books/issues/1146)
- Other clauses: EPUB Accessibility 1.1 `sec-conf-reporting-pub`, EPUB 3.3 `sec-epub-conf`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The package document claims `EPUB Accessibility 1.1 - WCAG 2.1 Level AA`, and no `a11y:certifiedBy` names who evaluated the book. Everything else is the EPUB 3 template, which raises no finding.

The claim is test data. It says nothing about whether this book conforms.

Expected result: valid as an EPUB. For accessibility, A11Y-007 expected. The metadata must name the party that evaluated the publication, so an accessibility check reports that the name is missing. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The package document claims `EPUB Accessibility 1.1 - WCAG 2.1 Level AA`, and no `a11y:certifiedBy` names who evaluated the book. Does an accessibility check report it?

## Clause

EPUB Accessibility 1.1, [`sec-evaluator-name`](https://www.w3.org/TR/epub-a11y-11/#sec-evaluator-name):

> The package document metadata MUST include an a11y:certifiedBy property that specifies the name of the party that evaluated the EPUB publication.

EPUB Accessibility 1.1, [`sec-conf-reporting-pub`](https://www.w3.org/TR/epub-a11y-11/#sec-conf-reporting-pub):

> To indicate conformance to the accessibility requirements of this specification, an EPUB publication [epub-3] MUST specify in its metadata section a conformsTo property [dcterms] whose value, after whitespace normalization [xml], exactly matches (i.e., both in case and spacing) the following pattern:

> EPUB Accessibility A11Y-VER - WCAG WCAG-VER Level WCAG-LVL

EPUB 3.3, [`sec-epub-conf`](https://www.w3.org/TR/epub-33/#sec-epub-conf):

> SHOULD conform to the accessibility requirements defined in [epub-a11y-11].

## Expected result

**EPUB: valid. Accessibility: A11Y-007 expected.** The metadata must name the party that evaluated the publication, so an accessibility check reports that the name is missing. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

The claim is test data. It says nothing about whether this book conforms. The clause does not say that it applies only when there is a claim. It stands in the section about reporting conformance, and we read it so: with no claim there is no evaluation to sign. The other sets, which make no claim, expect no finding here.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i certified-by-missing.epub -u --advisory` | no findings; VALID | `certified-by-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck certified-by-missing.epub -u` | no findings; VALID | `certified-by-missing.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i certified-by-missing.epub -u --advisory --accessibility` | A11Y-007 | `certified-by-missing.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `<meta property="dcterms:conformsTo">EPUB Accessibility 1.1 - WCAG 2.1 Level AA</meta>` is added to `metadata`, and no `a11y:certifiedBy`.

## History

- 2026-12-31: First version.
