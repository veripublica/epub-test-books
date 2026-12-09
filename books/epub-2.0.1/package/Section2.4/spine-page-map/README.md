# A `spine` with a `page-map` attribute

- Book: `spine-page-map.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.4/spine-page-map/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#892](https://github.com/veripublica/epub-test-books/issues/892)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, the spine has page-map="map", an attribute that Adobe's reading systems used for page numbers. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The schema in Appendix A allows id and toc on spine and nothing else. OPF 2.0.1 has the NCX pageList for pages.

## Question

In `package.opf`, the `spine` has `page-map="map"`, an attribute that Adobe's reading systems used for page numbers. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section1.4.1.1`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.1):

> Each conformant OPF Package Document must meet these necessary conditions:

> it is a valid XML document according to the OPF Package Schema defined in Appendix A; and

## Expected result

Invalid. The schema in Appendix A allows `id` and `toc` on `spine` and nothing else. OPF 2.0.1 has the NCX `pageList` for pages.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i spine-page-map.epub -u --advisory` | ERROR RSC-005, USAGE ADV-010, USAGE OPF-062; INVALID | `spine-page-map.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck spine-page-map.epub -u` | ERROR RSC-005, USAGE OPF-062; INVALID | `spine-page-map.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report different messages but reach the same verdict.

USAGE ADV-010 is an `--advisory` finding from epubveri. Every other epubveri finding here is in its default output, except the USAGE messages, which need `-u`.

## Build

`page-map.xml`, a page map with one page, is in the manifest as `map`, with the media type `application/oebps-page-map+xml` and `content.xhtml` as its fallback. The `spine` gets `page-map="map"`.

## History

- 2026-12-03: First version.
