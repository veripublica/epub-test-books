# `aria-label` on an element with the role `paragraph`

- Book: `aria-label-role-paragraph.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-label-role-paragraph/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1280](https://github.com/veripublica/epub-test-books/issues/1280)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `el-b`, WAI-ARIA 1.2 `prohibitedattributes`, WAI-ARIA 1.2 `namefromprohibited`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a b has role="paragraph" and aria-label. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The role is allowed on a b, and it is one of the roles that cannot have a name from the author.

## Question

In `content.xhtml`, a `b` has `role="paragraph"` and `aria-label`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`el-b`](https://www.w3.org/TR/html-aria/#el-b):

> Any role, though generic SHOULD NOT be used.

WAI-ARIA 1.2, [`prohibitedattributes`](https://www.w3.org/TR/wai-aria-1.2/#prohibitedattributes):

> Authors MUST NOT specify a prohibited state or property.

WAI-ARIA 1.2, [`namefromprohibited`](https://www.w3.org/TR/wai-aria-1.2/#namefromprohibited):

> paragraph

## Expected result

Invalid. The role is allowed on a `b`, and it is one of the roles that cannot have a name from the author.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-label-role-paragraph.epub -u --advisory` | no findings; VALID | `aria-label-role-paragraph.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-label-role-paragraph.epub -u` | no findings; VALID | `aria-label-role-paragraph.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p>Some <b role="paragraph" aria-label="A name">text</b>.</p>`.

## History

- 2027-01-01: First version.
