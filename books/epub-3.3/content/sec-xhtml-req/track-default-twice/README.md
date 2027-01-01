# Two default subtitles tracks

- Book: `track-default-twice.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/track-default-twice/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: the maintainer, to cover rules of HTML that no set had
- Issue: [#1306](https://github.com/veripublica/epub-test-books/issues/1306)
- Other clauses: HTML Living Standard `attr-track-default`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an audio holds two track elements with kind="subtitles", and both have default. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Only one subtitles or captions track of a media element may have default. track-default-two-kinds is the near miss.

## Question

In `content.xhtml`, an `audio` holds two `track` elements with `kind="subtitles"`, and both have `default`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`attr-track-default`](https://html.spec.whatwg.org/multipage/media.html#attr-track-default) (checked 2027-01-01):

> Each media element must have no more than one track element child whose kind attribute is in the subtitles or captions state and whose default attribute is specified.

> Each media element must have no more than one track element child whose kind attribute is in the chapters metadata state and whose default attribute is specified.

## Expected result

Invalid. Only one subtitles or captions track of a media element may have `default`. `track-default-two-kinds` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i track-default-twice.epub -u --advisory` | ERROR RSC-005; INVALID | `track-default-twice.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck track-default-twice.epub -u` | ERROR RSC-005; INVALID | `track-default-twice.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<p><audio src="sound.mp3" controls=""><track kind="subtitles" src="track-1.vtt" label="English" srclang="en" default=""/><track kind="subtitles" src="track-2.vtt" label="French" srclang="fr" default=""/></audio></p>`. `sound.mp3`, `track-1.vtt` and `track-2.vtt` are in the manifest.

## History

- 2027-01-01: First version.
