# A manifest item with an empty `href`

- Book: `item-href-empty.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-manifest-elem/item-href-empty/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for manifest items that name the package document
- Issue: [#806](https://github.com/veripublica/epub-test-books/issues/806)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, a manifest item has an empty href. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. An empty URL is resolved to the document it stands in, so this item names the package document.

## Question

In `package.opf`, a manifest item has an empty `href`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-manifest-elem`](https://www.w3.org/TR/epub-33/#sec-manifest-elem):

> As the package document is already identified by the container.xml file, the manifest MUST NOT specify an item element for it (i.e., a self-reference serves no purpose).

## Expected result

Invalid. An empty URL is resolved to the document it stands in, so this item names the package document.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i item-href-empty.epub -u --advisory` | ERROR OPF-099; INVALID | `item-href-empty.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck item-href-empty.epub -u` | ERROR OPF-099, USAGE OPF-097; INVALID | `item-href-empty.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report different messages but reach the same verdict.

USAGE OPF-097 says that nothing in the book refers to this manifest item. It is a remark on the same item, not a second defect.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/package.opf` has one more manifest item, with an empty `href` and the media type of a package document.

## History

- 2026-12-03: First version.
