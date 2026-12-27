# `media:playback-active-class` with a `refines` attribute

- Book: `playback-active-class-refines.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/media-overlays/sec-docs-assoc-style/playback-active-class-refines/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #986
- Issue: [#986](https://github.com/veripublica/epub-test-books/issues/986)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with one media overlay: content.smil pairs the paragraph p1 of content.xhtml with audio.mp3, three seconds of silent MP3, from 0:00:00 to 0:00:03. content.xhtml's manifest item has media-overlay="mo", and the package gives the overlay's duration and the total, both 0:00:03. In this set: The package declares media:active-class active and \<meta property="media:playback-active-class" refines="#mo">playing\</meta>, and content.xhtml links style.css, which defines p.active and html.playing.

Expected result: Invalid. The class properties must not be used with refines.

## Question

The package declares `media:active-class` `active` and `<meta property="media:playback-active-class" refines="#mo">playing</meta>`, and `content.xhtml` links `style.css`, which defines `p.active` and `html.playing`. Does a validator reject the book?

## Clause

EPUB 3.3, [`sec-docs-assoc-style`](https://www.w3.org/TR/epub-33/#sec-docs-assoc-style):

> EPUB creators MUST NOT use the active-class and playback-active-class properties in conjunction with a refines attribute as they always apply to the entire EPUB publication.

## Expected result

Invalid. The class properties must not be used with `refines`. `active-class-refines` shows the first property; this set shows the second, under the same sentence.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i playback-active-class-refines.epub -u --advisory` | ERROR RSC-005; INVALID | `playback-active-class-refines.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck playback-active-class-refines.epub -u` | ERROR RSC-005; INVALID | `playback-active-class-refines.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The book is the EPUB 3 template with one media overlay: `content.smil` pairs the paragraph `p1` of `content.xhtml` with `audio.mp3`, three seconds of silent MP3, from 0:00:00 to 0:00:03. `content.xhtml`'s manifest item has `media-overlay="mo"`, and the package gives the overlay's duration and the total, both `0:00:03`. `audio.mp3` comes from `silent_mp3()` in `scripts/lib/minimedia.py`. Then: The package declares `media:active-class` `active` and `<meta property="media:playback-active-class" refines="#mo">playing</meta>`, and `content.xhtml` links `style.css`, which defines `p.active` and `html.playing`. It is `active-class` with `refines="#mo"` added to the `media:playback-active-class` declaration.

## History

- 2026-12-19: First version.
