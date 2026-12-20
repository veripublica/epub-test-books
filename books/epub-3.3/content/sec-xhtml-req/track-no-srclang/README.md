# A subtitles `track` without `srclang`

- Book: `track-no-srclang.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/track-no-srclang/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#842](https://github.com/veripublica/epub-test-books/issues/842)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an audio holds a track with kind="subtitles" and no srclang. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The track is in the subtitles state, so srclang is required.

## Question

In `content.xhtml`, an `audio` holds a `track` with `kind="subtitles"` and no `srclang`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-track-element`](https://html.spec.whatwg.org/multipage/media.html#the-track-element) (4.8.10 The track element; checked 2026-12-03):

> This attribute must be present if the element's kind attribute is in the subtitles state.

## Expected result

Invalid. The `track` is in the subtitles state, so `srclang` is required.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i track-no-srclang.epub -u --advisory` | ERROR RSC-005; INVALID | `track-no-srclang.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck track-no-srclang.epub -u` | no findings; VALID | `track-no-srclang.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds an `audio` with `<track kind="subtitles" src="track.vtt" label="English"/>`. `sound.mp3` and `track.vtt` are in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
