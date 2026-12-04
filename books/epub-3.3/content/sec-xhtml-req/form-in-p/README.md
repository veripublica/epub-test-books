# A `form` inside a `p`

- Book: `form-in-p.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/form-in-p/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#877](https://github.com/veripublica/epub-test-books/issues/877)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a p holds a form. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. form is not phrasing content, and a p holds nothing else.

## Question

In `content.xhtml`, a `p` holds a `form`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-p-element`](https://html.spec.whatwg.org/multipage/grouping-content.html#the-p-element) (4.4.1 The p element; checked 2026-12-03):

> Phrasing content.

HTML Living Standard, [`the-form-element`](https://html.spec.whatwg.org/multipage/forms.html#the-form-element) (4.10.3 The form element; checked 2026-12-03):

> Where flow content is expected.

## Expected result

Invalid. `form` is not phrasing content, and a `p` holds nothing else.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i form-in-p.epub -u --advisory` | ERROR RSC-005; INVALID | `form-in-p.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck form-in-p.epub -u` | ERROR RSC-005; INVALID | `form-in-p.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><form action="about.xhtml"><button>Send</button></form></p>`. The manifest item of `content.xhtml` has the `scripted` property, because the document has a `form`.

## History

- 2026-12-03: First version.
