# A `voicing` link with no `refines`

- Book: `link-voicing-no-refines.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-voicing/link-voicing-no-refines/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1046
- Issue: [#1046](https://github.com/veripublica/epub-test-books/issues/1046)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The template's metadata gets \<link rel="voicing" href="https://example.org/epub-test-books/title.mp3" media-type="audio/mpeg"/>, with no refines attribute. The audio is outside the container, as the remote record in link-hreflang-malformed is, so nothing joins the container or the manifest, and the book's content still has no audio. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The link has the media-type the keyword asks for, so the missing refines is the only defect. No book in the library uses voicing. The valid twin, with refines="#title", is link-voicing-refines.

## Question

The template's metadata gets `<link rel="voicing" href="https://example.org/epub-test-books/title.mp3" media-type="audio/mpeg"/>`, with no `refines` attribute. The audio is outside the container, as the remote record in `link-hreflang-malformed` is, so nothing joins the container or the manifest, and the book's content still has no audio. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-voicing`](https://www.w3.org/TR/epub-33/#sec-voicing):

> Extends: All properties. The refines attribute MUST be present when this value is used.

## Expected result

Invalid. The link has the `media-type` the keyword asks for, so the missing `refines` is the only defect. No book in the library uses `voicing`. The valid twin, with `refines="#title"`, is `link-voicing-refines`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i link-voicing-no-refines.epub -u --advisory` | ERROR RSC-005; INVALID | `link-voicing-no-refines.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-voicing-no-refines.epub -u` | ERROR RSC-005; INVALID | `link-voicing-no-refines.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The metadata has `<link rel="voicing" href="https://example.org/epub-test-books/title.mp3" media-type="audio/mpeg"/>`, with no `refines` (`link_voicing()` in `scripts/lib/packagevariants.py`). The audio is not in the container.

## History

- 2026-12-20: First version.
