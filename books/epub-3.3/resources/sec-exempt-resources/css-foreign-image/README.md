# A foreign image used from CSS, with no fallback (invalid)

- Book: `css-foreign-image.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-exempt-resources/css-foreign-image/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, from its reading of EPUB 3.3 `sec-foreign-resources` and `sec-exempt-resources`
- Issue: [#722](https://github.com/veripublica/epub-test-books/issues/722)
- Other clauses: EPUB 3.4 `sec-exempt-resources` (the twin set `epub-3.4/resources/sec-exempt-resources/css-foreign-image`)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml links style.css, which holds p { background-image: url(image.bmp); }. image.bmp is a small gray BMP, image/bmp, a foreign resource, and it has no fallback. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. EPUB 3.3 requires a fallback for every foreign resource, and none of its exemptions covers an image that a style sheet displays in a content document.

## Question

`style.css` sets `background-image: url(image.bmp)`, and `image.bmp` is a foreign resource with no fallback. Does a validator reject the book?

## Clause

EPUB 3.3, [`sec-foreign-resources`](https://www.w3.org/TR/epub-33/#sec-foreign-resources) (3.3 Foreign resources):

> EPUB creators MUST provide fallbacks for foreign resources, where fallbacks take one of the following forms:

EPUB 3.3, [`sec-exempt-resources`](https://www.w3.org/TR/epub-33/#sec-exempt-resources) (3.4 Exempt resources):

> Linked resources
>
> Any resource referenced from the [html] link element that is not already a core media type resource (e.g., CSS style sheets) is an exempt resource.

> In addition to the content-specific exemptions, a resource is classified as an exempt resource if:

> - it is not referenced from a spine itemref element (i.e., used as a foreign content document); and

> - it is not embedded directly in EPUB content documents (e.g., via [html] embedded content and [svg] image and foreignObject elements).

> This exemption allows EPUB creators to include resources in the EPUB container that are not for use by EPUB reading systems.

## Expected result

Invalid. `image/bmp` is not a core media type, so `image.bmp` is a foreign resource, and EPUB 3.3 says fallbacks MUST be provided for it. No exemption applies:

- The font exemption covers font resources only.
- The linked-resources exemption covers what the `link` element references. That is `style.css`, not the image the style sheet references.
- The general exemption needs a resource that is not embedded directly in a content document. Its list of ways to embed is introduced by "e.g.", so it gives examples and does not limit the case. A background image is displayed in the content document, and the exemption is for resources "not for use by EPUB reading systems".

EPUB 3.4 states this case directly, in section 3.4 ([`sec-exempt-resources`](https://www.w3.org/TR/epub-34/#sec-exempt-resources)): "A foreign image resource referenced from a url function [css-values] in a CSS style sheet is an example of a resource not exempted by this rule as it would result in the non-core media type format being displayed." The twin set `epub-3.4/resources/sec-exempt-resources/css-foreign-image` holds the same book under EPUB 3.4.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i css-foreign-image.epub -u --advisory` | ERROR RSC-032; INVALID | `css-foreign-image.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-foreign-image.epub -u` | ERROR RSC-032; INVALID | `css-foreign-image.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages. epubcheck says "Validating using EPUB version 3.4 rules.", as it does for every EPUB 3 book.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with `<link rel="stylesheet" href="style.css"/>` in the head of `content.xhtml`, `OEBPS/style.css` (`text/css`) holding `p { background-image: url(image.bmp); }`, and `OEBPS/image.bmp` (`image/bmp`), a small gray BMP from `scripts/lib/minimedia.py`, with no fallback. The book differs from its EPUB 3.4 twin only in its package metadata and the in-book explanation.

## History

- 2026-11-30: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
