# A `title` that holds only spaces

- Book: `title-spaces.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/title-spaces/build.py`
- Origin: built here
- Expected: invalid
- Accessibility: A11Y-102
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1195](https://github.com/veripublica/epub-test-books/issues/1195)
- Other clauses: WCAG 2.1 `page-titled`, WCAG 2.1 Techniques `H25`, EPUB 3.3 `sec-xhtml-req`, HTML Living Standard `the-title-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The `title` element of `content.xhtml` holds three spaces and nothing else. Everything else is the EPUB 3 template, which raises no finding.

Expected result: invalid as an EPUB. For accessibility, A11Y-102 expected. Spaces do not describe a topic, so an accessibility check reports the document. The book is also an invalid EPUB, because HTML requires text in `title`.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The `title` element of `content.xhtml` holds three spaces and nothing else. Does an accessibility check report that the document has no title?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`page-titled`](https://www.w3.org/TR/WCAG21/#page-titled):

> Web pages have titles that describe topic or purpose.

WCAG 2.1 Techniques, [H25](https://www.w3.org/WAI/WCAG21/Techniques/html/H25):

> Examine the source code of the HTML document and check that a non-empty title element appears in the head section.

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-title-element`](https://html.spec.whatwg.org/multipage/semantics.html#the-title-element) (checked 2026-12-31):

> Text that is not inter-element whitespace.

## Expected result

**EPUB: invalid. Accessibility: A11Y-102 expected.** Spaces do not describe a topic, so an accessibility check reports the document. The book is also an invalid EPUB, because HTML requires text in `title`.

A check that looks only for an empty string would miss this one.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i title-spaces.epub -u --advisory` | ERROR RSC-005; INVALID | `title-spaces.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck title-spaces.epub -u` | ERROR RSC-005; INVALID | `title-spaces.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i title-spaces.epub -u --advisory --accessibility` | A11Y-102 | `title-spaces.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report. Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, `<title>Content</title>` becomes `<title>   </title>`.

## History

- 2026-12-31: First version.
