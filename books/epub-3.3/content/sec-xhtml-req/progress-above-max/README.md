# A `progress` whose `value` is above `max`

- Book: `progress-above-max.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/progress-above-max/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: the maintainer, to cover rules of HTML that no set had
- Issue: [#1310](https://github.com/veripublica/epub-test-books/issues/1310)
- Other clauses: HTML Living Standard `the-progress-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a progress has value="3" and max="2". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. value must not be greater than max. progress-at-max is the near miss.

## Question

In `content.xhtml`, a `progress` has `value="3"` and `max="2"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-progress-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-progress-element) (checked 2027-01-01):

> The value attribute, if present, must have a value greater than or equal to zero, and less than or equal to the value of the max attribute, if present, or 1.0, otherwise.

## Expected result

Invalid. `value` must not be greater than `max`. `progress-at-max` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i progress-above-max.epub -u --advisory` | ERROR RSC-005; INVALID | `progress-above-max.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck progress-above-max.epub -u` | no findings; VALID | `progress-above-max.epubcheck-5.4.0.txt` |

Only epubveri agrees with the expected result.

- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p><label>Pages read <progress value="3" max="2">3 of 2</progress></label></p>`.

## History

- 2027-01-01: First version.
