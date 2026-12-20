# A JPEG with the `cover-image` property (valid)

- Book: `cover-image-jpeg.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-item-resource-properties/cover-image-jpeg/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1050
- Issue: [#1050](https://github.com/veripublica/epub-test-books/issues/1050)
- Other clauses: EPUB 3.3 `sec-cover-image`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml shows a generated JPEG, image.jpg, listed as image/jpeg, and its manifest item has properties="cover-image". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. One JPEG has the property. The library uses every other manifest property (nav, mathml, remote-resources, scripted, svg, switch), but no book uses cover-image.

## Question

`content.xhtml` shows a generated JPEG, `image.jpg`, listed as `image/jpeg`, and its manifest item has `properties="cover-image"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-item-resource-properties`](https://www.w3.org/TR/epub-33/#sec-item-resource-properties):

> If an EPUB publication contains a cover image, it is recommended to set the cover-image property, but setting this property is OPTIONAL.

EPUB 3.3, [`sec-cover-image`](https://www.w3.org/TR/epub-33/#sec-cover-image):

> Applies to: All raster and vector image types

> Cardinality: Zero or one

## Expected result

Valid. One JPEG has the property. The library uses every other manifest property (`nav`, `mathml`, `remote-resources`, `scripted`, `svg`, `switch`), but no book uses `cover-image`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i cover-image-jpeg.epub -u --advisory` | no findings; VALID | `cover-image-jpeg.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck cover-image-jpeg.epub -u` | no findings; VALID | `cover-image-jpeg.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<img src="image.jpg" alt="A small gray square."/>`. `OEBPS/image.jpg` is the 8×8 gray JPEG from `gray_jpeg()` in `scripts/lib/minijpeg.py`, listed as `image/jpeg` with `properties="cover-image"`. The accessibility metadata says the book has an image (`book_has_image()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-20: First version.
