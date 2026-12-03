# A button `input` with an empty `value` (valid)

- Book: `input-button-empty-value.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-button-empty-value/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#785](https://github.com/veripublica/epub-test-books/issues/785)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type button has value="". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The clause says that the label may be the empty string. This is the valid twin of input-button-no-value.

## Question

In `content.xhtml`, an `input` of type `button` has `value=""`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`button-state-(type=button)`](https://html.spec.whatwg.org/multipage/input.html#button-state-%28type=button%29) (4.10.5.1.21 Button state (type=button); checked 2026-12-03):

> A label for the button must be provided in the value attribute, though it may be the empty string.

## Expected result

Valid. The clause says that the label may be the empty string. This is the valid twin of `input-button-no-value`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i input-button-empty-value.epub -u --advisory` | no findings; VALID | `input-button-empty-value.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-button-empty-value.epub -u` | no findings; VALID | `input-button-empty-value.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="button" value="" aria-label="Start"/></p>`.

## History

- 2026-12-03: First version.
