# A `voicing` link that refines `dc:title` (valid)

- Book: `link-voicing-refines.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-voicing/link-voicing-refines/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1045
- Issue: [#1045](https://github.com/veripublica/epub-test-books/issues/1045)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

dc:title gets id="title", and the metadata gets \<link rel="voicing" refines="#title" href="https://example.org/epub-test-books/title.mp3" media-type="audio/mpeg"/>. The audio is outside the container, as the remote record in link-hreflang-malformed is, so nothing joins the container or the manifest, and the book's content still has no audio. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The link has a refines that resolves to dc:title and an audio media-type. No book in the library has a valid link with refines; record and alternate forbid it, voicing requires it. A checker that rejects refines on every link would reject this book. link-voicing-no-refines is the invalid twin, with no refines.

## Question

`dc:title` gets `id="title"`, and the metadata gets `<link rel="voicing" refines="#title" href="https://example.org/epub-test-books/title.mp3" media-type="audio/mpeg"/>`. The audio is outside the container, as the remote record in `link-hreflang-malformed` is, so nothing joins the container or the manifest, and the book's content still has no audio. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-voicing`](https://www.w3.org/TR/epub-33/#sec-voicing):

> Indicates that the referenced audio file provides an aural representation of the expression or resource (typically, the title or creator) specified by the refines attribute.

> The media type of the audio file MUST be identified in the media-type attribute when this keyword is specified.

> Extends: All properties. The refines attribute MUST be present when this value is used.

## Expected result

Valid. The link has a `refines` that resolves to `dc:title` and an audio `media-type`. No book in the library has a valid `link` with `refines`; `record` and `alternate` forbid it, `voicing` requires it. A checker that rejects `refines` on every `link` would reject this book. `link-voicing-no-refines` is the invalid twin, with no `refines`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i link-voicing-refines.epub -u --advisory` | no findings; VALID | `link-voicing-refines.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-voicing-refines.epub -u` | no findings; VALID | `link-voicing-refines.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`dc:title` has `id="title"`, and the metadata has `<link rel="voicing" refines="#title" href="https://example.org/epub-test-books/title.mp3" media-type="audio/mpeg"/>` (`title_id()` and `link_voicing()` in `scripts/lib/packagevariants.py`). The audio is not in the container.

## History

- 2026-12-20: First version.
