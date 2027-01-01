# A `progress` whose `value` equals `max` (valid)

- Book: `progress-at-max.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/progress-at-max/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, to cover rules of HTML that no set had
- Issue: [#1311](https://github.com/veripublica/epub-test-books/issues/1311)
- Other clauses: HTML Living Standard `the-progress-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a progress has value="2" and max="2". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. value may be equal to max. This is the near miss of progress-above-max.

## Question

In `content.xhtml`, a `progress` has `value="2"` and `max="2"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-progress-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-progress-element) (checked 2027-01-01):

> The value attribute, if present, must have a value greater than or equal to zero, and less than or equal to the value of the max attribute, if present, or 1.0, otherwise.

## Expected result

Valid. `value` may be equal to `max`. This is the near miss of `progress-above-max`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i progress-at-max.epub -u --advisory` | no findings; VALID | `progress-at-max.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck progress-at-max.epub -u` | no findings; VALID | `progress-at-max.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<p><label>Pages read <progress value="2" max="2">2 of 2</progress></label></p>`.

## History

- 2027-01-01: First version.
