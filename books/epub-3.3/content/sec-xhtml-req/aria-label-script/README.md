# `aria-label` on `script`

- Book: `aria-label-script.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-label-script/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1269](https://github.com/veripublica/epub-test-books/issues/1269)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `conformance-checking-requirements`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a script that holds JSON-LD data has aria-label. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. script may have no aria-* attribute. The script is a data block, so nothing in the book runs.

## Question

In `content.xhtml`, a `script` that holds JSON-LD data has `aria-label`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`el-script`](https://www.w3.org/TR/html-aria/#el-script):

> No role or aria-* attributes

ARIA in HTML, [`conformance-checking-requirements`](https://www.w3.org/TR/html-aria/#conformance-checking-requirements):

> A conforming document MUST NOT contain any elements with author defined role or aria-* attributes with values other than those which, per this specification, authors MAY use on each HTML element in 4. Document conformance requirements for use of ARIA attributes in HTML.

## Expected result

Invalid. `script` may have no `aria-*` attribute. The script is a data block, so nothing in the book runs.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-label-script.epub -u --advisory` | no findings; VALID | `aria-label-script.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-label-script.epub -u` | no findings; VALID | `aria-label-script.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds a paragraph and `<script type="application/ld+json" aria-label="Data">{}</script>`.

## History

- 2027-01-01: First version.
