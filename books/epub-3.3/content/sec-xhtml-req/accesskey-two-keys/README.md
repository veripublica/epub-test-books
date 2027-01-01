# Two different keys in `accesskey` (valid)

- Book: `accesskey-two-keys.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/accesskey-two-keys/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, to cover rules of HTML that no set had
- Issue: [#1309](https://github.com/veripublica/epub-test-books/issues/1309)
- Other clauses: HTML Living Standard `the-accesskey-attribute`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an a has accesskey="a b". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The two tokens differ, and each is one character. This is the near miss of accesskey-repeated.

## Question

In `content.xhtml`, an `a` has `accesskey="a b"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-accesskey-attribute`](https://html.spec.whatwg.org/multipage/interaction.html#the-accesskey-attribute) (checked 2027-01-01):

> If specified, the value must be an ordered set of unique space-separated tokens none of which are identical to another token and each of which must be exactly one code point in length.

## Expected result

Valid. The two tokens differ, and each is one character. This is the near miss of `accesskey-repeated`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i accesskey-two-keys.epub -u --advisory` | no findings; VALID | `accesskey-two-keys.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck accesskey-two-keys.epub -u` | no findings; VALID | `accesskey-two-keys.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<p><a href="about.xhtml" accesskey="a b">About this book</a></p>`.

## History

- 2027-01-01: First version.
