# A JPEG whose file name has no extension (valid)

- Book: `image-no-extension.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-core-media-types/image-no-extension/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#745](https://github.com/veripublica/epub-test-books/issues/745)
- Other clauses: EPUB 3.3 `sec-item-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml shows a JPEG named image, with no extension. The manifest gives it as image/jpeg. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The manifest's media-type says what the file is, and the file is a sound JPEG. EPUB 3.3 has no rule on the extension of an image.

## Question

`content.xhtml` shows a JPEG named `image`, with no extension. The manifest gives it as `image/jpeg`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-core-media-types`](https://www.w3.org/TR/epub-33/#sec-core-media-types):

> EPUB creators MAY include publication resources that conform to the MIME media type [rfc2046] specifications defined in the following table without fallbacks when they are used in EPUB content documents and foreign content documents.

EPUB 3.3, [`sec-item-elem`](https://www.w3.org/TR/epub-33/#sec-item-elem):

> The publication resource identified by an item element MUST conform to the applicable specification(s) as inferred from the MIME media type [rfc2046] provided in the media-type attribute.

## Expected result

Valid. The manifest's `media-type` says what the file is, and the file is a sound JPEG. EPUB 3.3 has no rule on the extension of an image.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i image-no-extension.epub -u --advisory` | WARNING PKG-022; VALID | `image-no-extension.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck image-no-extension.epub -u` | ERROR PKG-021; INVALID | `image-no-extension.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports the sound image as corrupted (PKG-021).

- **epubcheck: wrong error.** [w3c/epubcheck#1793](https://github.com/w3c/epubcheck/issues/1793).

WARNING PKG-022 from epubveri says the file name has no extension. It does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/image` (a generated 8×8 gray JPEG) is added to the manifest as `image/jpeg`, and `content.xhtml` holds `<img src="image" alt="A small gray square."/>`. The accessibility metadata says the book has an image.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
