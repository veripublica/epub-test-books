# A JPEG declared as `image/png`

- Book: `jpeg-declared-png.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.4.1.2/jpeg-declared-png/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1060
- Issue: [#1060](https://github.com/veripublica/epub-test-books/issues/1060)
- Other clauses: OPS 2.0.1 `Section1.3.7`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

It is img-jpeg with the image renamed image.png and declared image/png: content.xhtml holds \<img src="image.png" alt="A small gray square."/>, and the file is still the generated 8×8 gray JPEG. The file name and the media type agree; only the bytes do not. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. image/png is an OPS Core Media Type whose reference is RFC 2083, the PNG specification, and a JPEG does not conform to it. The library applies the same OPF sentence to text/css in the css-* sets of package/Section1.4.1.2 (for example css-property-not-css2, invalid). No book in the library declares a JPEG as image/png. Two sets come near. media-type-image-jpg (#49, EPUB 3) declares a JPEG as image/jpg, which is not a core media type. object-type-mismatch has an object type of image/png for a JPEG whose manifest item says image/jpeg. Here both image/jpeg and image/png are core media types; only the bytes do not match.

## Question

It is `img-jpeg` with the image renamed `image.png` and declared `image/png`: `content.xhtml` holds `<img src="image.png" alt="A small gray square."/>`, and the file is still the generated 8×8 gray JPEG. The file name and the media type agree; only the bytes do not. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> each file whose manifest entry identifies it as being in one of the OPS Core Media Types conforms as defined for those MIME media types; and

OPS 2.0.1, [`Section1.3.7`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.7), the row for `image/png` in the table of OPS Core Media Types:

> image/png RFC 2083 Used for raster graphics

## Expected result

Invalid. `image/png` is an OPS Core Media Type whose reference is RFC 2083, the PNG specification, and a JPEG does not conform to it. The library applies the same OPF sentence to `text/css` in the `css-*` sets of `package/Section1.4.1.2` (for example `css-property-not-css2`, invalid). No book in the library declares a JPEG as `image/png`. Two sets come near. `media-type-image-jpg` (#49, EPUB 3) declares a JPEG as `image/jpg`, which is not a core media type. `object-type-mismatch` has an `object` `type` of `image/png` for a JPEG whose manifest item says `image/jpeg`. Here both `image/jpeg` and `image/png` are core media types; only the bytes do not match.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i jpeg-declared-png.epub -u --advisory` | ERROR OPF-029, WARNING PKG-022; INVALID | `jpeg-declared-png.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck jpeg-declared-png.epub -u` | ERROR OPF-029, WARNING PKG-022; INVALID | `jpeg-declared-png.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages: OPF-029 for bytes that do not match `image/png`, and WARNING PKG-022 because the file's extension, `.png`, does not match its actual format, JPEG. The warning is true of the file and does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<img src="image.png" alt="A small gray square."/>`. `OEBPS/image.png` is the 8×8 gray JPEG from `gray_jpeg()` in `scripts/lib/minijpeg.py`, listed as `image/png`.

## History

- 2026-12-20: First version.
