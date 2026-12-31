# `aria-required="false"` on an input with `required`

- Book: `aria-required-false.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-required-false/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1286](https://github.com/veripublica/epub-test-books/issues/1286)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `docconformance-attr`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a text input has required and aria-required="false". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The two attributes say opposite things, and ARIA in HTML forbids the pair.

## Question

In `content.xhtml`, a text `input` has `required` and `aria-required="false"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`docconformance-attr`](https://www.w3.org/TR/html-aria/#docconformance-attr):

> Authors MUST NOT use aria-required="false" on any element which also has a required attribute.

## Expected result

Invalid. The two attributes say opposite things, and ARIA in HTML forbids the pair.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-required-false.epub -u --advisory` | no findings; VALID | `aria-required-false.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-required-false.epub -u` | no findings; VALID | `aria-required-false.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p><label>Name <input type="text" required="" aria-required="false"/></label></p>`.

## History

- 2027-01-01: First version.
