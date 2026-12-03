# A `time` whose text is not a time

- Book: `time-text-not-time.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/time-text-not-time/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#838](https://github.com/veripublica/epub-test-books/issues/838)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a time has no datetime, and its text is January. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Without datetime, the text is the datetime value, and January matches none of the syntaxes.

## Question

In `content.xhtml`, a `time` has no `datetime`, and its text is `January`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-time-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-time-element) (4.5.14 The time element; checked 2026-12-03):

> The datetime value of a time element must match one of the following syntaxes.

HTML Living Standard, [`the-time-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-time-element) (4.5.14 The time element; checked 2026-12-03):

> Otherwise: Text, but must match requirements described in prose below.

## Expected result

Invalid. Without `datetime`, the text is the datetime value, and `January` matches none of the syntaxes.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i time-text-not-time.epub -u --advisory` | ERROR RSC-005; INVALID | `time-text-not-time.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck time-text-not-time.epub -u` | no findings; VALID | `time-text-not-time.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p>It was in <time>January</time>.</p>`.

## History

- 2026-12-03: First version.
