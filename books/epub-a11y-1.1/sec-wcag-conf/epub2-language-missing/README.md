# An EPUB 2 content document that does not state its language

- Book: `epub2-language-missing.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/epub2-language-missing/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-103
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1186](https://github.com/veripublica/epub-test-books/issues/1186)
- Other clauses: WCAG 2.1 `language-of-page`, EPUB Accessibility 1.1 `sec-application`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In an EPUB 2 book, `content.xhtml` has text and no `xml:lang` on any element. Everything else is the EPUB 2 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, A11Y-103 expected. EPUB Accessibility 1.1 applies to a publication of any version. Nothing in the document states its language, so an accessibility check reports it. The book is still a valid EPUB 2 publication: EPUB 2.0.1 does not mention EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

In an EPUB 2 book, `content.xhtml` has text and no `xml:lang` on any element. Does an accessibility check report it?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`language-of-page`](https://www.w3.org/TR/WCAG21/#language-of-page):

> The default human language of each web page can be programmatically determined.

EPUB Accessibility 1.1, [`sec-application`](https://www.w3.org/TR/epub-a11y-11/#sec-application):

> This specification is applicable to any EPUB publication, even if the content conforms to an older version of EPUB that does not refer to this specification (e.g., EPUB 2 [opf-201]).

## Expected result

**EPUB: valid. Accessibility: A11Y-103 expected.** EPUB Accessibility 1.1 applies to a publication of any version. Nothing in the document states its language, so an accessibility check reports it. The book is still a valid EPUB 2 publication: EPUB 2.0.1 does not mention EPUB Accessibility.

`language-missing` is the same set for EPUB 3.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i epub2-language-missing.epub -u --advisory` | no findings; VALID | `epub2-language-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck epub2-language-missing.epub -u` | no findings; VALID | `epub2-language-missing.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i epub2-language-missing.epub -u --advisory --accessibility` | A11Y-103 | `epub2-language-missing.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `content.xhtml`, `xml:lang="en"` is taken off the `html` element.

## History

- 2026-12-31: First version.
