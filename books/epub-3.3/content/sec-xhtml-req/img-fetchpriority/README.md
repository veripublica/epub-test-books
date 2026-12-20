# An `img` with `fetchpriority` (valid)

- Book: `img-fetchpriority.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/img-fetchpriority/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#821](https://github.com/veripublica/epub-test-books/issues/821)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has fetchpriority="low". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. low is a keyword of fetchpriority.

## Question

In `content.xhtml`, an `img` has `fetchpriority="low"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-img-element`](https://html.spec.whatwg.org/multipage/embedded-content.html#the-img-element) (4.8.3 The img element; checked 2026-12-03):

> The fetchpriority attribute is a fetch priority attribute. Its purpose is to set the priority used when fetching the image.

HTML Living Standard, [`fetch-priority-attributes`](https://html.spec.whatwg.org/multipage/urls-and-fetching.html#fetch-priority-attributes) (2.5.9 Fetch priority attributes; checked 2026-12-03):

> A fetch priority attribute is an enumerated attribute with the following keywords and states:

## Expected result

Valid. `low` is a keyword of `fetchpriority`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i img-fetchpriority.epub -u --advisory` | no findings; VALID | `img-fetchpriority.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck img-fetchpriority.epub -u` | no findings; VALID | `img-fetchpriority.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` shows a generated gray JPEG, `<img src="image.jpg" alt="A small gray square." fetchpriority="low"/>`.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
