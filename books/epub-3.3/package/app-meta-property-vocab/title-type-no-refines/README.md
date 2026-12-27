# A `title-type` meta with no `refines`

- Book: `title-type-no-refines.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/app-meta-property-vocab/title-type-no-refines/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1047
- Issue: [#1047](https://github.com/veripublica/epub-test-books/issues/1047)
- Other clauses: EPUB 3.3 `sec-title-type`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The template's metadata gets \<meta property="title-type">main\</meta>, with no refines attribute. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The "Extends" field of title-type names dc:title and makes no exception, so the meta needs a refines. No book uses title-type, and no book has a property from this section that needs refines and lacks it. A twin with id="title" on dc:title and refines="#title" on the meta is valid.

## Question

The template's metadata gets `<meta property="title-type">main</meta>`, with no `refines` attribute. Does a validator reject it?

## Clause

EPUB 3.3, [`app-meta-property-vocab`](https://www.w3.org/TR/epub-33/#app-meta-property-vocab):

> Unless indicated otherwise in its "Extends" field, the properties defined in this section are used to define subexpressions: in other words, a meta element carrying a property defined in this section MUST have a refines attribute referencing a resource or expression being augmented.

EPUB 3.3, [`sec-title-type`](https://www.w3.org/TR/epub-33/#sec-title-type):

> Extends: dc:title

## Expected result

Invalid. The "Extends" field of `title-type` names `dc:title` and makes no exception, so the `meta` needs a `refines`. No book uses `title-type`, and no book has a property from this section that needs `refines` and lacks it. A twin with `id="title"` on `dc:title` and `refines="#title"` on the `meta` is valid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i title-type-no-refines.epub -u --advisory` | ERROR RSC-005; INVALID | `title-type-no-refines.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck title-type-no-refines.epub -u` | ERROR RSC-005; INVALID | `title-type-no-refines.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The metadata has `<meta property="title-type">main</meta>`, with no `refines` (`title_type_no_refines()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-20: First version.
