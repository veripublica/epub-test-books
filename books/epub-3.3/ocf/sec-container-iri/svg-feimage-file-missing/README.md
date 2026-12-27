# An SVG `feImage` that names a missing file

- Book: `svg-feimage-file-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-iri/svg-feimage-file-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for places where it still follows epubcheck instead of the specification
- Issue: [#1112](https://github.com/veripublica/epub-test-books/issues/1112)
- Other clauses: Filter Effects 1 `elementdef-feimage`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an inline SVG has an feImage with href="missing.jpg". The file is not in the container and not in the manifest. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The value holds a relative URL, and parsed it gives the content URL of no file in the container.

## Question

In `content.xhtml`, an inline SVG has an `feImage` with `href="missing.jpg"`. The file is not in the container and not in the manifest. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

Filter Effects 1, [`elementdef-feimage`](https://www.w3.org/TR/filter-effects-1/#elementdef-feimage):

> This filter primitive refers to a graphic external to this filter element, which is loaded or rendered into an RGBA raster and becomes the result of the filter primitive.

## Expected result

Invalid. The value holds a relative URL, and parsed it gives the content URL of no file in the container.

`url-to-missing-file` (invalid) is the same fault in a link.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i svg-feimage-file-missing.epub -u --advisory` | ERROR RSC-007; INVALID | `svg-feimage-file-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-feimage-file-missing.epub -u` | no findings; VALID | `svg-feimage-file-missing.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-007 is the missing file that the `feImage` names. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.62.0 gave no finding here and called this book VALID. 0.63.0 is the first release with the fix.

## Build

`OEBPS/content.xhtml` holds an inline SVG with `<filter id="f"><feImage href="missing.jpg"/></filter><rect width="40" height="40" fill="gray" filter="url(#f)"/>`. The content item has the `svg` property.

## History

- 2026-12-27: First version.
