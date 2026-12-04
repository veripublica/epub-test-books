# A text `input` with `checked`

- Book: `input-text-checked.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-text-checked/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#775](https://github.com/veripublica/epub-test-books/issues/775)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type text has checked. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. checked is for checkboxes and radio buttons. The text state lists it among the attributes that must not be there.

## Question

In `content.xhtml`, an `input` of type `text` has `checked`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`text-(type=text)-state-and-search-state-(type=search)`](https://html.spec.whatwg.org/multipage/input.html#text-%28type=text%29-state-and-search-state-%28type=search%29) (4.10.5.1.2 Text (type=text) state and Search state (type=search); checked 2026-12-03):

> The following content attributes must not be specified and do not apply to the element: accept, alpha, alt, checked, colorspace, formaction, formenctype, formmethod, formnovalidate, formtarget, height, max, min, multiple, popovertarget, popovertargetaction, src, step, switch, and width.

## Expected result

Invalid. `checked` is for checkboxes and radio buttons. The text state lists it among the attributes that must not be there.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i input-text-checked.epub -u --advisory` | ERROR RSC-005; INVALID | `input-text-checked.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-text-checked.epub -u` | ERROR RSC-005; INVALID | `input-text-checked.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="text" checked="" aria-label="Word"/></p>`.

## History

- 2026-12-03: First version.
