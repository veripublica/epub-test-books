# `accessMode` only about one content document

- Book: `access-mode-refines-item.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-package/access-mode-refines-item/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-001
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1176](https://github.com/veripublica/epub-test-books/issues/1176)
- Other clauses: EPUB 3.3 `attrdef-refines`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The only `schema:accessMode` has `refines="#content"`, so it describes one content document and not the publication. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, A11Y-001 expected. The metadata must give the access mode of the publication. This one speaks of one document, so an accessibility check reports the property as missing. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The only `schema:accessMode` has `refines="#content"`, so it describes one content document and not the publication. Does an accessibility check report that the publication has none?

## Clause

EPUB Accessibility 1.1, [`sec-disc-package`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-package):

> EPUB publications MUST include the following accessibility metadata:

> accessMode — a human sensory perceptual system or cognitive faculty necessary to process or perceive the content (e.g., textual, visual, auditory, tactile).

EPUB 3.3, [`attrdef-refines`](https://www.w3.org/TR/epub-33/#attrdef-refines):

> Establishes an association between the current expression and the element or resource identified by its value.

> When omitted, the element defines a primary expression.

## Expected result

**EPUB: valid. Accessibility: A11Y-001 expected.** The metadata must give the access mode of the publication. This one speaks of one document, so an accessibility check reports the property as missing. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

The clause does not mention `refines`. We read it so, because EPUB 3.3 says that `refines` ties the expression to the resource it names.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i access-mode-refines-item.epub -u --advisory` | no findings; VALID | `access-mode-refines-item.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck access-mode-refines-item.epub -u` | no findings; VALID | `access-mode-refines-item.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i access-mode-refines-item.epub -u --advisory --accessibility` | A11Y-001 | `access-mode-refines-item.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, `refines="#content"` is added to the template's `schema:accessMode`.

## History

- 2026-12-31: First version.
