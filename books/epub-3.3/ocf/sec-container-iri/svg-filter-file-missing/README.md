# An SVG `filter` attribute that names a missing file

- Book: `svg-filter-file-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-iri/svg-filter-file-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the SVG attributes that name a file, which its next release checks
- Issue: [#1092](https://github.com/veripublica/epub-test-books/issues/1092)
- Other clauses: Filter Effects 1 `FilterProperty`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an inline SVG rect has filter="url(missing.svg#f)". missing.svg is not in the container and not in the manifest. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The value holds a relative URL, and parsed without its fragment it gives the content URL of no file in the container.

## Question

In `content.xhtml`, an inline SVG `rect` has `filter="url(missing.svg#f)"`. `missing.svg` is not in the container and not in the manifest. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

What the attribute names: Filter Effects 1, [`FilterProperty`](https://www.w3.org/TR/filter-effects-1/#FilterProperty):

> A filter reference to a filter element.

## Expected result

Invalid. The value holds a relative URL, and parsed without its fragment it gives the content URL of no file in the container.

`url-to-missing-file` (invalid) is the same fault in a link.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i svg-filter-file-missing.epub -u --advisory` | ERROR RSC-007; INVALID | `svg-filter-file-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-filter-file-missing.epub -u` | no findings; VALID | `svg-filter-file-missing.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-007 is the missing file that the `filter` attribute names. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.62.0 gave no finding here and called this book VALID. 0.63.0 is the first release with the fix.

## Build

`OEBPS/content.xhtml` holds an inline SVG with `<rect filter="url(missing.svg#f)" width="40" height="40" fill="gray"/>`. The content item has the `svg` property.

## History

- 2026-12-27: First version.
