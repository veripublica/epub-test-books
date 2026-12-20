# No `media:duration` for the overlay

- Book: `duration-item-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/media-overlays/sec-mo-package-metadata/duration-item-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: the maintainer, to start the media overlays section
- Issue: [#470](https://github.com/veripublica/epub-test-books/issues/470)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with one media overlay: content.smil pairs the paragraph p1 of content.xhtml with audio.mp3, three seconds of silent MP3, from 0:00:00 to 0:00:03. content.xhtml's manifest item has media-overlay="mo", and the package gives the overlay's duration and the total, both 0:00:03. In this set: The package has the total media:duration but none that refines #mo.

Expected result: Invalid. The duration of each media overlay document is required.

## Question

The package has the total `media:duration` but none that refines `#mo`. Does a validator reject the book?

## Clause

EPUB 3.3, [`sec-mo-package-metadata`](https://www.w3.org/TR/epub-33/#sec-mo-package-metadata):

> EPUB creators MUST specify the duration of the entire EPUB publication in the package document using a meta element with the duration property. In addition, EPUB creators MUST provide the duration of each media overlay document. EPUB creators MUST use the refines attribute to associate each duration declaration to the corresponding manifest item.

## Expected result

Invalid. The duration of each media overlay document is required.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i duration-item-missing.epub -u --advisory` | ERROR RSC-005; INVALID | `duration-item-missing.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck duration-item-missing.epub -u` | ERROR RSC-005, WARNING MED_016; INVALID | `duration-item-missing.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report different messages but reach the same verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The book is the EPUB 3 template with one media overlay: `content.smil` pairs the paragraph `p1` of `content.xhtml` with `audio.mp3`, three seconds of silent MP3, from 0:00:00 to 0:00:03. `content.xhtml`'s manifest item has `media-overlay="mo"`, and the package gives the overlay's duration and the total, both `0:00:03`. `audio.mp3` comes from `silent_mp3()` in `scripts/lib/minimedia.py`. Then: The package has the total `media:duration` but none that refines `#mo`.

## History

- 2026-11-12: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
