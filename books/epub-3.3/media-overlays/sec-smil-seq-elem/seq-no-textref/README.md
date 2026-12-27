# A `seq` with no `epub:textref`

- Book: `seq-no-textref.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/media-overlays/sec-smil-seq-elem/seq-no-textref/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: the maintainer, to start the media overlays section
- Issue: [#442](https://github.com/veripublica/epub-test-books/issues/442)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with one media overlay: content.smil pairs the paragraph p1 of content.xhtml with audio.mp3, three seconds of silent MP3, from 0:00:00 to 0:00:03. content.xhtml's manifest item has media-overlay="mo", and the package gives the overlay's duration and the total, both 0:00:03. In this set: In content.smil, the par is inside \<seq id="s1">, which has no epub:textref.

Expected result: Invalid. Every seq must have epub:textref.

## Question

In `content.smil`, the `par` is inside `<seq id="s1">`, which has no `epub:textref`. Does a validator reject the book?

## Clause

EPUB 3.3, [`sec-media-overlays-structure`](https://www.w3.org/TR/epub-33/#sec-media-overlays-structure):

> The seq element MUST contain an epub:textref attribute.

## Expected result

Invalid. Every `seq` must have `epub:textref`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i seq-no-textref.epub -u --advisory` | ERROR RSC-005; INVALID | `seq-no-textref.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck seq-no-textref.epub -u` | ERROR RSC-005; INVALID | `seq-no-textref.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The book is the EPUB 3 template with one media overlay: `content.smil` pairs the paragraph `p1` of `content.xhtml` with `audio.mp3`, three seconds of silent MP3, from 0:00:00 to 0:00:03. `content.xhtml`'s manifest item has `media-overlay="mo"`, and the package gives the overlay's duration and the total, both `0:00:03`. `audio.mp3` comes from `silent_mp3()` in `scripts/lib/minimedia.py`. Then: In `content.smil`, the `par` is inside `<seq id="s1">`, which has no `epub:textref`.

## History

- 2026-11-12: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
