# A `par` with `audio` and no `text`

- Book: `par-no-text.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/media-overlays/sec-smil-par-elem/par-no-text/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed
- Asked for by: the maintainer, to start the media overlays section
- Issue: [#444](https://github.com/veripublica/epub-test-books/issues/444)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with one media overlay: content.smil pairs the paragraph p1 of content.xhtml with audio.mp3, three seconds of silent MP3, from 0:00:00 to 0:00:03. content.xhtml's manifest item has media-overlay="mo", and the package gives the overlay's duration and the total, both 0:00:03. In this set: In content.smil, the par holds only the audio element. A second par holds only a text element pointing to p1, so the overlay still refers to the content document.

Expected result: Invalid. par must hold exactly one text.

## Question

In `content.smil`, the `par` holds only the `audio` element. Does a validator reject the book?

## Clause

EPUB 3.3, [`sec-smil-par-elem`](https://www.w3.org/TR/epub-33/#sec-smil-par-elem):

> Content Model: In any order: text [exactly 1] audio [0 or 1]

## Expected result

Invalid. `par` must hold exactly one `text`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i par-no-text.epub -u --advisory` | no findings; VALID | `par-no-text.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck par-no-text.epub -u` | ERROR RSC-005; INVALID | `par-no-text.epubcheck-5.4.0.txt` |

epubcheck agrees with the expected result: RSC-005 is a `par` with no `text`. epubveri does not: it accepts the book.

- **epubveri: missed.** epubveri does not check this part of the SMIL content model. Until 2026-12-19 its only error here was MED_013, which came from how the book was built, not from the defect (#975).

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The book is the EPUB 3 template with one media overlay: `content.smil` pairs the paragraph `p1` of `content.xhtml` with `audio.mp3`, three seconds of silent MP3, from 0:00:00 to 0:00:03. `content.xhtml`'s manifest item has `media-overlay="mo"`, and the package gives the overlay's duration and the total, both `0:00:03`. `audio.mp3` comes from `silent_mp3()` in `scripts/lib/minimedia.py`. Then: In `content.smil`, the `par` holds only the `audio` element. A second `par`, `par2`, holds only `<text src="content.xhtml#p1"/>`, so the overlay still refers to the content document.

## History

- 2026-11-12: First version.
- 2026-12-19: A second `par` with only a `text` element refers to `content.xhtml`. Without it the book also showed a second defect, a content document whose overlay does not refer to it (MED_013) (#975). The expected result is unchanged.
- 2026-12-19: epubveri marked missed: with MED_013 built out, it reports nothing (#975).
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
