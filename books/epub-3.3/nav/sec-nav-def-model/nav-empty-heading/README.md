# An empty heading in the `toc` nav (valid)

- Book: `nav-empty-heading.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/nav/sec-nav-def-model/nav-empty-heading/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1208](https://github.com/veripublica/epub-test-books/issues/1208)
- Other clauses: HTML Living Standard `palpable-content`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The h1 of the toc nav is empty. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The nav may have one heading or none, and the clause asks for text only in the a and span elements. HTML says that an element should have some content and that this is not a hard requirement, so a warning would fit.

## Question

The `h1` of the `toc` nav is empty. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-nav-def-model`](https://www.w3.org/TR/epub-33/#sec-nav-def-model):

> h1-h6 [0 or 1]

> The child a or span element MUST provide a non-zero-length text label after concatenation of all child content and application of whitespace normalization rules.

HTML Living Standard, [`palpable-content`](https://html.spec.whatwg.org/multipage/dom.html#palpable-content) (checked 2027-01-01):

> This requirement is not a hard requirement, however, as there are many cases where an element can be empty legitimately

## Expected result

Valid. The nav may have one heading or none, and the clause asks for text only in the `a` and `span` elements. HTML says that an element should have some content and that this is not a hard requirement, so a warning would fit.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i nav-empty-heading.epub -u --advisory` | ERROR RSC-005; INVALID | `nav-empty-heading.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck nav-empty-heading.epub -u` | ERROR RSC-005; INVALID | `nav-empty-heading.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `OEBPS/nav.xhtml`, `<h1>Contents</h1>` is changed to `<h1></h1>`.

## History

- 2027-01-01: First version.
