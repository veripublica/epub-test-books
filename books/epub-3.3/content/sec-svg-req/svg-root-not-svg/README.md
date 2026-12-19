# An SVG content document whose root element is g

- Book: `svg-root-not-svg.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-svg-req/svg-root-not-svg/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: the maintainer, to cover EPUB 3.3 content document extensions
- Issue: [#587](https://github.com/veripublica/epub-test-books/issues/587)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

OEBPS/picture.svg has a g element as its root, in the SVG namespace. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The root element of a conforming SVG stand-alone file must be svg.

## Question

`picture.svg`, in the spine, has `g` as its root element. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-svg-req`](https://www.w3.org/TR/epub-33/#sec-svg-req):

> An SVG content document MUST be a conforming SVG stand-alone file [svg] and conform to all content conformance constraints expressed in 6.2.3 Restrictions on SVG.

SVG 2, [`ConformingSVGStandAloneFiles`](https://www.w3.org/TR/SVG2/conform.html#ConformingSVGStandAloneFiles) (2.4.5 Conforming SVG Stand-Alone Files; Candidate Recommendation):

> A document is a conforming SVG stand-alone file if: it is a well-formed XML document, its root element is an ‘svg’ element, the SVG document fragment rooted at the document element is a conforming XML-compatible SVG markup fragment, and any other SVG document fragments within the document (such as those within a ‘foreignObject’) form a conforming XML-compatible SVG markup fragment.

## Expected result

Invalid. The root element of a conforming SVG stand-alone file must be svg.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i svg-root-not-svg.epub -u --advisory` | ERROR RSC-005; INVALID | `svg-root-not-svg.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-root-not-svg.epub -u` | USAGE RSC-025, ERROR RSC-005; INVALID | `svg-root-not-svg.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report different messages but reach the same verdict.

USAGE RSC-025 does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/picture.svg` is in the manifest as `image/svg+xml` and last in the spine. It holds a `g` root in the SVG namespace with a `title` and a gray `rect`.

## History

- 2026-11-13: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
