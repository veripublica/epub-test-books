# A media overlay with an empty `body`

- Book: `body-empty.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/media-overlays/sec-smil-body-elem/body-empty/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: the maintainer, to start the media overlays section
- Issue: [#440](https://github.com/veripublica/epub-test-books/issues/440)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with one media overlay: content.smil pairs the paragraph p1 of content.xhtml with audio.mp3, three seconds of silent MP3, from 0:00:00 to 0:00:03. content.xhtml's manifest item has media-overlay="mo", and the package gives the overlay's duration and the total, both 0:00:03. In this set: In content.smil, body is empty, and its epub:textref names content.xhtml, so the overlay still refers to the content document. With no clip referenced, the overlay's duration and the total are both 0:00:00.

Expected result: Invalid. body must hold at least one par or seq.

## Question

In `content.smil`, `body` is empty. Does a validator reject the book?

## Clause

EPUB 3.3, [`sec-smil-body-elem`](https://www.w3.org/TR/epub-33/#sec-smil-body-elem):

> In any order: seq [0 or more] par [0 or more] MUST include at least one par or seq.

## Expected result

Invalid. `body` must hold at least one `par` or `seq`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i body-empty.epub -u --advisory` | ERROR RSC-005, USAGE OPF-097; INVALID | `body-empty.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck body-empty.epub -u` | ERROR RSC-005, USAGE OPF-097; INVALID | `body-empty.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages: RSC-005 is an empty `body`.

Every epubveri finding here is in its default output, except USAGE OPF-097, which needs `-u`. None is an `--advisory` finding.

epubveri 0.59.0 accepted this book. Until 2026-12-19 its only error here was MED_013, which came from how the book was built, not from the defect (#975). 0.60.0 is the first release with the fix.

## Build

The book is the EPUB 3 template with one media overlay: `content.smil` pairs the paragraph `p1` of `content.xhtml` with `audio.mp3`, three seconds of silent MP3, from 0:00:00 to 0:00:03. `content.xhtml`'s manifest item has `media-overlay="mo"`, and the package gives the overlay's duration and the total, both `0:00:03`. `audio.mp3` comes from `silent_mp3()` in `scripts/lib/minimedia.py`. Then: In `content.smil`, `body` is empty, and it has `epub:textref="content.xhtml"`, so the overlay still refers to the content document. With no clip referenced, the overlay's duration and the total are both `0:00:00`.

## History

- 2026-11-12: First version.
- 2026-12-19: `body` has `epub:textref="content.xhtml"`. Without a reference to `content.xhtml` the book also showed a second defect, a content document whose overlay does not refer to it (MED_013) (#975). The expected result is unchanged.
- 2026-12-19: epubveri marked missed: with MED_013 built out, it reports nothing (#975).
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
- 2026-12-19: The declared durations are 0:00:00, the length the overlay plays; the book had declared 0:00:03 (#990, reported by paskal). The expected result is unchanged.
