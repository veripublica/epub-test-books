# An SVG `marker-start` attribute that names a missing file

- Book: `svg-marker-start-file-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-iri/svg-marker-start-file-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the SVG attributes that name a file, which its next release checks
- Issue: [#1094](https://github.com/veripublica/epub-test-books/issues/1094)
- Other clauses: SVG 2 `VertexMarkerProperties`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an inline SVG polyline has marker-start="url(missing.svg#m)". missing.svg is not in the container and not in the manifest. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The value holds a relative URL, and parsed without its fragment it gives the content URL of no file in the container.

## Question

In `content.xhtml`, an inline SVG `polyline` has `marker-start="url(missing.svg#m)"`. `missing.svg` is not in the container and not in the manifest. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

What the attribute names: SVG 2, [`VertexMarkerProperties`](https://www.w3.org/TR/SVG2/painting.html#VertexMarkerProperties):

> Indicates that the 'marker' element referenced by the `<marker-ref>` value will be drawn at the given vertex or vertices.

## Expected result

Invalid. The value holds a relative URL, and parsed without its fragment it gives the content URL of no file in the container.

`url-to-missing-file` (invalid) is the same fault in a link.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i svg-marker-start-file-missing.epub -u --advisory` | ERROR RSC-007; INVALID | `svg-marker-start-file-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-marker-start-file-missing.epub -u` | no findings; VALID | `svg-marker-start-file-missing.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-007 is the missing file that the `marker-start` attribute names. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.62.0 gave no finding here and called this book VALID. 0.63.0 is the first release with the fix.

## Build

`OEBPS/content.xhtml` holds an inline SVG with `<polyline marker-start="url(missing.svg#m)" points="5,35 20,5 35,35" fill="none" stroke="gray"/>`. The content item has the `svg` property.

## History

- 2026-12-27: First version.
