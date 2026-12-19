# A `link` with `rel="icon"` in the body

- Book: `link-icon-in-body.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-icon-in-body/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#880](https://github.com/veripublica/epub-test-books/issues/880)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link with rel="icon" stands in the body. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. icon is not a body-ok keyword, so this link belongs in the head.

## Question

In `content.xhtml`, a `link` with `rel="icon"` stands in the `body`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-link-element`](https://html.spec.whatwg.org/multipage/semantics.html#the-link-element) (4.2.4 The link element; checked 2026-12-03):

> If a link element has an itemprop attribute, or has a rel attribute that contains only keywords that are body-ok, then the element is said to be allowed in the body.

HTML Living Standard, [`linkTypes`](https://html.spec.whatwg.org/multipage/links.html#linkTypes) (4.6.8 Link types; checked 2026-12-03):

> The body-ok keywords are dns-prefetch, modulepreload, pingback, preconnect, prefetch, preload, and stylesheet.

## Expected result

Invalid. `icon` is not a body-ok keyword, so this `link` belongs in the `head`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i link-icon-in-body.epub -u --advisory` | ERROR RSC-005, USAGE OPF-097; INVALID | `link-icon-in-body.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-icon-in-body.epub -u` | USAGE OPF-097; VALID | `link-icon-in-body.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports no error.

- **epubcheck: missed.** No upstream issue.

USAGE OPF-097 says that no content document refers to the image. The tools do not count an icon link as a reference. It is a remark on the same link, not a second defect.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

The `section` in `content.xhtml` holds `<link rel="icon" href="image.jpg"/>`. `image.jpg` is a generated 8×8 gray JPEG in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
