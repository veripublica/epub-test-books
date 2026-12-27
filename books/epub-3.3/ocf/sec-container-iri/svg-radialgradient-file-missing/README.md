# An SVG `radialGradient` that names a missing file

- Book: `svg-radialgradient-file-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-iri/svg-radialgradient-file-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for places where it still follows epubcheck instead of the specification
- Issue: [#1110](https://github.com/veripublica/epub-test-books/issues/1110)
- Other clauses: SVG 2 `RadialGradientElementHrefAttribute`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an inline SVG has a radialGradient with href="missing.svg#g". The file is not in the container and not in the manifest. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The value holds a relative URL, and parsed without its fragment it gives the content URL of no file in the container.

## Question

In `content.xhtml`, an inline SVG has a `radialGradient` with `href="missing.svg#g"`. The file is not in the container and not in the manifest. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

SVG 2, [`RadialGradientElementHrefAttribute`](https://www.w3.org/TR/SVG2/pservers.html#RadialGradientElementHrefAttribute):

> A URL reference to a template gradient element; to be valid, the reference must be to a 'linearGradient' element or a different 'radialGradient' element.

## Expected result

Invalid. The value holds a relative URL, and parsed without its fragment it gives the content URL of no file in the container.

`url-to-missing-file` (invalid) is the same fault in a link.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i svg-radialgradient-file-missing.epub -u --advisory` | ERROR RSC-007; INVALID | `svg-radialgradient-file-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-radialgradient-file-missing.epub -u` | no findings; VALID | `svg-radialgradient-file-missing.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-007 is the missing file that the `radialGradient` names. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.62.0 gave no finding here and called this book VALID. 0.63.0 is the first release with the fix.

## Build

`OEBPS/content.xhtml` holds an inline SVG with `<radialGradient id="p" href="missing.svg#g"/><rect width="40" height="40" fill="url(#p)"/>`. The content item has the `svg` property.

## History

- 2026-12-27: First version.
