# Two manifest items with the same `id`

- Book: `item-id-twice.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/attrdef-id/item-id-twice/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#891](https://github.com/veripublica/epub-test-books/issues/891)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, the items of two images have the same id. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The id of an item must be unique in the package document. id-duplicate in this folder shows the same rule on two meta elements.

## Question

In `package.opf`, the items of two images have the same `id`. Does a validator reject it?

## Clause

EPUB 3.3, [`attrdef-id`](https://www.w3.org/TR/epub-33/#attrdef-id):

> The ID [xml] of the element, which MUST be unique within the document scope.

## Expected result

Invalid. The id of an `item` must be unique in the package document. `id-duplicate` in this folder shows the same rule on two `meta` elements.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i item-id-twice.epub -u --advisory` | ERROR RSC-005, ERROR RSC-005, ERROR RSC-008, USAGE OPF-003; INVALID | `item-id-twice.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck item-id-twice.epub -u` | ERROR RSC-005, ERROR RSC-005, ERROR RSC-008, USAGE OPF-003; INVALID | `item-id-twice.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

The error for the defect is RSC-005. The messages about `image-1.jpg` follow from it: with one id for two items, the verifiers keep only one of the items.

USAGE OPF-003 says the container holds a file that the manifest does not list. That is the same defect seen from the container, not a second one.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

`image-1.jpg` and `image-2.jpg` are generated 8×8 gray JPEGs. `content.xhtml` shows both. Their two manifest items have the id `image`.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
