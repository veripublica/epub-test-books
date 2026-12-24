# An `embed` with an attribute HTML does not name (valid)

- Book: `embed-plugin-attribute.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/embed-plugin-attribute/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#868](https://github.com/veripublica/epub-test-books/issues/868)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an embed has quality="high". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. HTML allows attributes on embed beyond its own, since they are for the plugin.

## Question

In `content.xhtml`, an `embed` has `quality="high"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-embed-element`](https://html.spec.whatwg.org/multipage/iframe-embed-object.html#the-embed-element) (4.8.6 The embed element; checked 2026-12-03):

> Any other attribute that has no namespace (see prose).

## Expected result

Valid. HTML allows attributes on `embed` beyond its own, since they are for the plugin.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i embed-plugin-attribute.epub -u --advisory` | USAGE HTM_055; VALID | `embed-plugin-attribute.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck embed-plugin-attribute.epub -u` | USAGE HTM_055; VALID | `embed-plugin-attribute.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

USAGE HTM_055 from both tools says that EPUB 3.3 discourages `embed`. It is a remark and does not change the verdict.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<embed src="image.jpg" type="image/jpeg" width="8" height="8" quality="high"/>`. `image.jpg` is a generated 8×8 gray JPEG in the manifest. The accessibility metadata says the book has an image without a text alternative, and does not list `alternativeText` among its features.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
- 2026-12-19: The accessibility metadata no longer lists `alternativeText`, and the summary says the image has no text alternative; the book has none (#989, reported by paskal).
