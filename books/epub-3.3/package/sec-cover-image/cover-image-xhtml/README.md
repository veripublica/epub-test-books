# The `cover-image` property on an XHTML content document

- Book: `cover-image-xhtml.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-cover-image/cover-image-xhtml/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1052
- Issue: [#1052](https://github.com/veripublica/epub-test-books/issues/1052)
- Other clauses: EPUB 3.3 `conformance`; EPUB 3.3 `sec-property-field-definitions`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The template's content manifest item, content.xhtml, gets properties="cover-image". Nothing else changes. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. D.2 is normative and calls its fields "implicit requirements". Its "Applies To" field names the resource types EPUB creators MAY specify the property on, and a list of permitted types excludes the others: the Cardinality field, defined in the same list with the same MAY, sets an upper limit, as cover-image-twice and active-class-twice read it. The Description points the same way: the property marks a resource as "the cover image", and an XHTML content document is not an image.

## Question

The template's `content` manifest item, `content.xhtml`, gets `properties="cover-image"`. Nothing else changes. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-cover-image`](https://www.w3.org/TR/epub-33/#sec-cover-image):

> Description: The cover-image property identifies the described publication resource as the cover image for the EPUB publication.

> Applies to: All raster and vector image types

EPUB 3.3, [`conformance`](https://www.w3.org/TR/epub-33/#conformance):

> As well as sections marked as non-normative, all authoring guidelines, diagrams, examples, and notes in this specification are non-normative. Everything else in this specification is normative.

EPUB 3.3, [`sec-property-field-definitions`](https://www.w3.org/TR/epub-33/#sec-property-field-definitions):

> The fields in the vocabulary definition tables have the following implicit requirements:

> Applies To Specifies which publication resource type(s) EPUB creators MAY specify the property on.

## Expected result

Invalid. D.2 is normative and calls its fields "implicit requirements". Its "Applies To" field names the resource types EPUB creators MAY specify the property on, and a list of permitted types excludes the others: the Cardinality field, defined in the same list with the same MAY, sets an upper limit, as `cover-image-twice` and `active-class-twice` read it. The Description points the same way: the property marks a resource as "the cover image", and an XHTML content document is not an image.

The other reading takes MAY on its own as a permission that leaves other resource types open; on it, the book is valid. With an image, it is the valid set `cover-image-jpeg`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i cover-image-xhtml.epub -u --advisory` | ERROR OPF-012; INVALID | `cover-image-xhtml.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck cover-image-xhtml.epub -u` | ERROR OPF-012; INVALID | `cover-image-xhtml.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message. OPF-012 is the property on a resource type it does not apply to.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The manifest item of `content.xhtml` has `properties="cover-image"`. Nothing else changes from the EPUB 3 template.

## History

- 2026-12-20: First version.
