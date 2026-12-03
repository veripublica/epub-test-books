# A week `input` with a week as its value (valid)

- Book: `input-week-value.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-week-value/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#768](https://github.com/veripublica/epub-test-books/issues/768)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type week has value="2026-W05". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. A valid week string is a year, a hyphen, W and two digits, and 2026 has a week 5.

## Question

In `content.xhtml`, an `input` of type `week` has `value="2026-W05"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`week-state-(type=week)`](https://html.spec.whatwg.org/multipage/input.html#week-state-%28type=week%29) (4.10.5.1.9 Week state (type=week); checked 2026-12-03):

> The value attribute, if specified and not empty, must have a value that is a valid week string.

HTML Living Standard, [`weeks`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#weeks) (2.3.5.8 Weeks; checked 2026-12-03):

> A string is a valid week string representing a week-year year and week week if it consists of the following components in the given order:

## Expected result

Valid. A valid week string is a year, a hyphen, `W` and two digits, and 2026 has a week 5.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i input-week-value.epub -u --advisory` | no findings; VALID | `input-week-value.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-week-value.epub -u` | ERROR RSC-005; INVALID | `input-week-value.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="week" value="2026-W05" aria-label="Week"/></p>`.

## History

- 2026-12-03: First version.
