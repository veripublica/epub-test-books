# A microdata itemtype without itemscope

- Book: `microdata-itemtype-no-itemscope.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-rdfa/microdata-itemtype-no-itemscope/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: the maintainer, to cover EPUB 3.3 content document extensions; parked on 2026-11-13 while both verifiers missed it, shipped after epubveri 0.42.0 reports it
- Issue: [#601](https://github.com/veripublica/epub-test-books/issues/601)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has a div with itemtype="https://schema.org/Book" and no itemscope. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. itemtype must not be specified on an element that has no itemscope attribute.

## Question

`content.xhtml` has `itemtype` on a `div` with no `itemscope`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-rdfa`](https://www.w3.org/TR/epub-33/#sec-xhtml-rdfa), a note, which is not normative:

> EPUB creators can also specify microdata attributes [html] and linked data [json-ld11] in XHTML content documents as both are natively supported.

The HTML rules for microdata apply through EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`items`](https://html.spec.whatwg.org/multipage/microdata.html#items) (5.2.2 Items):

> The itemtype attribute must not be specified on elements that do not have an itemscope attribute specified.

## Expected result

Invalid. itemtype must not be specified on an element that has no itemscope attribute.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i microdata-itemtype-no-itemscope.epub -u --advisory` | ERROR RSC-005; INVALID | `microdata-itemtype-no-itemscope.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck microdata-itemtype-no-itemscope.epub -u` | no findings; VALID | `microdata-itemtype-no-itemscope.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it gives no finding.

- **epubcheck: missed.** [w3c/epubcheck#1775](https://github.com/w3c/epubcheck/issues/1775).

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` gets `<div itemtype="https://schema.org/Book"><p>A test book.</p></div>`.

## History

- 2026-11-13: First version.
