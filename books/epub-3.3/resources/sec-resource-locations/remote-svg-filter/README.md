# An SVG `filter` attribute that names a remote file

- Book: `remote-svg-filter.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-resource-locations/remote-svg-filter/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the SVG attributes that name a file, which its next release checks
- Issue: [#1099](https://github.com/veripublica/epub-test-books/issues/1099)
- Other clauses: Filter Effects 1 `FilterProperty`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an inline SVG rect has filter="url(https://example.org/epub-test-books/filters.svg#f)". The manifest lists the file at that address. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. An SVG file with a filter is not audio, video or a font, and no script retrieves it, so it must be in the container.

## Question

In `content.xhtml`, an inline SVG `rect` has `filter="url(https://example.org/epub-test-books/filters.svg#f)"`. The manifest lists the file at that address. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-resource-locations`](https://www.w3.org/TR/epub-33/#sec-resource-locations):

> EPUB creators MUST store all other resources within the EPUB container.

What the attribute names: Filter Effects 1, [`FilterProperty`](https://www.w3.org/TR/filter-effects-1/#FilterProperty):

> A filter reference to a filter element.

## Expected result

Invalid. An SVG file with a filter is not audio, video or a font, and no script retrieves it, so it must be in the container.

The manifest item and the `remote-resources` property are there, so only the location is wrong. `remote-image` (invalid) is the same fault in an `img`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i remote-svg-filter.epub -u --advisory` | ERROR RSC-006, WARNING OPF-018, USAGE OPF-097; INVALID | `remote-svg-filter.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck remote-svg-filter.epub -u` | WARNING OPF-018, ERROR RSC-006, USAGE OPF-097; INVALID | `remote-svg-filter.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report RSC-006 at the manifest item, not at the attribute.

WARNING OPF-018 says that the `remote-resources` property is not needed, and USAGE OPF-097 that no content document references the file. Neither is true of this book: both tools do not read the `filter` attribute.

Every epubveri finding here is in its default output, except the USAGE message, which needs `-u`. None is an `--advisory` finding.

## Build

`OEBPS/content.xhtml` holds an inline SVG with `<rect filter="url(https://example.org/epub-test-books/filters.svg#f)" width="40" height="40" fill="gray"/>`. In `OEBPS/package.opf`, that file's URL is a manifest item, and the content item has the properties `remote-resources svg`.

## History

- 2026-12-27: First version.
