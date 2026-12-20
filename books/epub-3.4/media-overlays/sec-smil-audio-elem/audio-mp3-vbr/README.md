# A media overlay whose MP3 has a variable bitrate (valid)

- Book: `audio-mp3-vbr.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.4/media-overlays/sec-smil-audio-elem/audio-mp3-vbr/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, from the EPUB 3.4 change log (w3c/epub-specs#2978)
- Issue: [#720](https://github.com/veripublica/epub-test-books/issues/720)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with one media overlay: content.smil pairs the paragraph p1 of content.xhtml with audio.mp3 from 0:00:00 to 0:00:03. audio.mp3 is three seconds of silent MP3 whose frames alternate between 64 and 128 kbit/s, so its bitrate varies. content.xhtml's manifest item has media-overlay="mo", and the package gives the overlay's duration and the total, both 0:00:03.

Expected result: Valid. EPUB 3.4 says variable bitrate MP3 audio should not be used for media overlays. That is a recommendation, not a requirement, so the book is valid, perhaps with a warning.

## Question

A media overlay plays `audio.mp3`, a silent MP3 whose bitrate varies. Does a validator accept the book?

## Clause

EPUB 3.4, [`sec-smil-audio-elem`](https://www.w3.org/TR/epub-34/#sec-smil-audio-elem) (9.3.2.2.8 The audio element; Candidate Recommendation Draft, 25 November 2026):

> The audio file MUST be one of the audio formats listed in the core media type resources table.

> MP3 (audio/mpeg) audio files [mp3] encoded with variable bitrate are not well suited for precise seeking because seeking accuracy is generally inversely correlated with audio track length. Consequently, variable bitrate MP3 audio SHOULD NOT be used for media overlays.

## Expected result

Valid. MP3 is a core media type, so the audio file is allowed. EPUB 3.4 says variable bitrate MP3 SHOULD NOT be used for media overlays; that is a recommendation, so the book is valid, perhaps with a warning.

EPUB 3.3 has no such recommendation, and the book is valid there too. The set is in the EPUB 3.4 tree because the recommendation is 3.4's.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i audio-mp3-vbr.epub -u --advisory` | no findings; VALID | `audio-mp3-vbr.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck audio-mp3-vbr.epub -u` | no findings; VALID | `audio-mp3-vbr.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template with one media overlay: `content.smil` pairs the paragraph `p1` of `content.xhtml` with `audio.mp3` from 0:00:00 to 0:00:03. `content.xhtml`'s manifest item has `media-overlay="mo"`, and the package gives the overlay's duration and the total, both `0:00:03`. `audio.mp3` comes from `silent_mp3_vbr()` in `scripts/lib/minimedia.py`: 125 silent MPEG-1 Layer III frames at 48 kHz, mono, alternating between 64 and 128 kbit/s, with no Xing header.

## History

- 2026-11-28: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
