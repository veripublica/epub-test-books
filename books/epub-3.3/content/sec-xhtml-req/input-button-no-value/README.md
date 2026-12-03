# A button `input` without `value`

- Book: `input-button-no-value.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-button-no-value/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#784](https://github.com/veripublica/epub-test-books/issues/784)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type button has no value attribute. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The label must be provided in value. The sentence allows an empty value, so it does ask for the attribute itself.

## Question

In `content.xhtml`, an `input` of type `button` has no `value` attribute. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`button-state-(type=button)`](https://html.spec.whatwg.org/multipage/input.html#button-state-%28type=button%29) (4.10.5.1.21 Button state (type=button); checked 2026-12-03):

> A label for the button must be provided in the value attribute, though it may be the empty string.

## Expected result

Invalid. The label must be provided in `value`. The sentence allows an empty value, so it does ask for the attribute itself.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i input-button-no-value.epub -u --advisory` | ERROR RSC-005; INVALID | `input-button-no-value.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-button-no-value.epub -u` | no findings; VALID | `input-button-no-value.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="button" aria-label="Start"/></p>`.

## History

- 2026-12-03: First version.
