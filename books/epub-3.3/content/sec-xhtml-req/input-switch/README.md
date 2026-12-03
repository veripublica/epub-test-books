# A checkbox `input` with `switch` (valid)

- Book: `input-switch.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-switch/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#767](https://github.com/veripublica/epub-test-books/issues/767)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type checkbox has the switch attribute. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. HTML defines switch for the checkbox state.

## Question

In `content.xhtml`, an `input` of type `checkbox` has the `switch` attribute. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`checkbox-state-(type=checkbox)`](https://html.spec.whatwg.org/multipage/input.html#checkbox-state-%28type=checkbox%29) (4.10.5.1.15 Checkbox state (type=checkbox); checked 2026-12-03):

> The switch attribute is a boolean attribute.

## Expected result

Valid. HTML defines `switch` for the checkbox state.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i input-switch.epub -u --advisory` | no findings; VALID | `input-switch.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-switch.epub -u` | ERROR RSC-005; INVALID | `input-switch.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><label><input type="checkbox" switch=""/> Night mode</label></p>`.

## History

- 2026-12-03: First version.
