# An empty heading in the navigation document, outside every `nav` (valid)

- Book: `empty-heading-outside-nav.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/nav/sec-nav-intro/empty-heading-outside-nav/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1209](https://github.com/veripublica/epub-test-books/issues/1209)
- Other clauses: HTML Living Standard `palpable-content`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The navigation document has an empty h2 after its nav. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Outside the nav elements the navigation document is an ordinary XHTML content document, and HTML does not require a heading to have text. The first section quoted is not normative; there is no rule elsewhere that says otherwise. A warning would fit.

## Question

The navigation document has an empty `h2` after its `nav`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-nav-intro`](https://www.w3.org/TR/epub-33/#sec-nav-intro):

> There are no restrictions on the structure or content of the EPUB navigation document outside of the specialized navigation elements (i.e., EPUB creators can mark the rest of the document up like any other XHTML content document).

HTML Living Standard, [`palpable-content`](https://html.spec.whatwg.org/multipage/dom.html#palpable-content) (checked 2027-01-01):

> This requirement is not a hard requirement, however, as there are many cases where an element can be empty legitimately

## Expected result

Valid. Outside the `nav` elements the navigation document is an ordinary XHTML content document, and HTML does not require a heading to have text. The first section quoted is not normative; there is no rule elsewhere that says otherwise. A warning would fit.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i empty-heading-outside-nav.epub -u --advisory` | ERROR RSC-005; INVALID | `empty-heading-outside-nav.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck empty-heading-outside-nav.epub -u` | ERROR RSC-005; INVALID | `empty-heading-outside-nav.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `OEBPS/nav.xhtml`, `<h2></h2>` and a paragraph are added after the `nav`.

## History

- 2027-01-01: First version.
