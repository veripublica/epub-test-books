# A `br` with `aria-label`

- Book: `br-aria-label.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/br-aria-label/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#879](https://github.com/veripublica/epub-test-books/issues/879)
- Other clauses: ARIA in HTML `el-br`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a br has aria-label="Break". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. On br only aria-hidden is allowed.

## Question

In `content.xhtml`, a `br` has `aria-label="Break"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (3.2.9 Requirements related to ARIA and to platform accessibility APIs; checked 2026-12-03):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-br`](https://www.w3.org/TR/html-aria/#el-br) (4. Document conformance requirements for use of ARIA attributes in HTML):

> Authors MAY specify the aria-hidden attribute on the br element. Otherwise, no other allowed aria-* attributes.

## Expected result

Invalid. On `br` only `aria-hidden` is allowed.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i br-aria-label.epub -u --advisory` | ERROR RSC-005; INVALID | `br-aria-label.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck br-aria-label.epub -u` | ERROR RSC-005; INVALID | `br-aria-label.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p>One<br aria-label="Break"/>two</p>`.

## History

- 2026-12-03: First version.
