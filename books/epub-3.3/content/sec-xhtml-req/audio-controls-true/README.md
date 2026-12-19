# An `audio` with `controls="true"`

- Book: `audio-controls-true.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/audio-controls-true/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#830](https://github.com/veripublica/epub-test-books/issues/830)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an audio has controls="true". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. controls is a boolean attribute, so its value is empty or controls.

## Question

In `content.xhtml`, an `audio` has `controls="true"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`user-interface`](https://html.spec.whatwg.org/multipage/media.html#user-interface) (4.8.11.13 User interface; checked 2026-12-03):

> The controls attribute is a boolean attribute.

HTML Living Standard, [`boolean-attributes`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#boolean-attributes) (2.3.2 Boolean attributes; checked 2026-12-03):

> If the attribute is present, its value must either be the empty string or a value that is an ASCII case-insensitive match for the attribute's canonical name, with no leading or trailing whitespace.

## Expected result

Invalid. `controls` is a boolean attribute, so its value is empty or `controls`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i audio-controls-true.epub -u --advisory` | ERROR RSC-005; INVALID | `audio-controls-true.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck audio-controls-true.epub -u` | ERROR RSC-005; INVALID | `audio-controls-true.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<audio src="sound.mp3" controls="true"></audio>`. `sound.mp3` is a short silent clip in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
