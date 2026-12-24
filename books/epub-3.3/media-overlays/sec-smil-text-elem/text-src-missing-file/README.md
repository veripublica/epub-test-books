# A `text` src to a file that does not exist

- Book: `text-src-missing-file.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/media-overlays/sec-smil-text-elem/text-src-missing-file/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: the maintainer, to start the media overlays section
- Issue: [#448](https://github.com/veripublica/epub-test-books/issues/448)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with one media overlay: content.smil pairs the paragraph p1 of content.xhtml with audio.mp3, three seconds of silent MP3, from 0:00:00 to 0:00:03. content.xhtml's manifest item has media-overlay="mo", and the package gives the overlay's duration and the total, both 0:00:03. In this set: In content.smil, text has src="missing.xhtml#p1". body has epub:textref="content.xhtml", so the overlay still refers to the content document.

Expected result: Invalid. No file missing.xhtml exists in the container.

## Question

In `content.smil`, `text` has `src="missing.xhtml#p1"`. Does a validator reject the book?

## Clause

EPUB 3.3, [`sec-smil-text-elem`](https://www.w3.org/TR/epub-33/#sec-smil-text-elem):

> Refers to the associated EPUB content document and, optionally, identifies a specific part of it. The value MUST be a path-relative-scheme-less-URL string, optionally followed by U+0023 (#) and a URL-fragment string.

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

## Expected result

Invalid. No file `missing.xhtml` exists in the container.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i text-src-missing-file.epub -u --advisory` | ERROR RSC-007; INVALID | `text-src-missing-file.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck text-src-missing-file.epub -u` | ERROR RSC-007; INVALID | `text-src-missing-file.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message, RSC-007 for the missing file. Until 2026-12-20 both also gave MED_013, which came from how the book was built, not from the defect (#1044).

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The book is the EPUB 3 template with one media overlay: `content.smil` pairs the paragraph `p1` of `content.xhtml` with `audio.mp3`, three seconds of silent MP3, from 0:00:00 to 0:00:03. `content.xhtml`'s manifest item has `media-overlay="mo"`, and the package gives the overlay's duration and the total, both `0:00:03`. `audio.mp3` comes from `silent_mp3()` in `scripts/lib/minimedia.py`. Then: In `content.smil`, `text` has `src="missing.xhtml#p1"`, and `body` has `epub:textref="content.xhtml"`, so the overlay still refers to the content document.

## History

- 2026-11-12: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
- 2026-12-20: `body` has `epub:textref="content.xhtml"`. Without a reference to `content.xhtml` the book also showed a second defect, a content document whose overlay does not refer to it (MED_013), as `body-empty` and `par-no-text` did before #975 (#1044, reported by paskal). The expected result is unchanged.
