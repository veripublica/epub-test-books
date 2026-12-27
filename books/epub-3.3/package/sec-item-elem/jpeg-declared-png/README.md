# A JPEG declared as `image/png`

- Book: `jpeg-declared-png.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-item-elem/jpeg-declared-png/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1061
- Issue: [#1061](https://github.com/veripublica/epub-test-books/issues/1061)
- Other clauses: EPUB 3.3 `sec-core-media-types`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

It is the EPUB 3 template with \<img src="image.png" alt="A small gray square."/> in content.xhtml. OEBPS/image.png is the library's generated 8×8 gray JPEG, and the manifest gives it as image/png. The file name and the media type agree; only the bytes do not. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. For image/png the core media types table gives [png] as the content type definition, and a JPEG does not conform to the PNG specification. The library reads the same sec-item-elem sentence in image-no-extension, which is valid because the file is a sound JPEG.

No book in the library declares a JPEG as image/png. The nearest set, media-type-image-jpg (#49), declares a JPEG as image/jpg, which is not a core media type. Here both image/jpeg and image/png are core media types; only the bytes do not match. The set is for EPUB 3.3: EPUB 3.4 drops the sec-item-elem sentence (w3c/epub-specs#3096).

## Question

It is the EPUB 3 template with `<img src="image.png" alt="A small gray square."/>` in `content.xhtml`. `OEBPS/image.png` is the library's generated 8×8 gray JPEG, and the manifest gives it as `image/png`. The file name and the media type agree; only the bytes do not. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-item-elem`](https://www.w3.org/TR/epub-33/#sec-item-elem):

> The publication resource identified by an item element MUST conform to the applicable specification(s) as inferred from the MIME media type [rfc2046] provided in the media-type attribute.

EPUB 3.3, [`sec-core-media-types`](https://www.w3.org/TR/epub-33/#sec-core-media-types), the definition of the table's Content Type Definition column:

> The specification to which the given core media type resource must conform.

## Expected result

Invalid. For `image/png` the core media types table gives `[png]` as the content type definition, and a JPEG does not conform to the PNG specification. The library reads the same `sec-item-elem` sentence in `image-no-extension`, which is valid because the file is a sound JPEG.

No book in the library declares a JPEG as `image/png`. The nearest set, `media-type-image-jpg` (#49), declares a JPEG as `image/jpg`, which is not a core media type. Here both `image/jpeg` and `image/png` are core media types; only the bytes do not match. The set is for EPUB 3.3: EPUB 3.4 drops the `sec-item-elem` sentence (w3c/epub-specs#3096).

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i jpeg-declared-png.epub -u --advisory` | ERROR OPF-029, WARNING PKG-022; INVALID | `jpeg-declared-png.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck jpeg-declared-png.epub -u` | ERROR OPF-029, WARNING PKG-022; INVALID | `jpeg-declared-png.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages: OPF-029 for bytes that do not match `image/png`, and WARNING PKG-022 because the file's extension, `.png`, does not match its actual format, JPEG. The warning is true of the file and does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<img src="image.png" alt="A small gray square."/>`. `OEBPS/image.png` is the 8×8 gray JPEG from `gray_jpeg()` in `scripts/lib/minijpeg.py`, listed as `image/png`. The accessibility metadata says the book has an image (`book_has_image()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-20: First version.
