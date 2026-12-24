# A `link` with `rel="apple-touch-icon"` and `sizes` (valid)

- Book: `link-apple-touch-icon.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-apple-touch-icon/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#827](https://github.com/veripublica/epub-test-books/issues/827)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has rel="apple-touch-icon" and sizes="8x8". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The sentence on sizes names this keyword.

## Question

In `content.xhtml`, a `link` has `rel="apple-touch-icon"` and `sizes="8x8"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-link-element`](https://html.spec.whatwg.org/multipage/semantics.html#the-link-element) (4.2.4 The link element; checked 2026-12-03):

> The attribute must only be specified on link elements that have a rel attribute that specifies the icon keyword or the apple-touch-icon keyword.

## Expected result

Valid. The sentence on `sizes` names this keyword.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i link-apple-touch-icon.epub -u --advisory` | USAGE OPF-097; VALID | `link-apple-touch-icon.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-apple-touch-icon.epub -u` | ERROR RSC-005, USAGE OPF-097; INVALID | `link-apple-touch-icon.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** No upstream issue.

USAGE OPF-097 from both tools says that no content document refers to the image. They do not count an icon link as a reference. It is a remark and does not change the verdict.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

The `head` of `content.xhtml` holds `<link rel="apple-touch-icon" sizes="8x8" href="image.jpg"/>`. `image.jpg` is a generated 8×8 gray JPEG in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
