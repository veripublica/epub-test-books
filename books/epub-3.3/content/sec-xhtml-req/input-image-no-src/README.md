# An image `input` without `src`

- Book: `input-image-no-src.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-image-no-src/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#786](https://github.com/veripublica/epub-test-books/issues/786)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type image has alt and no src. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. src is required.

## Question

In `content.xhtml`, an `input` of type `image` has `alt` and no `src`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`image-button-state-(type=image)`](https://html.spec.whatwg.org/multipage/input.html#image-button-state-%28type=image%29) (4.10.5.1.19 Image Button state (type=image); checked 2026-12-03):

> The src attribute must be present, and must contain a valid non-empty URL potentially surrounded by spaces referencing a non-interactive, optionally animated, image resource that is neither paged nor scripted.

## Expected result

Invalid. `src` is required.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i input-image-no-src.epub -u --advisory` | ERROR RSC-005; INVALID | `input-image-no-src.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-image-no-src.epub -u` | no findings; VALID | `input-image-no-src.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="image" alt="Send"/></p>`.

## History

- 2026-12-03: First version.
