# An `audio` with `loading` (valid)

- Book: `audio-loading.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/audio-loading/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#820](https://github.com/veripublica/epub-test-books/issues/820)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an audio has loading="lazy". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. HTML defines loading for audio and video, and lazy is one of its keywords.

## Question

In `content.xhtml`, an `audio` has `loading="lazy"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`media-elements`](https://html.spec.whatwg.org/multipage/media.html#media-elements) (4.8.11 Media elements; checked 2026-12-03):

> The loading attribute is a lazy loading attribute. Its purpose is to indicate the policy for loading media resources that are outside the viewport.

HTML Living Standard, [`lazy-loading-attributes`](https://html.spec.whatwg.org/multipage/urls-and-fetching.html#lazy-loading-attributes) (2.5.7 Lazy loading attributes; checked 2026-12-03):

> A lazy loading attribute is an enumerated attribute with the following keywords and states:

## Expected result

Valid. HTML defines `loading` for `audio` and `video`, and `lazy` is one of its keywords.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i audio-loading.epub -u --advisory` | no findings; VALID | `audio-loading.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck audio-loading.epub -u` | no findings; VALID | `audio-loading.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<audio src="sound.mp3" controls="" loading="lazy"></audio>`. `sound.mp3` is a short silent clip in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
