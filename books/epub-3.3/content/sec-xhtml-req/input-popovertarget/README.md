# A button `input` with `popovertarget` (valid)

- Book: `input-popovertarget.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-popovertarget/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#764](https://github.com/veripublica/epub-test-books/issues/764)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type button has popovertarget, which names a div with popover. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. An input of type button is a button, and popovertarget names an element with popover.

## Question

In `content.xhtml`, an `input` of type `button` has `popovertarget`, which names a `div` with `popover`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-popover-target-attributes`](https://html.spec.whatwg.org/multipage/popover.html#the-popover-target-attributes) (6.12.1 The popover target attributes; checked 2026-12-03):

> If specified, the popovertarget attribute value must be the ID of an element with a popover attribute in the same tree as the button with the popovertarget attribute.

## Expected result

Valid. An `input` of type `button` is a button, and `popovertarget` names an element with `popover`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i input-popovertarget.epub -u --advisory` | no findings; VALID | `input-popovertarget.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-popovertarget.epub -u` | no findings; VALID | `input-popovertarget.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="button" value="Show the note" popovertarget="note"/></p> <div id="note" popover="auto">A note.</div>`.

## History

- 2026-12-03: First version.
