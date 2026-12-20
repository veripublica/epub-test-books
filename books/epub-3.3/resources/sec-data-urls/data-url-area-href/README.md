# A data URL in an image map's `area`

- Book: `data-url-area-href.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-data-urls/data-url-area-href/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #985
- Issue: [#985](https://github.com/veripublica/epub-test-books/issues/985)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml shows a small gray image with an image map. The map's one area has shape="default", and its href is a data URL holding a JPEG. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Data URLs are not allowed on area elements outside an iframe.

## Question

In `content.xhtml`, an image map's `area` has an `href` with a data URL holding a JPEG. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-data-urls`](https://www.w3.org/TR/epub-33/#sec-data-urls):

> EPUB creators MUST NOT use data URLs in the following scenarios where they can result in a top-level content document or top-level browsing context [html]:

> in the href attribute on [html] area elements, except when inside an iframe element;

## Expected result

Invalid. The `area` is not inside an `iframe`. The data URL holds a JPEG, a core media type, so the section's other requirement is met and the `area` is the only defect. The other `sec-data-urls` sets cover `a`, `img`, `item` and `link`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i data-url-area-href.epub -u --advisory` | ERROR RSC-029, ERROR RSC-010; INVALID | `data-url-area-href.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck data-url-area-href.epub -u` | ERROR RSC-029, ERROR RSC-010; INVALID | `data-url-area-href.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

RSC-010 follows from the same link: a data URL is never a content document, so the link's target is not one. `data-url-a-href` shows the same pairing with RSC-011.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The image map of `area-shape-default`, with the `area`'s `href` changed to the data URL of `data-url-img-core` (a generated gray JPEG, `gray_jpeg_url()` in `scripts/lib/resourcevariants.py`) and its `alt` to `The gray square on its own`.

## History

- 2026-12-19: First version.
