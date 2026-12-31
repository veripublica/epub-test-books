# A `time` with `itemprop` and no `datetime` (valid)

- Book: `microdata-time-no-datetime.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-rdfa/microdata-time-no-datetime/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1241](https://github.com/veripublica/epub-test-books/issues/1241)
- Other clauses: EPUB 3.3 `sec-xhtml-req`, HTML Living Standard `values`, HTML Living Standard `the-time-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a time with itemprop has no datetime, and its text is a year. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The property takes its value from the text when there is no datetime, and the text 2020 is a year, which a time may hold.

## Question

In `content.xhtml`, a `time` with `itemprop` has no `datetime`, and its text is a year. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-rdfa`](https://www.w3.org/TR/epub-33/#sec-xhtml-rdfa):

> EPUB creators can also specify microdata attributes [html] and linked data [json-ld11] in XHTML content documents as both are natively supported.

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`values`](https://html.spec.whatwg.org/multipage/microdata.html#values) (checked 2027-01-01):

> The value is the element's datetime value.

HTML Living Standard, [`the-time-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-time-element) (checked 2027-01-01):

> The datetime value of a time element is the value of the element's datetime content attribute, if it has one, otherwise the child text content of the time element.

## Expected result

Valid. The property takes its value from the text when there is no `datetime`, and the text `2020` is a year, which a `time` may hold.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i microdata-time-no-datetime.epub -u --advisory` | ERROR RSC-005; INVALID | `microdata-time-no-datetime.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck microdata-time-no-datetime.epub -u` | no findings; VALID | `microdata-time-no-datetime.epubcheck-5.4.0.txt` |

epubcheck agrees with the expected result. epubveri does not: it reports ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p itemscope="">Printed in <time itemprop="printed">2020</time>.</p>`.

## History

- 2027-01-01: First version.
