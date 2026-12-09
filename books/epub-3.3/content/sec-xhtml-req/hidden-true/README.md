# A `p` with `hidden="true"`

- Book: `hidden-true.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/hidden-true/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#832](https://github.com/veripublica/epub-test-books/issues/832)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a p has hidden="true". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The keywords of hidden are hidden and until-found, and it may be empty. true is none of these.

## Question

In `content.xhtml`, a `p` has `hidden="true"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-hidden-attribute`](https://html.spec.whatwg.org/multipage/interaction.html#the-hidden-attribute) (6.1 The hidden attribute; checked 2026-12-03):

> The hidden attribute is an enumerated attribute with the following keywords and states:

HTML Living Standard, [`keywords-and-enumerated-attributes`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) (2.3.3 Keywords and enumerated attributes; checked 2026-12-03):

> For authoring conformance purposes, if an enumerated attribute is specified, the attribute's value must be one of: An ASCII case-insensitive match for one of the conforming keywords for that attribute, with no leading or trailing whitespace.

## Expected result

Invalid. The keywords of `hidden` are `hidden` and `until-found`, and it may be empty. `true` is none of these.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i hidden-true.epub -u --advisory` | ERROR RSC-005; INVALID | `hidden-true.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck hidden-true.epub -u` | ERROR RSC-005; INVALID | `hidden-true.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p>Content.</p> <p hidden="true">More.</p>`.

## History

- 2026-12-03: First version.
