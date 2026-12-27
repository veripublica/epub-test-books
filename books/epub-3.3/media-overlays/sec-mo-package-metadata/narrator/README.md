# A `media:narrator` (valid)

- Book: `narrator.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/media-overlays/sec-mo-package-metadata/narrator/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, to start the media overlays section
- Issue: [#475](https://github.com/veripublica/epub-test-books/issues/475)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with one media overlay: content.smil pairs the paragraph p1 of content.xhtml with audio.mp3, three seconds of silent MP3, from 0:00:00 to 0:00:03. content.xhtml's manifest item has media-overlay="mo", and the package gives the overlay's duration and the total, both 0:00:03. In this set: The package also has \<meta property="media:narrator">A. Reader\</meta>.

Expected result: Valid. Narrator information may be given.

## Question

The package also has `<meta property="media:narrator">A. Reader</meta>`. Does a validator accept the book?

## Clause

EPUB 3.3, [`sec-mo-package-metadata`](https://www.w3.org/TR/epub-33/#sec-mo-package-metadata):

> EPUB creators MAY also specify narrator information in the package document, as well as author-defined CSS class names to apply to the currently playing EPUB content document element.

## Expected result

Valid. Narrator information may be given.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i narrator.epub -u --advisory` | no findings; VALID | `narrator.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck narrator.epub -u` | no findings; VALID | `narrator.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The book is the EPUB 3 template with one media overlay: `content.smil` pairs the paragraph `p1` of `content.xhtml` with `audio.mp3`, three seconds of silent MP3, from 0:00:00 to 0:00:03. `content.xhtml`'s manifest item has `media-overlay="mo"`, and the package gives the overlay's duration and the total, both `0:00:03`. `audio.mp3` comes from `silent_mp3()` in `scripts/lib/minimedia.py`. Then: The package also has `<meta property="media:narrator">A. Reader</meta>`.

## History

- 2026-11-12: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
