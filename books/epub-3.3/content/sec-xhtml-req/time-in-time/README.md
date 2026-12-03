# A `time` inside a `time` with `datetime` (valid)

- Book: `time-in-time.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/time-in-time/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#871](https://github.com/veripublica/epub-test-books/issues/871)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a time with datetime holds another time. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. With datetime, the content model is phrasing content, and time is phrasing content.

## Question

In `content.xhtml`, a `time` with `datetime` holds another `time`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-time-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-time-element) (4.5.14 The time element; checked 2026-12-03):

> If the element has a datetime attribute: Phrasing content.

## Expected result

Valid. With `datetime`, the content model is phrasing content, and `time` is phrasing content.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i time-in-time.epub -u --advisory` | no findings; VALID | `time-in-time.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck time-in-time.epub -u` | no findings; VALID | `time-in-time.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><time datetime="2026-12">December <time>2026</time></time></p>`.

## History

- 2026-12-03: First version.
