# An `audio` with a `preload` value HTML does not define

- Book: `audio-preload-unknown.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/audio-preload-unknown/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#831](https://github.com/veripublica/epub-test-books/issues/831)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an audio has preload="x". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The keywords of preload are auto, none and metadata.

## Question

In `content.xhtml`, an `audio` has `preload="x"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`loading-the-media-resource`](https://html.spec.whatwg.org/multipage/media.html#loading-the-media-resource) (4.8.11.5 Loading the media resource; checked 2026-12-03):

> The preload attribute is an enumerated attribute with the following keywords and states:

HTML Living Standard, [`keywords-and-enumerated-attributes`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) (2.3.3 Keywords and enumerated attributes; checked 2026-12-03):

> For authoring conformance purposes, if an enumerated attribute is specified, the attribute's value must be one of: An ASCII case-insensitive match for one of the conforming keywords for that attribute, with no leading or trailing whitespace.

## Expected result

Invalid. The keywords of `preload` are `auto`, `none` and `metadata`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i audio-preload-unknown.epub -u --advisory` | ERROR RSC-005; INVALID | `audio-preload-unknown.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck audio-preload-unknown.epub -u` | ERROR RSC-005; INVALID | `audio-preload-unknown.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<audio src="sound.mp3" controls="" preload="x"></audio>`. `sound.mp3` is a short silent clip in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
