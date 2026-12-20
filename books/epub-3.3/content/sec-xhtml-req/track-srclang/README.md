# A subtitles `track` with `srclang` (valid)

- Book: `track-srclang.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/track-srclang/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#843](https://github.com/veripublica/epub-test-books/issues/843)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an audio holds a track with kind="subtitles" and srclang="en". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The language is there. This is the valid twin of track-no-srclang.

## Question

In `content.xhtml`, an `audio` holds a `track` with `kind="subtitles"` and `srclang="en"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-track-element`](https://html.spec.whatwg.org/multipage/media.html#the-track-element) (4.8.10 The track element; checked 2026-12-03):

> This attribute must be present if the element's kind attribute is in the subtitles state.

## Expected result

Valid. The language is there. This is the valid twin of `track-no-srclang`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i track-srclang.epub -u --advisory` | no findings; VALID | `track-srclang.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck track-srclang.epub -u` | no findings; VALID | `track-srclang.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds an `audio` with `<track kind="subtitles" src="track.vtt" label="English" srclang="en"/>`. `sound.mp3` and `track.vtt` are in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
