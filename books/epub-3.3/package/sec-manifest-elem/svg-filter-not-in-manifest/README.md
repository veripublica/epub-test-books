# An SVG `filter` attribute that names a file missing from the manifest

- Book: `svg-filter-not-in-manifest.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-manifest-elem/svg-filter-not-in-manifest/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, for the SVG attributes that name a file, which its next release checks
- Issue: [#1098](https://github.com/veripublica/epub-test-books/issues/1098)
- Other clauses: Filter Effects 1 `FilterProperty`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an inline SVG rect has filter="url(filters.svg#f)". filters.svg is in the container and has the filter element, but the manifest does not list the file. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The filter changes how the page is drawn, so filters.svg is a publication resource, and the manifest does not list it.

## Question

In `content.xhtml`, an inline SVG `rect` has `filter="url(filters.svg#f)"`. `filters.svg` is in the container and has the `filter` element, but the manifest does not list the file. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-manifest-elem`](https://www.w3.org/TR/epub-33/#sec-manifest-elem):

> With the exception of the package document, the manifest MUST list all publication resources regardless of whether they are container resources or remote resources.

What the attribute names: Filter Effects 1, [`FilterProperty`](https://www.w3.org/TR/filter-effects-1/#FilterProperty):

> A filter reference to a filter element.

## Expected result

Invalid. The filter changes how the page is drawn, so `filters.svg` is a publication resource, and the manifest does not list it.

The definition of a publication resource is "A resource that contains content or instructions that contribute to the logic and rendering of an EPUB publication". The valid twin is `svg-filter-file`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i svg-filter-not-in-manifest.epub -u --advisory` | USAGE OPF-003; VALID | `svg-filter-not-in-manifest.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-filter-not-in-manifest.epub -u` | USAGE OPF-003; VALID | `svg-filter-not-in-manifest.epubcheck-5.4.0.txt` |

Neither agrees with the expected result. USAGE OPF-003 says that the container holds a file the manifest does not list, but neither tool reports that the page uses it.

- **epubveri: missed.** It is corrected after 0.62.0 ([veripublica/epubveri@efac7a8](https://github.com/veripublica/epubveri/commit/efac7a8)), in no release yet.
- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output, except the USAGE message, which needs `-u`. None is an `--advisory` finding.

## Build

`OEBPS/content.xhtml` holds an inline SVG with `<rect filter="url(filters.svg#f)" width="40" height="40" fill="gray"/>`. `OEBPS/filters.svg` is put in the container with no manifest item. The content item has the `svg` property.

## History

- 2026-12-27: First version.
