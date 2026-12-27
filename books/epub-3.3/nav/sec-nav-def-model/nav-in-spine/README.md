# The navigation document in the spine (valid)

- Book: `nav-in-spine.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/nav/sec-nav-def-model/nav-in-spine/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1059
- Issue: [#1059](https://github.com/veripublica/epub-test-books/issues/1059)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The spine of the EPUB 3 template gains \<itemref idref="nav"/> after the two existing itemref elements, so nav.xhtml is read last. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The navigation document is an XHTML content document, and the sentence allows it in the spine. The toc nav still lists about.xhtml and content.xhtml in spine order. No book in the library lists its navigation document in the spine.

## Question

The spine of the EPUB 3 template gains `<itemref idref="nav"/>` after the two existing `itemref` elements, so `nav.xhtml` is read last. Nothing else changes. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-nav-def-model`](https://www.w3.org/TR/epub-33/#sec-nav-def-model):

> As a conforming XHTML content document, EPUB creators MAY include the EPUB navigation document in the spine.

## Expected result

Valid. The navigation document is an XHTML content document, and the sentence allows it in the spine. The `toc` nav still lists `about.xhtml` and `content.xhtml` in spine order. No book in the library lists its navigation document in the spine.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i nav-in-spine.epub -u --advisory` | no findings; VALID | `nav-in-spine.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck nav-in-spine.epub -u` | no findings; VALID | `nav-in-spine.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The spine has `<itemref idref="nav"/>` after the two `itemref` elements of the template (`nav_in_spine()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-20: First version.
