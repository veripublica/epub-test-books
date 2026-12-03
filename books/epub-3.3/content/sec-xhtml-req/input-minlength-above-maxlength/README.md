# An `input` whose `minlength` is above its `maxlength`

- Book: `input-minlength-above-maxlength.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-minlength-above-maxlength/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#780](https://github.com/veripublica/epub-test-books/issues/780)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input has minlength="8" and maxlength="4". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. 8 is not smaller than or equal to 4.

## Question

In `content.xhtml`, an `input` has `minlength="8"` and `maxlength="4"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`setting-minimum-input-length-requirements:-the-minlength-attribute`](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#setting-minimum-input-length-requirements:-the-minlength-attribute) (4.10.19.4 Setting minimum input length requirements: the minlength attribute; checked 2026-12-03):

> If an element has both a maximum allowed value length and a minimum allowed value length, the minimum allowed value length must be smaller than or equal to the maximum allowed value length.

## Expected result

Invalid. 8 is not smaller than or equal to 4.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i input-minlength-above-maxlength.epub -u --advisory` | ERROR RSC-005; INVALID | `input-minlength-above-maxlength.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-minlength-above-maxlength.epub -u` | no findings; VALID | `input-minlength-above-maxlength.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="text" minlength="8" maxlength="4" aria-label="Word"/></p>`.

## History

- 2026-12-03: First version.
