# Two images with the `cover-image` property

- Book: `cover-image-twice.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-cover-image/cover-image-twice/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1051
- Issue: [#1051](https://github.com/veripublica/epub-test-books/issues/1051)
- Other clauses: EPUB 3.3 `sec-property-field-definitions`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml shows two generated JPEGs, image.jpg and image2.jpg, each with an alt, and both manifest items have properties="cover-image". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The property appears twice; the cardinality allows it once. The library already reads a table's Cardinality "Zero or one" as binding in active-class-twice. With one image, it is the valid set cover-image-jpeg.

## Question

`content.xhtml` shows two generated JPEGs, `image.jpg` and `image2.jpg`, each with an `alt`, and both manifest items have `properties="cover-image"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-cover-image`](https://www.w3.org/TR/epub-33/#sec-cover-image):

> Cardinality: Zero or one

EPUB 3.3, [`sec-property-field-definitions`](https://www.w3.org/TR/epub-33/#sec-property-field-definitions):

> Cardinality Specifies the number of times EPUB creators MAY specify the property, whether globally or attached to another element or property.

## Expected result

Invalid. The property appears twice; the cardinality allows it once. The library already reads a table's Cardinality "Zero or one" as binding in `active-class-twice`. With one image, it is the valid set `cover-image-jpeg`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i cover-image-twice.epub -u --advisory` | ERROR RSC-005; INVALID | `cover-image-twice.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck cover-image-twice.epub -u` | ERROR RSC-005; INVALID | `cover-image-twice.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds two images, `image.jpg` and `image2.jpg`, each with an `alt`. Both are the 8×8 gray JPEG from `gray_jpeg()` in `scripts/lib/minijpeg.py`, listed as `image/jpeg` with `properties="cover-image"`. The accessibility metadata says the book has images with text alternatives, and its summary names two images (`book_has_image()` in `scripts/lib/packagevariants.py`, with the summary changed).

## History

- 2026-12-20: First version.
