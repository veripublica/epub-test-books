# A manifest item with `href="#x"`

- Book: `item-href-fragment-only.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.3/item-href-fragment-only/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for manifest items that name the package document
- Issue: [#811](https://github.com/veripublica/epub-test-books/issues/811)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, a manifest item has href="#x". Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A URL that has only a fragment names the document it stands in, so this item names the package document. A manifest href may not have a fragment either.

## Question

In `package.opf`, a manifest item has `href="#x"`. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.3`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3):

> The manifest must not include item elements referring to the file or files that make up the OPF Package Document.

OPF 2.0.1, [`Section2.3`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3):

> The URIs in href attributes of item elements in the manifest must not use fragment identifiers.

## Expected result

Invalid. A URL that has only a fragment names the document it stands in, so this item names the package document. A manifest `href` may not have a fragment either.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i item-href-fragment-only.epub -u --advisory` | ERROR OPF-099; INVALID | `item-href-fragment-only.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck item-href-fragment-only.epub -u` | no findings; VALID | `item-href-fragment-only.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/package.opf` has one more manifest item, with `href="#x"` and the media type of a package document.

The item has `fallback="content"`. Its media type is not an OPS Core Media Type, and OPF 2.0.1 section 2.3.1.1 asks such an item for a fallback, so without one the book would show a second defect.

## History

- 2026-12-03: First version.
- 2026-12-19: The added item has `fallback="content"`. Without it the book also broke OPF 2.0.1 section 2.3.1.1, which asks a non-core item for a fallback (#977). The expected result is unchanged.
