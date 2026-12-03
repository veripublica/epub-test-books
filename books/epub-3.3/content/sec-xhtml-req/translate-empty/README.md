# A `p` with an empty `translate` (valid)

- Book: `translate-empty.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/translate-empty/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#817](https://github.com/veripublica/epub-test-books/issues/817)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a p has translate="". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. translate has an empty value default, so it may be empty.

## Question

In `content.xhtml`, a `p` has `translate=""`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-translate-attribute`](https://html.spec.whatwg.org/multipage/dom.html#the-translate-attribute) (3.2.6.3 The translate attribute; checked 2026-12-03):

> The attribute's missing value default and invalid value default are both the Inherit state, and its empty value default is the Yes state.

HTML Living Standard, [`keywords-and-enumerated-attributes`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) (2.3.3 Keywords and enumerated attributes; checked 2026-12-03):

> The empty string and the attribute must have an empty value default defined.

## Expected result

Valid. `translate` has an empty value default, so it may be empty.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i translate-empty.epub -u --advisory` | no findings; VALID | `translate-empty.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck translate-empty.epub -u` | no findings; VALID | `translate-empty.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p translate="">Content.</p>`.

## History

- 2026-12-03: First version.
