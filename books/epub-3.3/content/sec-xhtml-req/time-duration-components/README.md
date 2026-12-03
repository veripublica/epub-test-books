# A `time` with a duration such as `4h 18m 3s` (valid)

- Book: `time-duration-components.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/time-duration-components/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#824](https://github.com/veripublica/epub-test-books/issues/824)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a time has datetime="4h 18m 3s". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. A valid duration string may be a list of components, each a number and a letter.

## Question

In `content.xhtml`, a `time` has `datetime="4h 18m 3s"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-time-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-time-element) (4.5.14 The time element; checked 2026-12-03):

> The datetime value of a time element must match one of the following syntaxes.

HTML Living Standard, [`durations`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#durations) (2.3.5.9 Durations; checked 2026-12-03):

> One or more duration time components, each with a different duration time component scale, in any order; the sum of the represented seconds being equal to the number of seconds in t.

## Expected result

Valid. A valid duration string may be a list of components, each a number and a letter.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i time-duration-components.epub -u --advisory` | no findings; VALID | `time-duration-components.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck time-duration-components.epub -u` | ERROR RSC-005; INVALID | `time-duration-components.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p>It took <time datetime="4h 18m 3s">a little over four hours</time>.</p>`.

## History

- 2026-12-03: First version.
