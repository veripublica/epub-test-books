# An SVG `filter` attribute that names a file in the book (valid)

- Book: `svg-filter-file.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-iri/svg-filter-file/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the SVG attributes that name a file, which its next release checks
- Issue: [#1100](https://github.com/veripublica/epub-test-books/issues/1100)
- Other clauses: EPUB 3.3 `sec-manifest-elem`, Filter Effects 1 `FilterProperty`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an inline SVG rect has filter="url(filters.svg#f)". filters.svg is in the container and in the manifest, and has the filter element. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The file exists in the container and the manifest lists it.

## Question

In `content.xhtml`, an inline SVG `rect` has `filter="url(filters.svg#f)"`. `filters.svg` is in the container and in the manifest, and has the `filter` element. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

EPUB 3.3, [`sec-manifest-elem`](https://www.w3.org/TR/epub-33/#sec-manifest-elem):

> With the exception of the package document, the manifest MUST list all publication resources regardless of whether they are container resources or remote resources.

What the attribute names: Filter Effects 1, [`FilterProperty`](https://www.w3.org/TR/filter-effects-1/#FilterProperty):

> A filter reference to a filter element.

## Expected result

Valid. The file exists in the container and the manifest lists it.

SVG is a core media type, so the file needs no fallback, and it is not in the spine because nothing links to it as a document. This is the valid twin of `svg-filter-file-missing` and `svg-filter-not-in-manifest`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i svg-filter-file.epub -u --advisory` | no findings; VALID | `svg-filter-file.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-filter-file.epub -u` | USAGE OPF-097; VALID | `svg-filter-file.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. epubveri reports nothing. epubcheck says with USAGE OPF-097 that no content document references `filters.svg`. The `filter` attribute does, but epubcheck does not read it.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/content.xhtml` holds an inline SVG with `<rect filter="url(filters.svg#f)" width="40" height="40" fill="gray"/>`. `OEBPS/filters.svg` is a manifest item with a `filter` element, `f`. The content item has the `svg` property.

## History

- 2026-12-27: First version.
