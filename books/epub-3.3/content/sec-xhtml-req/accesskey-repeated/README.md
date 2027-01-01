# The same key twice in `accesskey`

- Book: `accesskey-repeated.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/accesskey-repeated/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: the maintainer, to cover rules of HTML that no set had
- Issue: [#1308](https://github.com/veripublica/epub-test-books/issues/1308)
- Other clauses: HTML Living Standard `the-accesskey-attribute`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an a has accesskey="a a". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The tokens of accesskey must be unique. accesskey-two-keys is the near miss.

## Question

In `content.xhtml`, an `a` has `accesskey="a a"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-accesskey-attribute`](https://html.spec.whatwg.org/multipage/interaction.html#the-accesskey-attribute) (checked 2027-01-01):

> If specified, the value must be an ordered set of unique space-separated tokens none of which are identical to another token and each of which must be exactly one code point in length.

## Expected result

Invalid. The tokens of `accesskey` must be unique. `accesskey-two-keys` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i accesskey-repeated.epub -u --advisory` | ERROR RSC-005; INVALID | `accesskey-repeated.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck accesskey-repeated.epub -u` | no findings; VALID | `accesskey-repeated.epubcheck-5.4.0.txt` |

Only epubveri agrees with the expected result.

- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p><a href="about.xhtml" accesskey="a a">About this book</a></p>`.

## History

- 2027-01-01: First version.
