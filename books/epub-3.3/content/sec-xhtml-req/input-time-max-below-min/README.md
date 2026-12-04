# A time `input` whose `max` is before its `min` (valid)

- Book: `input-time-max-below-min.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-time-max-below-min/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#779](https://github.com/veripublica/epub-test-books/issues/779)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type time has min="22:00" and max="06:00". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Times have a periodic domain, so the range runs from 22:00 over midnight to 06:00. This is the valid twin of input-max-below-min.

## Question

In `content.xhtml`, an `input` of type `time` has `min="22:00"` and `max="06:00"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-min-and-max-attributes`](https://html.spec.whatwg.org/multipage/input.html#the-min-and-max-attributes) (4.10.5.3.7 The min and max attributes; checked 2026-12-03):

> If the element does not have a periodic domain, the max attribute's value (the maximum) must not be less than the min attribute's value (its minimum).

HTML Living Standard, [`time-state-(type=time)`](https://html.spec.whatwg.org/multipage/input.html#time-state-%28type=time%29) (4.10.5.1.10 Time state (type=time); checked 2026-12-03):

> The form control has a periodic domain.

## Expected result

Valid. Times have a periodic domain, so the range runs from 22:00 over midnight to 06:00. This is the valid twin of `input-max-below-min`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i input-time-max-below-min.epub -u --advisory` | no findings; VALID | `input-time-max-below-min.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-time-max-below-min.epub -u` | no findings; VALID | `input-time-max-below-min.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="time" min="22:00" max="06:00" aria-label="Time"/></p>`.

## History

- 2026-12-03: First version.
