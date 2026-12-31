# `aria-disabled="false"` on an input with `disabled`

- Book: `aria-disabled-false.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-disabled-false/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1288](https://github.com/veripublica/epub-test-books/issues/1288)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `docconformance-attr`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a text input has disabled and aria-disabled="false". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The two attributes say opposite things, and ARIA in HTML forbids the pair.

## Question

In `content.xhtml`, a text `input` has `disabled` and `aria-disabled="false"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`docconformance-attr`](https://www.w3.org/TR/html-aria/#docconformance-attr):

> Authors MUST NOT use aria-disabled="false" on any element which also has a disabled attribute.

## Expected result

Invalid. The two attributes say opposite things, and ARIA in HTML forbids the pair.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-disabled-false.epub -u --advisory` | no findings; VALID | `aria-disabled-false.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-disabled-false.epub -u` | no findings; VALID | `aria-disabled-false.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p><label>Name <input type="text" disabled="" aria-disabled="false"/></label></p>`.

## History

- 2027-01-01: First version.
