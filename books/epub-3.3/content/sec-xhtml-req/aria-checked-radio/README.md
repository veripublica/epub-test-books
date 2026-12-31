# `aria-checked` on a radio button

- Book: `aria-checked-radio.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-checked-radio/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1285](https://github.com/veripublica/epub-test-books/issues/1285)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `el-input-radio`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type radio has aria-checked. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The radio button has its own state, and ARIA in HTML forbids aria-checked on it, whatever its value.

## Question

In `content.xhtml`, an `input` of type `radio` has `aria-checked`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`el-input-radio`](https://www.w3.org/TR/html-aria/#el-input-radio):

> Authors MUST NOT use the aria-checked attribute on input type=radio elements.

## Expected result

Invalid. The radio button has its own state, and ARIA in HTML forbids `aria-checked` on it, whatever its value.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-checked-radio.epub -u --advisory` | no findings; VALID | `aria-checked-radio.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-checked-radio.epub -u` | no findings; VALID | `aria-checked-radio.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p><label><input type="radio" name="size" aria-checked="false"/> Small</label></p>`.

## History

- 2027-01-01: First version.
