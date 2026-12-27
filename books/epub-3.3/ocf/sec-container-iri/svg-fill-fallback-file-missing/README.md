# An SVG `fill` with a fallback color that names a missing file

- Book: `svg-fill-fallback-file-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-iri/svg-fill-fallback-file-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for places where it still follows epubcheck instead of the specification
- Issue: [#1113](https://github.com/veripublica/epub-test-books/issues/1113)
- Other clauses: SVG 2 `SpecifyingPaint`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an inline SVG has a rect with fill="url(missing.svg#p) gray". The file is not in the container and not in the manifest. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The value holds a relative URL, and parsed without its fragment it gives the content URL of no file in the container.

## Question

In `content.xhtml`, an inline SVG has a `rect` with `fill="url(missing.svg#p) gray"`. The file is not in the container and not in the manifest. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

SVG 2, [`SpecifyingPaint`](https://www.w3.org/TR/SVG2/painting.html#SpecifyingPaint):

> A URL reference to a paint server element, which is an element that defines a paint server: 'linearGradient', 'pattern' and 'radialGradient', optionally followed by a fall-back value that is used if the paint server reference cannot be resolved.

## Expected result

Invalid. The value holds a relative URL, and parsed without its fragment it gives the content URL of no file in the container.

The fallback color tells a reading system what to paint when the reference fails. It does not make a missing file allowed: the rule holds for every relative URL string.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i svg-fill-fallback-file-missing.epub -u --advisory` | ERROR RSC-007; INVALID | `svg-fill-fallback-file-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-fill-fallback-file-missing.epub -u` | no findings; VALID | `svg-fill-fallback-file-missing.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-007 is the missing file that the `fill` with a fallback color names. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.62.0 gave no finding here and called this book VALID. 0.63.0 is the first release with the fix.

## Build

`OEBPS/content.xhtml` holds an inline SVG with `<rect width="40" height="40" fill="url(missing.svg#p) gray"/>`. The content item has the `svg` property.

## History

- 2026-12-27: First version.
