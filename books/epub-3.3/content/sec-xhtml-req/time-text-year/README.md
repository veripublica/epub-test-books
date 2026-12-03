# A `time` whose text is a year (valid)

- Book: `time-text-year.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/time-text-year/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#839](https://github.com/veripublica/epub-test-books/issues/839)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a time has no datetime, and its text is 2026. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Four digits are one of the syntaxes, a year. This is the valid twin of time-text-not-time.

## Question

In `content.xhtml`, a `time` has no `datetime`, and its text is `2026`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-time-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-time-element) (4.5.14 The time element; checked 2026-12-03):

> The datetime value of a time element must match one of the following syntaxes.

HTML Living Standard, [`the-time-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-time-element) (4.5.14 The time element; checked 2026-12-03):

> Otherwise: Text, but must match requirements described in prose below.

## Expected result

Valid. Four digits are one of the syntaxes, a year. This is the valid twin of `time-text-not-time`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i time-text-year.epub -u --advisory` | no findings; VALID | `time-text-year.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck time-text-year.epub -u` | no findings; VALID | `time-text-year.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p>It was in <time>2026</time>.</p>`.

## History

- 2026-12-03: First version.
