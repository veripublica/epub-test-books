# An EPUB 2 `object` with `declare` (valid)

- Book: `object-declare.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.3.6/object-declare/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#882](https://github.com/veripublica/epub-test-books/issues/882)
- Other clauses: XHTML Modularization 1.1 `s_objectmodule`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an object that shows a JPEG has declare="declare". Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. XHTML 1.1 defines declare on object, and declare is its one value.

## Question

In `content.xhtml`, an `object` that shows a JPEG has `declare="declare"`. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section2.3.6`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.3.6):

> The object element is the preferred method for generic object inclusion.

XHTML Modularization 1.1, [`s_objectmodule`](https://www.w3.org/TR/xhtml-modularization/abstract_modules.html#s_objectmodule) (5.10. Object Module):

> The Object Module provides elements for general-purpose object inclusion.

> archive (URIs), classid (URI), codebase (URI), codetype (ContentType), data (URI), declare ("declare")

## Expected result

Valid. XHTML 1.1 defines `declare` on `object`, and `declare` is its one value.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i object-declare.epub -u --advisory` | no findings; VALID | `object-declare.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck object-declare.epub -u` | no findings; VALID | `object-declare.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds an `object` with `declare="declare"` and `data="image.jpg"`. `image.jpg` is a generated 8×8 gray JPEG in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
