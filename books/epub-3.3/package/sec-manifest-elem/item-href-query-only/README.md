# A manifest item with `href="?x"`

- Book: `item-href-query-only.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-manifest-elem/item-href-query-only/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for manifest items that name the package document
- Issue: [#807](https://github.com/veripublica/epub-test-books/issues/807)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, a manifest item has href="?x". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A URL that has only a query is resolved to the document it stands in, so this item names the package document.

## Question

In `package.opf`, a manifest item has `href="?x"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-manifest-elem`](https://www.w3.org/TR/epub-33/#sec-manifest-elem):

> As the package document is already identified by the container.xml file, the manifest MUST NOT specify an item element for it (i.e., a self-reference serves no purpose).

## Expected result

Invalid. A URL that has only a query is resolved to the document it stands in, so this item names the package document.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i item-href-query-only.epub -u --advisory` | ERROR OPF-099, ERROR RSC-033, USAGE OPF-097; INVALID | `item-href-query-only.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck item-href-query-only.epub -u` | ERROR RSC-033, ERROR OPF-099, USAGE OPF-097; INVALID | `item-href-query-only.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

ERROR RSC-033 is for the query string itself. It comes with the same `href` and does not change the verdict.

USAGE OPF-097 says that nothing in the book refers to this manifest item. It is a remark on the same item, not a second defect.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

`OEBPS/package.opf` has one more manifest item, with `href="?x"` and the media type of a package document.

## History

- 2026-12-03: First version.
